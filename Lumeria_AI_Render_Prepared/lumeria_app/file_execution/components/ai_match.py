import reflex as rx
from file_execution.states.ai_match_state import AIMatchState
from file_execution.states.outfit_upload_state import OutfitUploadState
from file_execution.states.weather_state import WeatherState
from file_execution.components.product_card import product_card

UPLOAD_ID = "outfit_inspo_upload"


def _outfit_upload_section() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("camera", class_name="h-6 w-6 text-amber-600 mb-3"),
            rx.el.p(
                "OUTFIT INSPIRATION",
                class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-2",
            ),
            rx.el.h2(
                "Scan a look you love",
                class_name="font-serif text-3xl text-stone-900 mb-3",
            ),
            rx.el.p(
                "Upload an image of an outfit and our stylist will read its palette and mood, then compose a matching edit from the maison.",
                class_name="text-stone-600 leading-relaxed max-w-xl mb-6",
            ),
            rx.upload.root(
                rx.el.div(
                    rx.icon(
                        "cloud-upload",
                        class_name="h-10 w-10 text-amber-600 mb-3",
                    ),
                    rx.el.p(
                        "Drop an inspiration image",
                        class_name="font-serif text-lg text-stone-900",
                    ),
                    rx.el.p(
                        "or click to browse · JPG, PNG · up to 5MB",
                        class_name="text-xs tracking-widest uppercase text-stone-500 mt-1",
                    ),
                    class_name="flex flex-col items-center justify-center py-10 px-6 border-2 border-dashed border-stone-300 hover:border-amber-600 bg-[#faf7f2]/60 cursor-pointer transition-colors",
                ),
                id=UPLOAD_ID,
                accept={
                    "image/png": [".png"],
                    "image/jpeg": [".jpg", ".jpeg"],
                    "image/webp": [".webp"],
                },
                multiple=False,
                max_files=1,
                max_size=5 * 1024 * 1024,
                on_drop=OutfitUploadState.handle_upload(
                    rx.upload_files(upload_id=UPLOAD_ID)
                ),
            ),
            rx.cond(
                OutfitUploadState.analysis_error != "",
                rx.el.div(
                    rx.icon("triangle-alert", class_name="h-4 w-4 mr-2 inline"),
                    OutfitUploadState.analysis_error,
                    class_name="mt-4 px-4 py-3 bg-red-50 border border-red-200 text-red-700 text-sm",
                ),
                rx.fragment(),
            ),
            class_name="",
        ),
        rx.cond(
            OutfitUploadState.is_analyzing,
            rx.el.div(
                rx.spinner(),
                rx.el.p(
                    "Reading your inspiration...",
                    class_name="ml-3 text-sm tracking-widest uppercase text-stone-600",
                ),
                class_name="flex items-center justify-center py-16 mt-6 border border-stone-200 bg-[#faf7f2]/60",
            ),
            rx.cond(
                OutfitUploadState.uploaded_image != "",
                rx.el.div(
                    rx.el.div(
                        rx.el.img(
                            src=rx.get_upload_url(
                                OutfitUploadState.uploaded_image
                            ),
                            class_name="w-full h-80 object-cover bg-stone-100",
                        ),
                        rx.el.button(
                            rx.icon("x", class_name="h-4 w-4"),
                            on_click=OutfitUploadState.clear_upload,
                            class_name="absolute top-3 right-3 bg-white/90 hover:bg-white p-2 border border-stone-200",
                        ),
                        class_name="relative",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "READ",
                            class_name="text-[10px] tracking-[0.3em] uppercase text-amber-700 font-semibold mb-2",
                        ),
                        rx.el.p(
                            OutfitUploadState.analysis_summary,
                            class_name="text-stone-700 italic leading-relaxed mb-5",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.p(
                                    "PALETTE",
                                    class_name="text-[10px] tracking-[0.25em] uppercase text-stone-500 mb-1",
                                ),
                                rx.el.p(
                                    OutfitUploadState.detected_palette,
                                    class_name="font-serif text-lg text-stone-900",
                                ),
                            ),
                            rx.el.div(
                                rx.el.p(
                                    "TONE",
                                    class_name="text-[10px] tracking-[0.25em] uppercase text-stone-500 mb-1",
                                ),
                                rx.el.p(
                                    OutfitUploadState.detected_tone,
                                    class_name="font-serif text-lg text-stone-900",
                                ),
                            ),
                            rx.el.div(
                                rx.el.p(
                                    "COLOURS",
                                    class_name="text-[10px] tracking-[0.25em] uppercase text-stone-500 mb-1",
                                ),
                                rx.el.p(
                                    OutfitUploadState.detected_colors.join(
                                        " · "
                                    ),
                                    class_name="font-serif text-lg text-stone-900",
                                ),
                            ),
                            class_name="grid grid-cols-3 gap-4 pt-4 border-t border-stone-200",
                        ),
                        class_name="p-6 bg-[#faf7f2] border-t border-stone-200",
                    ),
                    class_name="mt-6 border border-stone-200 bg-white overflow-hidden",
                ),
                rx.fragment(),
            ),
        ),
        rx.cond(
            OutfitUploadState.outfit_recommendations.length() > 0,
            rx.el.div(
                rx.el.div(
                    rx.icon("gem", class_name="h-4 w-4 text-amber-600 mr-2"),
                    rx.el.h3(
                        "Composed for your inspiration",
                        class_name="font-serif text-2xl text-stone-900",
                    ),
                    class_name="flex items-center mt-10 mb-6",
                ),
                rx.el.div(
                    rx.foreach(
                        OutfitUploadState.outfit_recommendations, product_card
                    ),
                    class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6",
                ),
            ),
            rx.fragment(),
        ),
        class_name="bg-white p-8 md:p-10 border border-stone-200 mb-10",
    )


def _weather_icon_tag(code: rx.Var) -> rx.Component:
    return rx.match(
        code,
        (0, rx.icon("sun", class_name="h-8 w-8 text-amber-500")),
        (1, rx.icon("sun", class_name="h-8 w-8 text-amber-500")),
        (2, rx.icon("cloud-sun", class_name="h-8 w-8 text-amber-600")),
        (3, rx.icon("cloud", class_name="h-8 w-8 text-stone-500")),
        (45, rx.icon("cloud-fog", class_name="h-8 w-8 text-stone-500")),
        (48, rx.icon("cloud-fog", class_name="h-8 w-8 text-stone-500")),
        (51, rx.icon("cloud-drizzle", class_name="h-8 w-8 text-stone-600")),
        (53, rx.icon("cloud-drizzle", class_name="h-8 w-8 text-stone-600")),
        (55, rx.icon("cloud-drizzle", class_name="h-8 w-8 text-stone-600")),
        (61, rx.icon("cloud-rain", class_name="h-8 w-8 text-blue-600")),
        (63, rx.icon("cloud-rain", class_name="h-8 w-8 text-blue-600")),
        (65, rx.icon("cloud-rain-wind", class_name="h-8 w-8 text-blue-700")),
        (71, rx.icon("snowflake", class_name="h-8 w-8 text-blue-400")),
        (73, rx.icon("snowflake", class_name="h-8 w-8 text-blue-400")),
        (75, rx.icon("snowflake", class_name="h-8 w-8 text-blue-500")),
        (95, rx.icon("cloud-lightning", class_name="h-8 w-8 text-amber-700")),
        rx.icon("cloud", class_name="h-8 w-8 text-stone-500"),
    )


def _weather_section() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("map-pin", class_name="h-6 w-6 text-amber-600 mb-3"),
            rx.el.p(
                "CLIMATE-AWARE STYLING",
                class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-2",
            ),
            rx.el.h2(
                "Where are you dressing?",
                class_name="font-serif text-3xl text-stone-900 mb-3",
            ),
            rx.el.p(
                "Enter a city and we'll consult live conditions to suggest pieces suited to today's climate.",
                class_name="text-stone-600 leading-relaxed max-w-xl mb-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="h-4 w-4 text-stone-400 absolute left-4 top-1/2 -translate-y-1/2",
                    ),
                    rx.el.input(
                        placeholder="Milano, Paris, Tokyo...",
                        default_value=WeatherState.location_query,
                        on_change=WeatherState.set_location_query.debounce(200),
                        class_name="w-full pl-11 pr-4 py-3 border border-stone-300 focus:border-stone-900 outline-none text-sm bg-white",
                    ),
                    class_name="relative flex-1",
                ),
                rx.el.button(
                    rx.cond(
                        WeatherState.is_loading,
                        rx.el.div(
                            rx.spinner(),
                            rx.el.span("Consulting...", class_name="ml-2"),
                            class_name="flex items-center justify-center",
                        ),
                        rx.el.span("Consult Weather"),
                    ),
                    on_click=WeatherState.fetch_weather,
                    disabled=WeatherState.is_loading,
                    class_name="bg-stone-900 hover:bg-stone-800 text-amber-100 px-8 py-3 text-xs tracking-[0.3em] uppercase font-medium disabled:opacity-60",
                ),
                class_name="flex flex-col md:flex-row gap-3",
            ),
            rx.cond(
                WeatherState.weather_error != "",
                rx.el.div(
                    rx.icon("triangle-alert", class_name="h-4 w-4 mr-2 inline"),
                    WeatherState.weather_error,
                    class_name="mt-4 px-4 py-3 bg-red-50 border border-red-200 text-red-700 text-sm",
                ),
                rx.fragment(),
            ),
        ),
        rx.cond(
            WeatherState.has_weather,
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        _weather_icon_tag(WeatherState.weather_code),
                        rx.el.div(
                            rx.el.p(
                                f"{WeatherState.location_name}, {WeatherState.location_country}",
                                class_name="font-serif text-2xl text-stone-900",
                            ),
                            rx.el.p(
                                WeatherState.weather_description,
                                class_name="text-xs tracking-[0.25em] uppercase text-amber-700 font-semibold",
                            ),
                            class_name="ml-4",
                        ),
                        class_name="flex items-center",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.p(
                                f"{WeatherState.temperature:.0f}°",
                                class_name="font-serif text-5xl text-stone-900",
                            ),
                            rx.el.p(
                                f"feels {WeatherState.apparent_temperature:.0f}°",
                                class_name="text-xs tracking-widest uppercase text-stone-500",
                            ),
                        ),
                        class_name="",
                    ),
                    class_name="flex items-center justify-between p-6 bg-[#faf7f2] border border-stone-200",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.p(
                            "HUMIDITY",
                            class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 mb-1",
                        ),
                        rx.el.p(
                            f"{WeatherState.humidity}%",
                            class_name="font-serif text-xl text-stone-900",
                        ),
                        class_name="p-4 border border-stone-200 bg-white",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "WIND",
                            class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 mb-1",
                        ),
                        rx.el.p(
                            f"{WeatherState.wind_speed:.0f} km/h",
                            class_name="font-serif text-xl text-stone-900",
                        ),
                        class_name="p-4 border border-stone-200 bg-white",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "PRECIP",
                            class_name="text-[10px] tracking-[0.3em] uppercase text-stone-500 mb-1",
                        ),
                        rx.el.p(
                            f"{WeatherState.precipitation:.1f} mm",
                            class_name="font-serif text-xl text-stone-900",
                        ),
                        class_name="p-4 border border-stone-200 bg-white",
                    ),
                    class_name="grid grid-cols-3 gap-3 mt-3",
                ),
                rx.el.div(
                    rx.icon(
                        "sparkles",
                        class_name="h-4 w-4 text-amber-600 mr-2 mt-1 shrink-0",
                    ),
                    rx.el.p(
                        WeatherState.styling_advice,
                        class_name="text-stone-700 italic leading-relaxed",
                    ),
                    class_name="flex items-start p-5 mt-4 bg-stone-950 text-stone-100 border border-stone-950",
                ),
                rx.cond(
                    WeatherState.climate_recommendations.length() > 0,
                    rx.el.div(
                        rx.el.h3(
                            "Suited to your climate",
                            class_name="font-serif text-2xl text-stone-900 mt-8 mb-5",
                        ),
                        rx.el.div(
                            rx.foreach(
                                WeatherState.climate_recommendations,
                                product_card,
                            ),
                            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6",
                        ),
                    ),
                    rx.fragment(),
                ),
                class_name="mt-6",
            ),
            rx.fragment(),
        ),
        class_name="bg-white p-8 md:p-10 border border-stone-200 mb-10",
    )


def _select_group(
    label: str, options: list[str], value: rx.Var, on_change
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="block text-xs tracking-[0.25em] uppercase text-stone-700 font-semibold mb-3",
        ),
        rx.el.div(
            rx.foreach(
                options,
                lambda opt: rx.el.button(
                    opt,
                    on_click=lambda: on_change(opt),
                    type="button",
                    class_name=rx.cond(
                        value == opt,
                        "px-5 py-2 text-xs tracking-wider bg-stone-900 text-amber-100 border border-stone-900",
                        "px-5 py-2 text-xs tracking-wider bg-white text-stone-700 border border-stone-300 hover:border-stone-900",
                    ),
                ),
            ),
            class_name="flex flex-wrap gap-2",
        ),
        class_name="mb-8",
    )


def ai_match_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "sparkles", class_name="h-8 w-8 text-amber-600 mx-auto mb-4"
                ),
                rx.el.p(
                    "AI STYLIST",
                    class_name="text-xs tracking-[0.4em] text-amber-700 font-semibold mb-3 text-center",
                ),
                rx.el.h1(
                    "Your Personal Atelier",
                    class_name="font-serif text-5xl md:text-6xl text-stone-900 text-center mb-4",
                ),
                rx.el.p(
                    "Answer three questions. Receive a curated look composed from the maison.",
                    class_name="text-stone-600 text-center max-w-xl mx-auto mb-14",
                ),
                class_name="",
            ),
            rx.el.div(
                rx.el.div(
                    _select_group(
                        "Occasion",
                        AIMatchState.occasions,
                        AIMatchState.occasion,
                        AIMatchState.set_occasion,
                    ),
                    _select_group(
                        "Style",
                        AIMatchState.styles,
                        AIMatchState.style,
                        AIMatchState.set_style,
                    ),
                    _select_group(
                        "Palette",
                        AIMatchState.palettes,
                        AIMatchState.palette,
                        AIMatchState.set_palette,
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Budget",
                            rx.el.span(
                                f" · ${AIMatchState.budget}",
                                class_name="text-amber-700 font-normal",
                            ),
                            class_name="block text-xs tracking-[0.25em] uppercase text-stone-700 font-semibold mb-3",
                        ),
                        rx.el.input(
                            type="range",
                            min="200",
                            max="3000",
                            step="100",
                            default_value=AIMatchState.budget.to_string(),
                            on_change=AIMatchState.set_budget.throttle(200),
                            class_name="w-full accent-amber-700",
                        ),
                        class_name="mb-8",
                    ),
                    rx.el.button(
                        rx.cond(
                            AIMatchState.is_matching,
                            rx.el.div(
                                rx.spinner(),
                                rx.el.span(
                                    "Composing your look...", class_name="ml-3"
                                ),
                                class_name="flex items-center justify-center",
                            ),
                            rx.el.div(
                                rx.icon("sparkles", class_name="h-4 w-4 mr-2"),
                                rx.el.span("Generate My Look"),
                                class_name="flex items-center justify-center",
                            ),
                        ),
                        on_click=AIMatchState.find_matches,
                        disabled=AIMatchState.is_matching,
                        class_name="w-full bg-stone-900 hover:bg-stone-800 text-amber-100 py-4 text-xs tracking-[0.3em] uppercase font-medium disabled:opacity-60",
                    ),
                    class_name="bg-white p-10 border border-stone-200 rounded-sm",
                ),
                rx.el.div(
                    rx.cond(
                        AIMatchState.matches.length() > 0,
                        rx.el.div(
                            rx.el.div(
                                rx.icon(
                                    "sparkles",
                                    class_name="h-5 w-5 text-amber-600 mr-2",
                                ),
                                rx.el.h3(
                                    "The Stylist Says",
                                    class_name="font-serif text-xl text-stone-900",
                                ),
                                class_name="flex items-center mb-3",
                            ),
                            rx.el.p(
                                AIMatchState.reasoning,
                                class_name="text-stone-600 leading-relaxed mb-8 italic",
                            ),
                            rx.el.div(
                                rx.foreach(AIMatchState.matches, product_card),
                                class_name="grid grid-cols-1 sm:grid-cols-2 gap-6",
                            ),
                        ),
                        rx.el.div(
                            rx.icon(
                                "gem",
                                class_name="h-16 w-16 text-stone-300 mx-auto mb-4",
                            ),
                            rx.el.p(
                                "Your curated look will appear here",
                                class_name="font-serif text-xl text-stone-500 text-center",
                            ),
                            class_name="flex flex-col items-center justify-center h-full py-16 border border-dashed border-stone-300 rounded-sm bg-white/40",
                        ),
                    ),
                    class_name="",
                ),
                class_name="grid lg:grid-cols-2 gap-10 mb-14",
            ),
            _outfit_upload_section(),
            _weather_section(),
            class_name="max-w-6xl mx-auto px-6 py-16",
        ),
        class_name="bg-[#faf7f2] min-h-screen",
    )