from pathlib import Path

from nicegui import ui

from parser.report_parser import parse_file

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / 'data'
DB_PATH = PROJECT_ROOT / 'database' / 'poker_stats.db'


def get_data_files():
    if not DATA_DIR.exists():
        return []
    return sorted(p.name for p in DATA_DIR.iterdir() if p.is_file())


def handle_import(status_label, file_name: str):
    file_path = DATA_DIR / file_name
    if not file_path.exists():
        status_label.text = f'File not found: {file_name}'
        return
    try:
        parse_file(str(file_path), str(DB_PATH))
        status_label.text = f'Imported {file_name} into {DB_PATH.name}'
    except Exception as exc:
        status_label.text = f'Import failed for {file_name}: {exc}'


def render_parser_page():
    ui.label('Parser').classes('text-3xl font-bold mb-4')

    with ui.card().classes('w-full max-w-3xl'):
        ui.label('Available files in the data folder').classes('text-lg font-medium mb-2')

        files = get_data_files()
        if not files:
            ui.label('No files found in the data folder.').classes('text-sm text-gray-500')
        else:
            status = ui.label('Select a file to import into the database.').classes('mb-2')
            with ui.column().classes('w-full gap-2'):
                for filename in files:
                    ui.button(filename, on_click=lambda file_name=filename: handle_import(status, file_name)).classes('w-full justify-start')

    ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('mt-4')
