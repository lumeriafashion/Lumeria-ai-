import reflex as rx
from typing import TypedDict
import logging


class Product(TypedDict):
    id: int
    name: str
    brand: str
    category: str
    price: float
    original_price: float
    image: str
    description: str
    tags: list[str]
    colors: list[str]
    sizes: list[str]
    rating: float
    stock: int


def _img(seed: str) -> str:
    return f"https://images.unsplash.com/{seed}?auto=format&fit=crop&w=900&q=80"


class ProductState(rx.State):
    products: list[Product] = [
        {
            "id": 1,
            "name": "Silk Cascade Gown",
            "brand": "Maison Lumiere",
            "category": "Dresses",
            "price": 1290.00,
            "original_price": 1590.00,
            "image": _img("photo-1539109136881-3be0616acf4b"),
            "description": "A flowing silk gown with cascading pleats, hand-finished by our atelier in Milan.",
            "tags": ["evening", "silk", "handmade"],
            "colors": ["Champagne", "Onyx", "Ivory"],
            "sizes": ["XS", "S", "M", "L"],
            "rating": 4.9,
            "stock": 12,
        },
        {
            "id": 2,
            "name": "Cashmere Trench Coat",
            "brand": "Atelier Nord",
            "category": "Outerwear",
            "price": 2450.00,
            "original_price": 2450.00,
            "image": _img("photo-1544022613-e87ca75a784a"),
            "description": "Double-breasted cashmere trench with tonal horn buttons and a signature belt.",
            "tags": ["winter", "cashmere", "tailored"],
            "colors": ["Camel", "Charcoal"],
            "sizes": ["S", "M", "L", "XL"],
            "rating": 4.8,
            "stock": 8,
        },
        {
            "id": 3,
            "name": "Structured Leather Tote",
            "brand": "Cielo",
            "category": "Bags",
            "price": 890.00,
            "original_price": 1100.00,
            "image": _img("photo-1584917865442-de89df76afd3"),
            "description": "A sculptural tote in Italian calfskin with hand-stitched contours.",
            "tags": ["everyday", "leather"],
            "colors": ["Cognac", "Noir", "Sand"],
            "sizes": ["One Size"],
            "rating": 4.7,
            "stock": 20,
        },
        {
            "id": 4,
            "name": "Pleated Wool Trousers",
            "brand": "House of Ora",
            "category": "Trousers",
            "price": 620.00,
            "original_price": 620.00,
            "image": _img("photo-1594633312681-425c7b97ccd1"),
            "description": "High-rise pleated trousers cut from featherweight Italian wool.",
            "tags": ["tailoring", "wool"],
            "colors": ["Slate", "Cream"],
            "sizes": ["XS", "S", "M", "L"],
            "rating": 4.6,
            "stock": 15,
        },
        {
            "id": 5,
            "name": "Silk Scarf 'Aurora'",
            "brand": "Maison Lumiere",
            "category": "Accessories",
            "price": 320.00,
            "original_price": 320.00,
            "image": _img("photo-1652385912672-e7cc94d0721d"),
            "description": "Hand-rolled silk twill scarf featuring the Aurora print.",
            "tags": ["silk", "print"],
            "colors": ["Aurora", "Twilight"],
            "sizes": ["90cm"],
            "rating": 4.9,
            "stock": 40,
        },
        {
            "id": 6,
            "name": "Suede Ankle Boot",
            "brand": "Cielo",
            "category": "Shoes",
            "price": 780.00,
            "original_price": 950.00,
            "image": _img("photo-1776951130239-412ce01a9bf3"),
            "description": "Sculpted suede boots on a covered heel, crafted in Tuscany.",
            "tags": ["boots", "suede"],
            "colors": ["Chestnut", "Black"],
            "sizes": ["36", "37", "38", "39", "40", "41"],
            "rating": 4.7,
            "stock": 10,
        },
        {
            "id": 7,
            "name": "Ivory Linen Blazer",
            "brand": "House of Ora",
            "category": "Outerwear",
            "price": 980.00,
            "original_price": 980.00,
            "image": _img("photo-1746730921292-bd6be2c256d5"),
            "description": "Unlined single-breasted blazer in featherweight linen.",
            "tags": ["summer", "linen"],
            "colors": ["Ivory", "Sand"],
            "sizes": ["XS", "S", "M", "L"],
            "rating": 4.8,
            "stock": 9,
        },
        {
            "id": 8,
            "name": "Gold Vermeil Hoops",
            "brand": "Astra",
            "category": "Jewelry",
            "price": 240.00,
            "original_price": 300.00,
            "image": _img("photo-1689775701503-9e31125f0183"),
            "description": "Sculpted hoops in 18k gold vermeil over recycled sterling silver.",
            "tags": ["jewelry", "gold"],
            "colors": ["Gold"],
            "sizes": ["One Size"],
            "rating": 4.9,
            "stock": 30,
        },
        {
            "id": 9,
            "name": "Draped Satin Skirt",
            "brand": "Maison Lumiere",
            "category": "Skirts",
            "price": 540.00,
            "original_price": 540.00,
            "image": _img("photo-1708363390932-15e8a29c0f56"),
            "description": "Bias-cut satin skirt with an ankle-grazing hem.",
            "tags": ["evening", "satin"],
            "colors": ["Champagne", "Rose"],
            "sizes": ["XS", "S", "M", "L"],
            "rating": 4.7,
            "stock": 14,
        },
        {
            "id": 10,
            "name": "Merino Ribbed Knit",
            "brand": "Atelier Nord",
            "category": "Knitwear",
            "price": 380.00,
            "original_price": 380.00,
            "image": _img("photo-1620799140408-edc6dcb6d633"),
            "description": "Fine-gauge ribbed sweater in extra-fine merino wool.",
            "tags": ["knit", "merino"],
            "colors": ["Oat", "Espresso", "Ivory"],
            "sizes": ["S", "M", "L"],
            "rating": 4.6,
            "stock": 22,
        },
        {
            "id": 11,
            "name": "Silk Slip Dress",
            "brand": "Maison Lumiere",
            "category": "Dresses",
            "price": 690.00,
            "original_price": 820.00,
            "image": _img("photo-1595777457583-95e059d581b8"),
            "description": "Bias-cut silk slip with adjustable straps.",
            "tags": ["silk", "minimal"],
            "colors": ["Pearl", "Ink"],
            "sizes": ["XS", "S", "M", "L"],
            "rating": 4.8,
            "stock": 18,
        },
        {
            "id": 12,
            "name": "Wide-Leg Denim",
            "brand": "House of Ora",
            "category": "Trousers",
            "price": 320.00,
            "original_price": 320.00,
            "image": _img("photo-1541099649105-f69ad21f3246"),
            "description": "High-rise wide-leg denim in an organic cotton blend.",
            "tags": ["denim"],
            "colors": ["Indigo", "Ecru"],
            "sizes": ["24", "26", "28", "30", "32"],
            "rating": 4.5,
            "stock": 25,
        },
    ]

    search_query: str = ""
    active_category: str = "All"
    sort_by: str = "Featured"

    @rx.var
    def categories(self) -> list[str]:
        cats = ["All"] + sorted({p["category"] for p in self.products})
        return cats

    @rx.var
    def filtered_products(self) -> list[Product]:
        items = list(self.products)
        if self.active_category != "All":
            items = [p for p in items if p["category"] == self.active_category]
        if self.search_query:
            q = self.search_query.lower()
            items = [
                p
                for p in items
                if q in p["name"].lower()
                or q in p["brand"].lower()
                or q in p["category"].lower()
            ]
        if self.sort_by == "Price: Low to High":
            items.sort(key=lambda p: p["price"])
        elif self.sort_by == "Price: High to Low":
            items.sort(key=lambda p: -p["price"])
        elif self.sort_by == "Rating":
            items.sort(key=lambda p: -p["rating"])
        return items

    @rx.var
    def featured(self) -> list[Product]:
        return sorted(self.products, key=lambda p: -p["rating"])[:4]

    @rx.var
    def new_arrivals(self) -> list[Product]:
        return list(reversed(self.products))[:6]

    @rx.event
    def set_category(self, cat: str):
        self.active_category = cat

    @rx.event
    def set_search(self, q: str):
        self.search_query = q

    @rx.event
    def set_sort(self, s: str):
        self.sort_by = s

    @rx.var
    def current_product_id(self) -> int:
        try:
            return int(self.router.page.params.get("pid", "1"))
        except Exception:
            logging.exception("Unexpected error")
            return 1

    @rx.var
    def current_product(self) -> Product:
        pid = self.current_product_id
        for p in self.products:
            if p["id"] == pid:
                return p
        return self.products[0]

    @rx.var
    def related_products(self) -> list[Product]:
        cur = self.current_product
        return [
            p
            for p in self.products
            if p["category"] == cur["category"] and p["id"] != cur["id"]
        ][:4]