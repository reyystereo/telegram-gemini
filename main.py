from src.bootstrap.bootstrap import Bootstrap


def main():
    bootstrap = Bootstrap()

    app = bootstrap.build()

    app.initialize()
    app.start()
    app.run()
    app.stop()
    app.shutdown()


if __name__ == "__main__":
    main()
