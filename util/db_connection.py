
import pyodbc
from util.property_util import PropertyUtil


class DBConnection:

    connection = None

    @staticmethod
    def getConnection():

        if DBConnection.connection is None:
            connection_string = PropertyUtil.getPropertyString()

            DBConnection.connection = pyodbc.connect(
                connection_string,
                timeout=10
            )

        return DBConnection.connection
