from sqlalchemy import (create_engine, Column, Integer, String,
                        ForeignKey, Date)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

engine = create_engine("mysql+pymysql://root:wijdanzagouri2007@localhost/universite_python")
Session = sessionmaker(bind=engine)
Base = declarative_base()

class Etudiant(Base):
    __tablename__ = "ETUDIANT"
    id    = Column(Integer, primary_key=True)
    nom   = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    inscriptions = relationship("Inscription", back_populates="etudiant")

class Professeur(Base):
    __tablename__ = "PROFESSEUR"
    id  = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False)

class Cours(Base):
    __tablename__ = "COURS"
    id      = Column(Integer, primary_key=True)
    titre   = Column(String(150), nullable=False)
    credits = Column(Integer, nullable=False)

class Enseignement(Base):
    __tablename__ = "ENSEIGNEMENT"
    id            = Column(Integer, primary_key=True)
    professeur_id = Column(ForeignKey("PROFESSEUR.id"), nullable=False)
    cours_id      = Column(ForeignKey("COURS.id"), nullable=False)

class Inscription(Base):
    __tablename__ = "INSCRIPTION"
    id               = Column(Integer, primary_key=True)
    etudiant_id      = Column(ForeignKey("ETUDIANT.id"), nullable=False)
    cours_id         = Column(ForeignKey("COURS.id"), nullable=False)
    date_inscription = Column(Date)
    etudiant = relationship("Etudiant", back_populates="inscriptions")

class Examen(Base):
    __tablename__ = "EXAMEN"
    id             = Column(Integer, primary_key=True)
    inscription_id = Column(ForeignKey("INSCRIPTION.id"), nullable=False)
    note           = Column(Integer)