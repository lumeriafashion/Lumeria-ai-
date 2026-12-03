import reflex as rx
from file_execution.states.product_state import ProductState
from file_execution.components.product_card import product_card


def _filter_pill(cat: str) -> rx.Component:
    active = ProductState.active_category == cat
    return rx.el.button(
        cat,
        on_click=lambda: ProductState.set_category(cat),
        class_name=rx.cond(
            active,
            "px-6 py-2 text-xs tracking-[0.25em] uppercase bg-stone-900 text-amber-100 border border-stone-900",
            "px-6 py-2 text-xs tracking-[0.25em] uppercase bg-transparent text-stone-700 border border-stone-300 hover:border-stone-900",
        ),
    )


def discover_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                "THE COLLECTION",
                class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-4 text-center",
            ),
            rx.el.h1(
                "Discover",
                class_name="font-serif text-5xl md:text-6xl text-stone-900 text-center mb-6",
            ),
            rx.el.p(
                "A curated edit of our latest pieces, each crafted with intention.",
                class_name="text-stone-600 text-center max-w-xl mx-auto mb-4",
            ),
            rx.el.p(
                "MVP DEMONSTRATION CATALOGUE · SAMPLE PRODUCTS AND BRANDS · NOT CONFIRMED PARTNERSHIPS",
                class_name="text-[10px] tracking-[0.16em] text-amber-800 text-center mb-10",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="h-4 w-4 text-stone-400 absolute left-4 top-1/2 -translate-y-1/2",
                    ),
                    rx.el.input(
                        placeholder="Search the maison...",
                        default_value=ProductState.search_query,
                        on_change=ProductState.set_search.debounce(300),
                        class_name="w-full pl-11 pr-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm bg-white",
                    ),
                    class_name="relative flex-1",
                ),
                rx.el.select(
                    rx.el.option("Featured", value="Featured"),
                    rx.el.option(
                        "Price: Low to High", value="Price: Low to High"
                    ),
                    rx.el.option(
                        "Price: High to Low", value="Price: High to Low"
                    ),
                    rx.el.option("Rating", value="Rating"),
                    on_change=ProductState.set_sort,
                    class_name="px-6 py-3 border border-stone-300 bg-white text-sm focus:border-stone-900 outline-none appearance-none cursor-pointer min-w-[200px]",
                ),
                class_name="flex flex-col md:flex-row gap-4 max-w-3xl mx-auto mb-10",
            ),
            rx.el.div(
                rx.foreach(ProductState.categories, _filter_pill),
                class_name="flex flex-wrap gap-3 justify-center mb-14",
            ),
            rx.el.div(
                rx.foreach(ProductState.filtered_products, product_card),
                class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-8",
            ),
            rx.cond(
                ProductState.filtered_products.length() == 0,
                rx.el.div(
                    rx.icon(
                        "search-x",
                        class_name="h-12 w-12 text-stone-300 mx-auto mb-4",
                    ),
                    rx.el.p(
                        "No pieces match your search",
                        class_name="font-serif text-xl text-stone-700",
                    ),
                    class_name="text-center py-20",
                ),
                rx.fragment(),
            ),
            class_name="max-w-7xl mx-auto px-6 py-16",
        ),
        class_name="bg-[#faf7f2] min-h-screen",
    )