import argparse

from nicegui import ui

from pages.ai import render_ai_page
from pages.game import render_game_page
from pages.home import render_home_page
from pages.oppo import render_oppo_page
from pages.train import render_train_page
from pages.parser import render_parser_page
from pages.database import render_database_page


def render_page(path: str):
    if path == '/':
        render_home_page()
    elif path == '/game':
        render_game_page()
    elif path == '/oppo':
        render_oppo_page()
    elif path == '/ai':
        render_ai_page()
    elif path == '/train':
        render_train_page()
    elif path == '/parser':
        render_parser_page()
    elif path == '/database':
        render_database_page()
    else:
        render_home_page()


@ui.page('/')
def home_page():
    render_page('/')


@ui.page('/game')
def game_page():
    render_page('/game')


@ui.page('/oppo')
def oppo_page():
    render_page('/oppo')


@ui.page('/ai')
def ai_page():
    render_page('/ai')


@ui.page('/train')
def train_page():
    render_page('/train')

@ui.page('/parser')
def parser_page():
    render_page('/parser')

@ui.page('/database')
def database_page():
    render_page('/database')


def main():
    parser = argparse.ArgumentParser(description='Run the MyPokerStats NiceGUI app.')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8081)
    args = parser.parse_args()

    ui.run(
        title='MyPokerStats',
        host=args.host,
        port=args.port,
        reload=False,
        native=True,
    )


if __name__ == '__main__':
    main()
