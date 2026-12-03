import reflex as rx
import logging
import random
import string
from pathlib import Path
from file_execution.states.product_state import ProductState, Product


class OutfitUploadState(rx.State):
    uploaded_image: str = ""
    is_analyzing: bool = False
    analysis_error: str = ""
    detected_palette: str = ""
    detected_tone: str = ""
    detected_colors: list[str] = []
    inferred_tags: list[str] = []
    outfit_recommendations: list[Product] = []
    analysis_summary: str = ""

    def _classify_color(self, r: int, g: int, b: int) -> tuple[str, str]:
        """Return (color_name, palette_family)."""
        avg = (r + g + b) / 3
        max_c = max(r, g, b)
        min_c = min(r, g, b)
        chroma = max_c - min_c
        if chroma < 25 and avg > 200:
            return ("Ivory", "Warm Neutrals")
        if chroma < 25 and avg > 140:
            return ("Cream", "Warm Neutrals")
        if chroma < 25 and avg > 80:
            return ("Slate", "Monochrome")
        if chroma < 25:
            return ("Onyx", "Monochrome")
        if r > g and r > b:
            if avg > 150 and g > 100:
                return ("Champagne", "Warm Neutrals")
            if r > 150 and g < 100:
                return ("Cognac", "Warm Neutrals")
            return ("Chestnut", "Warm Neutrals")
        if g > r and g > b:
            return ("Sage", "Cool Tones")
        if b > r and b > g:
            if avg < 90:
                return ("Ink", "Cool Tones")
            return ("Slate", "Cool Tones")
        if r > 150 and g > 120 and b < 120:
            return ("Camel", "Warm Neutrals")
        return ("Sand", "Warm Neutrals")

    def _analyze_image(self, path: Path) -> dict:
        try:
            from PIL import Image
        except Exception as e:
            logging.exception(f"PIL unavailable: {e}")
            return {"error": "Image analysis unavailable"}
        try:
            img = Image.open(path).convert("RGB")
            img.thumbnail((120, 120))
            pixels = list(img.getdata())
            if not pixels:
                return {"error": "Empty image"}
            # Sample and quantize to find dominant colors
            buckets: dict[tuple[int, int, int], int] = {}
            for r, g, b in pixels:
                key = (r // 40 * 40, g // 40 * 40, b // 40 * 40)
                buckets[key] = buckets.get(key, 0) + 1
            top = sorted(buckets.items(), key=lambda x: -x[1])[:5]
            colors: list[str] = []
            palettes: dict[str, int] = {}
            total_r = total_g = total_b = 0
            weight = 0
            for (r, g, b), count in top:
                name, family = self._classify_color(r, g, b)
                if name not in colors:
                    colors.append(name)
                palettes[family] = palettes.get(family, 0) + count
                total_r += r * count
                total_g += g * count
                total_b += b * count
                weight += count
            palette = max(palettes.items(), key=lambda x: x[1])[0]
            avg_lum = (total_r + total_g + total_b) / (3 * max(weight, 1))
            tone = (
                "Light & Airy"
                if avg_lum > 170
                else ("Balanced Mid-Tone" if avg_lum > 100 else "Rich & Deep")
            )
            tags: list[str] = []
            if avg_lum > 170:
                tags += ["linen", "silk", "summer"]
            elif avg_lum < 90:
                tags += ["evening", "silk", "tailoring"]
            else:
                tags += ["knit", "wool", "tailoring"]
            if palette == "Warm Neutrals":
                tags += ["cashmere", "leather"]
            return {
                "colors": colors[:4],
                "palette": palette,
                "tone": tone,
                "tags": tags,
            }
        except Exception as e:
            logging.exception(f"Image analysis failed: {e}")
            return {"error": f"Could not analyze image: {e}"}

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        if not files:
            return
        self.is_analyzing = True
        self.analysis_error = ""
        self.outfit_recommendations = []
        self.detected_colors = []
        self.inferred_tags = []
        self.analysis_summary = ""
        yield
        try:
            file = files[0]
            data = await file.read()
            if len(data) > 5 * 1024 * 1024:
                self.analysis_error = "Please upload an image smaller than 5 MB."
                self.is_analyzing = False
                return
            original_name = Path(file.name or "outfit.jpg").name
            suffix = Path(original_name).suffix.lower()
            if suffix not in {".jpg", ".jpeg", ".png", ".webp"}:
                self.analysis_error = "Please upload a JPG, PNG or WEBP image."
                self.is_analyzing = False
                return
            upload_dir = rx.get_upload_dir()
            upload_dir.mkdir(parents=True, exist_ok=True)
            unique = "".join(
                random.choices(string.ascii_letters + string.digits, k=10)
            )
            safe_name = f"{unique}{suffix}"
            path = upload_dir / safe_name
            with path.open("wb") as f:
                f.write(data)
            self.uploaded_image = safe_name

            result = self._analyze_image(path)
            if "error" in result:
                self.analysis_error = result["error"]
                self.is_analyzing = False
                return
            self.detected_colors = result["colors"]
            self.detected_palette = result["palette"]
            self.detected_tone = result["tone"]
            self.inferred_tags = result["tags"]

            ps = await self.get_state(ProductState)
            scored: list[tuple[float, Product]] = []
            for p in ps.products:
                score = 0.0
                for tag in self.inferred_tags:
                    if tag in p["tags"]:
                        score += 1.5
                for c in p["colors"]:
                    if c in self.detected_colors:
                        score += 2.0
                    for dc in self.detected_colors:
                        if c.lower() in dc.lower() or dc.lower() in c.lower():
                            score += 0.4
                score += p["rating"] * 0.2
                if score > 0:
                    scored.append((score, p))
            scored.sort(key=lambda x: -x[0])
            self.outfit_recommendations = [p for _, p in scored[:4]]
            if not self.outfit_recommendations:
                self.outfit_recommendations = sorted(
                    ps.products, key=lambda p: -p["rating"]
                )[:4]
            colors_txt = ", ".join(self.detected_colors[:3]).lower()
            self.analysis_summary = (
                f"We detected a {self.detected_tone.lower()} composition in {colors_txt} — "
                f"a {self.detected_palette.lower()} palette. Here are pieces from the maison "
                f"that echo this mood."
            )
        except Exception as e:
            logging.exception(f"Upload failed: {e}")
            self.analysis_error = f"Upload failed: {e}"
        finally:
            self.is_analyzing = False

    @rx.event
    def clear_upload(self):
        self.uploaded_image = ""
        self.outfit_recommendations = []
        self.detected_colors = []
        self.inferred_tags = []
        self.analysis_summary = ""
        self.analysis_error = ""
        self.detected_palette = ""
        self.detected_tone = ""