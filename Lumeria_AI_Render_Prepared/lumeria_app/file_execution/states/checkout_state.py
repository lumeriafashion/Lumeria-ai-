import reflex as rx
from file_execution.states.cart_state import CartState


class CheckoutState(rx.State):
    step: int = 1
    email: str = ""
    full_name: str = ""
    address: str = ""
    city: str = ""
    postal_code: str = ""
    country: str = "United States"
    order_placed: bool = False
    order_id: str = ""

    @rx.event
    def next_step(self):
        if self.step < 3:
            self.step += 1

    @rx.event
    def prev_step(self):
        if self.step > 1:
            self.step -= 1

    @rx.event
    def set_step(self, s: int):
        self.step = s

    @rx.event
    def submit_shipping(self, form_data: dict):
        self.email = form_data.get("email", "")
        self.full_name = form_data.get("full_name", "")
        self.address = form_data.get("address", "")
        self.city = form_data.get("city", "")
        self.postal_code = form_data.get("postal_code", "")
        self.country = form_data.get("country", "United States")
        self.step = 2

    @rx.event
    def submit_demo_payment(self):
        # Demo-only flow: deliberately do not collect or store card details.
        self.step = 3

    @rx.event
    async def place_order(self):
        import random, string

        cart = await self.get_state(CartState)
        self.order_id = "LM-" + "".join(
            random.choices(string.ascii_uppercase + string.digits, k=8)
        )
        self.order_placed = True
        cart.items = []
        return rx.toast.info("Demo order created — no payment was processed")

    @rx.event
    def reset_checkout(self):
        self.step = 1
        self.order_placed = False
        self.order_id = ""