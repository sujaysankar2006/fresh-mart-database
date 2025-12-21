
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

management_url="sqlite:///fresh_mart.db"
engine=create_engine(management_url,echo=True)
Base=declarative_base()
sessionLocal=sessionmaker(bind=engine)
