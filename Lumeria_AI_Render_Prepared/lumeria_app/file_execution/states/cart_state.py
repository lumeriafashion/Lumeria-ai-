import reflex as rx
from typing import TypedDict
from file_execution.states.product_state import ProductState, Product


class CartItem(TypedDict):
    product_id: int
    name: str
    brand: str
    price: float
    image: str
    size: str
    color: str
    quantity: int


class CartState(rx.State):
    items: list[CartItem] = []
    is_open: bool = False
    selected_size: str = ""
    selected_color: str = ""

    @rx.event
    def toggle_drawer(self):
        self.is_open = not self.is_open

    @rx.event
    def close_drawer(self):
        self.is_open = False

    @rx.event
    def set_size(self, s: str):
        self.selected_size = s

    @rx.event
    def set_color(self, c: str):
        self.selected_color = c

    @rx.event
    async def add_from_product(self, product_id: int):
        ps = await self.get_state(ProductState)
        product: Product | None = None
        for p in ps.products:
            if p["id"] == product_id:
                product = p
                break
        if product is None:
            return

        # Use selected size/color if present and valid for this product, otherwise fallback to defaults
        size = self.selected_size
        if not size or size not in product["sizes"]:
            size = product["sizes"][0]

        color = self.selected_color
        if not color or color not in product["colors"]:
            color = product["colors"][0]

        for it in self.items:
            if (
                it["product_id"] == product_id
                and it["size"] == size
                and it["color"] == color
            ):
                it["quantity"] += 1
                self.is_open = True
                self.selected_size = ""
                self.selected_color = ""
                return rx.toast.success(f"Added {product['name']} to bag")

        self.items.append(
            {
                "product_id": product_id,
                "name": product["name"],
                "brand": product["brand"],
                "price": product["price"],
                "image": product["image"],
                "size": size,
                "color": color,
                "quantity": 1,
            }
        )
        self.is_open = True
        self.selected_size = ""
        self.selected_color = ""
        return rx.toast.success(f"Added {product['name']} to bag")

    @rx.event
    async def quick_add(self, product_id: int):
        ps = await self.get_state(ProductState)
        for p in ps.products:
            if p["id"] == product_id:
                for it in self.items:
                    if (
                        it["product_id"] == product_id
                        and it["size"] == p["sizes"][0]
                        and it["color"] == p["colors"][0]
                    ):
                        it["quantity"] += 1
                        self.is_open = True
                        return rx.toast.success(f"Added {p['name']} to bag")
                self.items.append(
                    {
                        "product_id": product_id,
                        "name": p["name"],
                        "brand": p["brand"],
                        "price": p["price"],
                        "image": p["image"],
                        "size": p["sizes"][0],
                        "color": p["colors"][0],
                        "quantity": 1,
                    }
                )
                self.is_open = True
                return rx.toast.success(f"Added {p['name']} to bag")

    @rx.event
    def remove(self, index: int):
        if 0 <= index < len(self.items):
            self.items.pop(index)

    @rx.event
    def increment(self, index: int):
        if 0 <= index < len(self.items):
            self.items[index]["quantity"] += 1

    @rx.event
    def decrement(self, index: int):
        if 0 <= index < len(self.items):
            if self.items[index]["quantity"] > 1:
                self.items[index]["quantity"] -= 1
            else:
                self.items.pop(index)

    @rx.event
    def clear(self):
        self.items = []

    @rx.var
    def subtotal(self) -> float:
        return sum(it["price"] * it["quantity"] for it in self.items)

    @rx.var
    def shipping(self) -> float:
        if self.subtotal == 0:
            return 0.0
        return 0.0 if self.subtotal >= 500 else 25.0

    @rx.var
    def tax(self) -> float:
        return round(self.subtotal * 0.08, 2)

    @rx.var
    def total(self) -> float:
        return round(self.subtotal + self.shipping + self.tax, 2)

    @rx.var
    def item_count(self) -> int:
        return sum(it["quantity"] for it in self.items)