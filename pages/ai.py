import asyncio
from pathlib import Path

from nicegui import ui

from ai.service import analyze_game_file

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / 'data'


def get_data_files():
    if not DATA_DIR.exists():
        return []
    return sorted(p.name for p in DATA_DIR.iterdir() if p.is_file())


def render_ai_page():
    ui.label('AI Coach').classes('text-3xl font-bold mb-4')

    status = ui.label('Select a file to analyze.').classes('text-sm text-gray-400 mb-2')
    spinner = ui.spinner(size='lg')
    spinner.visible = False

    with ui.element('div').classes(
        'w-full min-h-[350px] p-5 rounded-xl border border-gray-700 bg-[#111827] text-gray-100 overflow-auto'
    ) as output_container:
        output_box = ui.markdown('No output yet.').classes('prose prose-invert max-w-none')

    files = get_data_files()
    if not files:
        ui.label('No data files found.').classes('text-sm text-gray-500')
        ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('bg-gray-700 text-white mt-4')
        return

    selected_file = ui.select(files, value=files[0], label='Game file').classes('w-full max-w-xl')

    async def run_analysis():
        file_name = selected_file.value
        if not file_name:
            status.text = 'Please select a file first.'
            return

        status.text = 'Calling Gemini API...'
        spinner.visible = True
        output_box.content = 'Running...'
        button.disable()

        try:
            result = await asyncio.to_thread(analyze_game_file, str(DATA_DIR / file_name))
            status.text = 'Response received'
            output_box.content = result
        except Exception as exc:
            status.text = 'API call failed'
            output_box.content = str(exc)
        finally:
            spinner.visible = False
            button.enable()

    with ui.row().classes('w-full items-center gap-3'):
        button = ui.button('Run AI analysis', on_click=run_analysis).classes('bg-green-600 text-white')
        ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('bg-gray-700 text-white')
        spinner

    ui.label('API output').classes('text-lg font-semibold mt-4')
    status
    output_container
