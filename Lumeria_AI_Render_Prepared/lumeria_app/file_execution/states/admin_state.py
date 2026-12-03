import reflex as rx
from file_execution.states.product_state import ProductState
import logging


class AdminState(rx.State):
    show_add_form: bool = False

    @rx.event
    def toggle_form(self):
        self.show_add_form = not self.show_add_form

    @rx.event
    async def add_product(self, form_data: dict):
        ps = await self.get_state(ProductState)
        try:
            price = float(form_data.get("price", "0"))
        except Exception:
            logging.exception("Unexpected error")
            price = 0.0
        try:
            stock = int(form_data.get("stock", "0"))
        except Exception:
            logging.exception("Unexpected error")
            stock = 0
        new_id = max((p["id"] for p in ps.products), default=0) + 1
        ps.products.append(
            {
                "id": new_id,
                "name": form_data.get("name", "Untitled"),
                "brand": form_data.get("brand", "Lumeria"),
                "category": form_data.get("category", "Accessories"),
                "price": price,
                "original_price": price,
                "image": form_data.get(
                    "image",
                    "https://images.unsplash.com/photo-1520975916090-3105956dac38?auto=format&fit=crop&w=900&q=80",
                ),
                "description": form_data.get("description", ""),
                "tags": [
                    t.strip()
                    for t in form_data.get("tags", "").split(",")
                    if t.strip()
                ],
                "colors": [
                    c.strip()
                    for c in form_data.get("colors", "Neutral").split(",")
                    if c.strip()
                ],
                "sizes": [
                    s.strip()
                    for s in form_data.get("sizes", "One Size").split(",")
                    if s.strip()
                ],
                "rating": 4.5,
                "stock": stock,
            }
        )
        self.show_add_form = False
        return rx.toast.success("Product added to catalogue")

    @rx.event
    async def delete_product(self, pid: int):
        ps = await self.get_state(ProductState)
        ps.products = [p for p in ps.products if p["id"] != pid]
        return rx.toast.success("Product removed")