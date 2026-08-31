from nicegui import ui


def render_game_page():
    ui.label('My Game Analysis').classes('text-3xl font-bold mb-4')
    with ui.card().classes('w-full'):
        ui.label('This screen will contain self-analysis insights, leak detection, and table-level review.').classes('text-lg')
        ui.label('Planned sections: player stats, overbetting review, bluffing trends, and session summaries.')

    ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('mt-4')
