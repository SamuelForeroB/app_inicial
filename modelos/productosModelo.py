from flask_sqlalchemy import SQLAlchemy
from conexion.config import app, db  


class Producto(db.Model):
    __tablename__ = 'producto'
    
    id = db.Column('id_producto', db.Integer, primary_key=True)
    nom_prod = db.Column('nombre', db.String(100), unique=True, nullable=False)
    provedor = db.Column('proveedor', db.String(150), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'nom_prod': self.nom_prod,
            'provedor': self.provedor
        }