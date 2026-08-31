from nicegui import ui


def render_oppo_page():
    ui.label('My Oppo Analysis').classes('text-3xl font-bold mb-4')
    with ui.card().classes('w-full'):
        ui.label('This screen will contain opponent profiling, exploit notes, and counter-strategy guidance.').classes('text-lg')
        ui.label('Planned sections: tendencies, level analysis, and note suggestions to use in-game.')

    ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('mt-4')
