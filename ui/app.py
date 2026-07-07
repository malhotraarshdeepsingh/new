from config import configure_page

from components.header import render as render_header


def main():

    configure_page()

    render_header()


if __name__ == "__main__":

    main()