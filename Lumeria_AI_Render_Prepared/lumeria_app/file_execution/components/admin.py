import reflex as rx
from file_execution.states.product_state import ProductState, Product
from file_execution.states.admin_state import AdminState


def _row(p: Product) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.img(src=p["image"], class_name="w-14 h-14 object-cover"),
            class_name="p-4",
        ),
        rx.el.td(
            rx.el.p(p["name"], class_name="font-serif text-stone-900"),
            rx.el.p(
                p["brand"],
                class_name="text-xs text-amber-700 tracking-widest uppercase",
            ),
            class_name="p-4",
        ),
        rx.el.td(p["category"], class_name="p-4 text-sm text-stone-600"),
        rx.el.td(f"${p['price']:.0f}", class_name="p-4 text-sm font-medium"),
        rx.el.td(p["stock"], class_name="p-4 text-sm text-stone-600"),
        rx.el.td(
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: AdminState.delete_product(p["id"]),
                class_name="p-2 text-stone-500 hover:text-red-600",
            ),
            class_name="p-4",
        ),
        class_name="border-b border-stone-200 hover:bg-stone-50",
    )


def _add_form() -> rx.Component:
    return rx.el.form(
        rx.el.div(
            rx.el.h3(
                "Add New Piece",
                class_name="font-serif text-2xl text-stone-900 mb-6",
            ),
            rx.el.div(
                rx.el.input(
                    name="name",
                    placeholder="Name",
                    required=True,
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm",
                ),
                rx.el.input(
                    name="brand",
                    placeholder="Brand",
                    required=True,
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm",
                ),
                rx.el.input(
                    name="category",
                    placeholder="Category",
                    required=True,
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm",
                ),
                rx.el.input(
                    name="price",
                    type="number",
                    step="0.01",
                    placeholder="Price",
                    required=True,
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm",
                ),
                rx.el.input(
                    name="stock",
                    type="number",
                    placeholder="Stock",
                    required=True,
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm",
                ),
                rx.el.input(
                    name="image",
                    placeholder="Image URL",
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm",
                ),
                rx.el.input(
                    name="colors",
                    placeholder="Colors (comma separated)",
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm col-span-2",
                ),
                rx.el.input(
                    name="sizes",
                    placeholder="Sizes (comma separated)",
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm col-span-2",
                ),
                rx.el.input(
                    name="tags",
                    placeholder="Tags (comma separated)",
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm col-span-2",
                ),
                rx.el.textarea(
                    name="description",
                    placeholder="Description",
                    class_name="px-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm col-span-2 h-24",
                ),
                class_name="grid grid-cols-2 gap-4",
            ),
            rx.el.div(
                rx.el.button(
                    "Cancel",
                    type="button",
                    on_click=AdminState.toggle_form,
                    class_name="border border-stone-900 text-stone-900 hover:bg-stone-100 px-8 py-3 text-xs tracking-[0.3em] uppercase",
                ),
                rx.el.button(
                    "Add to Catalogue",
                    type="submit",
                    class_name="bg-stone-900 hover:bg-stone-800 text-amber-100 px-8 py-3 text-xs tracking-[0.3em] uppercase",
                ),
                class_name="flex justify-end gap-3 mt-6",
            ),
            class_name="bg-white p-8 border border-stone-200",
        ),
        on_submit=AdminState.add_product,
        reset_on_submit=True,
    )


def admin_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "ATELIER",
                        class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-2",
                    ),
                    rx.el.h1(
                        "Catalogue Administration",
                        class_name="font-serif text-4xl text-stone-900",
                    ),
                ),
                rx.el.button(
                    rx.icon("plus", class_name="h-4 w-4 mr-2 inline"),
                    "Add Piece",
                    on_click=AdminState.toggle_form,
                    class_name="bg-stone-900 hover:bg-stone-800 text-amber-100 px-6 py-3 text-xs tracking-[0.3em] uppercase font-medium",
                ),
                class_name="flex items-end justify-between mb-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "Total Pieces",
                        class_name="text-xs tracking-[0.25em] uppercase text-stone-500 mb-2",
                    ),
                    rx.el.p(
                        ProductState.products.length(),
                        class_name="font-serif text-4xl text-stone-900",
                    ),
                    class_name="bg-white p-6 border border-stone-200",
                ),
                rx.el.div(
                    rx.el.p(
                        "Categories",
                        class_name="text-xs tracking-[0.25em] uppercase text-stone-500 mb-2",
                    ),
                    rx.el.p(
                        ProductState.categories.length() - 1,
                        class_name="font-serif text-4xl text-stone-900",
                    ),
                    class_name="bg-white p-6 border border-stone-200",
                ),
                rx.el.div(
                    rx.el.p(
                        "On Sale",
                        class_name="text-xs tracking-[0.25em] uppercase text-stone-500 mb-2",
                    ),
                    rx.el.p(
                        "3", class_name="font-serif text-4xl text-amber-700"
                    ),
                    class_name="bg-white p-6 border border-stone-200",
                ),
                rx.el.div(
                    rx.el.p(
                        "Avg Rating",
                        class_name="text-xs tracking-[0.25em] uppercase text-stone-500 mb-2",
                    ),
                    rx.el.p(
                        "4.7", class_name="font-serif text-4xl text-stone-900"
                    ),
                    class_name="bg-white p-6 border border-stone-200",
                ),
                class_name="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8",
            ),
            rx.cond(
                AdminState.show_add_form,
                rx.el.div(_add_form(), class_name="mb-8"),
                rx.fragment(),
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "",
                                class_name="p-4 text-left text-xs tracking-[0.25em] uppercase text-stone-600",
                            ),
                            rx.el.th(
                                "Piece",
                                class_name="p-4 text-left text-xs tracking-[0.25em] uppercase text-stone-600",
                            ),
                            rx.el.th(
                                "Category",
                                class_name="p-4 text-left text-xs tracking-[0.25em] uppercase text-stone-600",
                            ),
                            rx.el.th(
                                "Price",
                                class_name="p-4 text-left text-xs tracking-[0.25em] uppercase text-stone-600",
                            ),
                            rx.el.th(
                                "Stock",
                                class_name="p-4 text-left text-xs tracking-[0.25em] uppercase text-stone-600",
                            ),
                            rx.el.th("", class_name="p-4"),
                            class_name="bg-[#faf7f2] border-b border-stone-200",
                        ),
                    ),
                    rx.el.tbody(
                        rx.foreach(ProductState.products, _row),
                    ),
                    class_name="w-full table-auto bg-white",
                ),
                class_name="border border-stone-200 overflow-hidden",
            ),
            class_name="max-w-7xl mx-auto px-6 py-12",
        ),
        class_name="bg-[#faf7f2] min-h-screen",
    )