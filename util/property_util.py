
import configparser
from pathlib import Path


class PropertyUtil:

    @staticmethod
    def getPropertyString():

        config = configparser.ConfigParser()

        config_path = Path(__file__).resolve().parent.parent / "config.ini"
        config.read(config_path)

        if not config.has_section("DATABASE"):
            raise ValueError("DATABASE section missing in config.ini")

        db = config["DATABASE"]

        connection_string = (
            f"DRIVER={{{db['driver']}}};"
            f"SERVER={db['hostname']};"
            f"DATABASE={db['database']};"
        )

        if db.getboolean("trusted_connection"):
            connection_string += "Trusted_Connection=yes;"
        else:
            connection_string += (
                f"UID={db['username']};"
                f"PWD={db['password']};"
            )

        connection_string += (
            f"Encrypt={db['encrypt']};"
            f"TrustServerCertificate={db['trust_server_certificate']};"
        )

        return connection_string
