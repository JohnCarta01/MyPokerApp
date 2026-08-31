from nicegui import ui


def render_home_page():
    ui.label('MyPokerStats').classes('text-4xl font-bold mb-4')

    with ui.grid(columns=3).classes('w-full gap-0 h-[60vh]'):
        with ui.element('div').classes('w-full h-full'):
            ui.button(
                'My Game Analysis',
                on_click=lambda: ui.navigate.to('/game'),
            ).classes(
                'w-full h-full text-3xl font-bold text-white bg-blue-600 border-0 rounded-none'
            )

        with ui.element('div').classes('w-full h-full'):
            ui.button(
                'My Oppo Analysis',
                on_click=lambda: ui.navigate.to('/oppo'),
            ).classes(
                'w-full h-full text-3xl font-bold text-white bg-orange-500 border-0 rounded-none'
            )

        with ui.element('div').classes('w-full h-full'):
            ui.button(
                'AI Coach',
                on_click=lambda: ui.navigate.to('/ai'),
            ).classes(
                'w-full h-full text-3xl font-bold text-white bg-green-600 border-0 rounded-none'
            )

        with ui.element('div').classes('w-full h-full'):
            ui.button(
                'Training Ground',
                on_click=lambda: ui.navigate.to('/train'),
            ).classes(
                'w-full h-full text-3xl font-bold text-white bg-red-600 border-0 rounded-none'
            )

        with ui.element('div').classes('w-full h-full'):
            ui.button(
                'Parser',
                on_click=lambda: ui.navigate.to('/parser'),
            ).classes(
                'w-full h-full text-3xl font-bold text-white bg-yellow-600 border-0 rounded-none'
            )

        with ui.element('div').classes('w-full h-full'):
            ui.button(
                'Database',
                on_click=lambda: ui.navigate.to('/database'),
            ).classes(
                'w-full h-full text-3xl font-bold text-white bg-yellow-600 border-0 rounded-none'
            )
