import reflex as rx
from file_execution.components.nav import nav
from file_execution.components.footer import footer
from file_execution.components.cart import cart_drawer
from file_execution.components.home import home_page
from file_execution.components.discover import discover_page
from file_execution.components.ai_match import ai_match_page
from file_execution.components.checkout import checkout_page
from file_execution.components.product_detail import product_detail_page


def _shell(content: rx.Component) -> rx.Component:
    return rx.el.div(
        nav(),
        rx.el.main(content),
        footer(),
        cart_drawer(),
        class_name="font-['Inter'] bg-[#faf7f2] text-stone-900 min-h-screen",
    )


def index() -> rx.Component:
    return _shell(home_page())


def discover() -> rx.Component:
    return _shell(discover_page())


def ai_match() -> rx.Component:
    return _shell(ai_match_page())


def checkout() -> rx.Component:
    return _shell(checkout_page())


def product_detail() -> rx.Component:
    return _shell(product_detail_page())


app = rx.App(
    theme=rx.theme(appearance="light"),
    stylesheets=["/lumeria.css"],
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)

app.add_page(product_detail, route="/product/[pid]")
app.add_page(discover, route="/discover")
app.add_page(ai_match, route="/ai-match")
app.add_page(checkout, route="/checkout")
app.add_page(index, route="/")