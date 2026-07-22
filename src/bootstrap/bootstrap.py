from src.core.application import Application
from src.database import DatabaseConnection, DatabaseSchema


class Bootstrap:
    """
    Responsible for building the application.
    """

    def build(self) -> Application:
        app = Application()

        self.load_configuration(app)
        self.initialize_logger(app)
        self.initialize_database(app)
        self.initialize_services(app)

        return app

    def load_configuration(self, app: Application):
        """
        Load application configuration.
        """
        pass

    def initialize_logger(self, app: Application):
        """
        Initialize logging system.
        """
        pass

    def initialize_database(self, app: Application):
        """
        Initialize database schema.
        """

        connection = DatabaseConnection().connect()

        try:
            DatabaseSchema().create(connection)
        finally:
            connection.close()

    def initialize_services(self, app: Application):
        """
        Initialize application services.
        """
        pass
