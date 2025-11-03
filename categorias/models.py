from sqlalchemy import Integer, String
from sqlalchemy import Mapped, mapped_column, relationship
from contrib.models import BaseModel



class CategoriaModel(BaseModel):
    __tablename__='categorias'
    
    pkd_id:Mapped[int]=mapped_column(Integer, primary_key=True)
    nome:Mapped[str]=mapped_column(String(50), unique=True, nullable=False)
    atleta:Mapped['AtletaModel']=relationship(back_populates='categoria')