import logging
import sqlalchemy
from sqlalchemy import text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError

logger = logging.getLogger(__name__)


class DatabaseConnector:
    """Simple DB connector wrapper using SQLAlchemy.

    Usage:
        conn = DatabaseConnector('ibm_db_sa://user:pass@host:port/db')
        res = conn.test_connection()
    """

    def __init__(self, db_url: str):
        self.db_url = db_url
        self.engine: Engine | None = None

    def _create_engine(self):
        # lazy create engine
        if self.engine is None:
            # create_engine may raise before returning, wrap where used
            self.engine = sqlalchemy.create_engine(self.db_url)
        return self.engine

    def test_connection(self):
        """Try to connect and run a simple query. Capture all SQLAlchemy exceptions.

        Returns a dict with 'success': bool and either 'message' or 'error' keys.
        The 'error' value is a structured object: { type, message, orig (optional) }.
        """
        try:
            logger.info("Attempting DB connection to %s", self.db_url)
            engine = self._create_engine()
            # connect and run a lightweight query
            with engine.connect() as conn:
                # DB2 supports SELECT 1 FROM sysibm.sysdummy1 but many drivers accept simple SELECT 1
                try:
                    res = conn.execute(text('SELECT 1'))
                except Exception:
                    # fallback to DB2-specific test
                    res = conn.execute(text('SELECT 1 FROM sysibm.sysdummy1'))
                # fetchone may not be necessary; we primarily test that execute returned
                _ = res.fetchone()
            logger.info("DB connection and test query succeeded")
            return {'success': True, 'message': 'Connected and executed test query.'}

        except SQLAlchemyError as e:
            # captures all SQLAlchemy-related errors
            # Attempt to extract DBAPI original exception if present for more detail
            orig = getattr(e, 'orig', None)
            orig_text = str(orig) if orig is not None else None
            logger.exception("SQLAlchemy error while connecting to %s: %s", self.db_url, e)
            return {
                'success': False,
                'error': {
                    'type': e.__class__.__name__,
                    'message': str(e),
                    'orig': orig_text,
                },
            }
        except Exception as e:
            # catch-all for non-SQLAlchemy exceptions
            logger.exception("Unexpected error while connecting to %s: %s", self.db_url, e)
            return {
                'success': False,
                'error': {
                    'type': e.__class__.__name__,
                    'message': str(e),
                },
            }
