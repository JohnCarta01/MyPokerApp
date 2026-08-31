from nicegui import ui


def render_train_page():
    ui.label('Training Ground').classes('text-3xl font-bold mb-4')
    with ui.card().classes('w-full'):
        ui.label('This screen will include drills, review prompts, and poker training exercises.').classes('text-lg')
        ui.label('Planned sections: scenario practice, hand review, and coaching prompts.')

    ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('mt-4')
