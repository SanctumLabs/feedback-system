import unittest
from app.repositories.models import Base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


class BaseModelTestCases(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls.engine = create_engine("sqlite:///:memory:")
        cls.session = sessionmaker(bind=cls.engine)
        
        # Override schema for all models when using SQLite
        for table in Base.metadata.tables.values():
            table.schema = None
            
    @classmethod
    def tearDownClass(cls) -> None:
        with cls.session() as session:
            session.rollback()
            session.close()

    def setUp(self) -> None:
        Base.metadata.create_all(self.engine)

    def tearDown(self) -> None:
        Base.metadata.drop_all(self.engine)
