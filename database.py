from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url = "postgresql://postgres:sri%4013161@localhost:5432/mydatabase"
engine = create_engine(db_url)
sessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)