from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLALCHEMY_DATABASE_URL = 'postgresql://<username>:<password>@<ip-address/hodstname>/<database_name>'

SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:prajay14@localhost/FastApi'
# thid is not hard coded like this, just for practice 

# Engine is responsible to connect sqlachemy to postgres database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit = False, autoflush=False, bind= engine)

Base = declarative_base()