import reflex as rx
from file_execution.states.product_state import ProductState, Product
import logging


class AIMatchState(rx.State):
    occasion: str = "Evening Event"
    style: str = "Elegant"
    palette: str = "Warm Neutrals"
    budget: int = 1500
    is_matching: bool = False
    matches: list[Product] = []
    reasoning: str = ""

    occasions: list[str] = [
        "Evening Event",
        "Weekend Casual",
        "Office",
        "Date Night",
        "Vacation",
        "Wedding Guest",
    ]
    styles: list[str] = [
        "Elegant",
        "Minimal",
        "Bold",
        "Romantic",
        "Edgy",
        "Classic",
    ]
    palettes: list[str] = [
        "Warm Neutrals",
        "Cool Tones",
        "Rich Jewel",
        "Monochrome",
        "Pastels",
    ]

    @rx.event
    def set_occasion(self, v: str):
        self.occasion = v

    @rx.event
    def set_style(self, v: str):
        self.style = v

    @rx.event
    def set_palette(self, v: str):
        self.palette = v

    @rx.event
    def set_budget(self, v: str):
        try:
            self.budget = int(v)
        except Exception:
            logging.exception("Unexpected error")
            self.budget = 1500

    @rx.event(background=True)
    async def find_matches(self):
        import asyncio

        async with self:
            self.is_matching = True
            self.matches = []
            self.reasoning = ""

        await asyncio.sleep(1.2)

        async with self:
            ps = await self.get_state(ProductState)
            keyword_map = {
                "Evening Event": ["evening", "silk", "satin"],
                "Weekend Casual": ["denim", "knit", "linen"],
                "Office": ["tailoring", "wool", "cashmere"],
                "Date Night": ["silk", "satin", "evening"],
                "Vacation": ["linen", "silk", "print"],
                "Wedding Guest": ["silk", "satin", "evening"],
            }
            keywords = keyword_map.get(self.occasion, [])
            scored: list[tuple[float, Product]] = []
            for p in ps.products:
                if p["price"] > self.budget:
                    continue
                score = 0.0
                for k in keywords:
                    if k in p["tags"]:
                        score += 2.0
                if self.style == "Elegant" and p["category"] in [
                    "Dresses",
                    "Outerwear",
                    "Jewelry",
                ]:
                    score += 1.5
                if self.style == "Minimal" and p["category"] in [
                    "Knitwear",
                    "Trousers",
                ]:
                    score += 1.5
                if self.palette == "Warm Neutrals" and any(
                    c.lower()
                    in [
                        "camel",
                        "cream",
                        "sand",
                        "ivory",
                        "champagne",
                        "oat",
                        "cognac",
                        "chestnut",
                    ]
                    for c in p["colors"]
                ):
                    score += 1.0
                score += p["rating"] * 0.3
                scored.append((score, p))
            scored.sort(key=lambda x: -x[0])
            self.matches = [p for _, p in scored[:4]]
            self.reasoning = (
                f"Curated for a {self.occasion.lower()} with a {self.style.lower()} sensibility "
                f"in {self.palette.lower()}. Selections balance craftsmanship, versatility, and your budget of ${self.budget}."
            )
            self.is_matching = False