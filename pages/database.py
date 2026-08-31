import sqlite3
from pathlib import Path

from nicegui import ui

DB_PATH = Path(__file__).resolve().parents[1] / 'database' / 'poker_stats.db'


def get_table_names():
    if not DB_PATH.exists():
        return []

    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
    return [row[0] for row in rows]


def get_table_data(table_name: str, limit: int = 20):
    with sqlite3.connect(DB_PATH) as conn:
        columns = [
            description[0]
            for description in conn.execute(f'PRAGMA table_info("{table_name}")').description
        ]
        rows = conn.execute(f'SELECT * FROM "{table_name}" LIMIT {limit}').fetchall()

    return columns, rows


def render_database_page():
    ui.label('Database').classes('text-3xl font-bold mb-4')

    tables = get_table_names()
    if not tables:
        with ui.card().classes('w-full max-w-3xl'):
            ui.label('No database file found yet. Import a report from the parser page first.').classes('text-lg')
        ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('mt-4')
        return

    for table_name in tables:
        with ui.card().classes('w-full mt-4'):
            ui.label(table_name).classes('text-xl font-bold mb-2')
            columns, rows = get_table_data(table_name)

            if not rows:
                ui.label('This table does not contain any rows yet.').classes('text-sm text-gray-500')
                continue

            table_rows = [
                {'__rowid__': index, **{column: value for column, value in zip(columns, row)}}
                for index, row in enumerate(rows)
            ]

            ui.table(
                columns=[{'name': column, 'label': column, 'field': column, 'sortable': True} for column in columns],
                rows=table_rows,
                row_key='__rowid__',
            )

    ui.button('← Back to Home', on_click=lambda: ui.navigate.to('/')).classes('mt-4')
