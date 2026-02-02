# depense.py
import sqlite3
from datetime import datetime
import json
from Database import get_connection
class gestionDepense:
    def get_connection(self):
        return get_connection()
    #Fonction pour ajouter une depense
    def ajout_depense(self, montant, categorie, description, date=None):
        if not montant or not categorie:
            raise ValueError("Montant et catégorie sont obligatoires")
        
        try:
            montant_float = float(montant)
            if montant_float <= 0:
                raise ValueError("Le montant doit être positif")
        except ValueError:
            raise ValueError("Le montant doit être un nombre valide")
        
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO depenses (montant, categorie, description, date) VALUES (?, ?, ?, ?)",
                (montant_float, categorie, description, date)
            )
            conn.commit()
        
        return "Depense ajoutée avec succès !"
    
    def afficher_depenses(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM depenses ORDER BY date DESC")
            depenses = cursor.fetchall()
            return depenses
    
    def supprimer_depense(self, id_depense):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM depenses WHERE id = ?", (id_depense,))
            conn.commit()
        return "Dépense supprimée"
    
    def modifier_depense(self, id_depense, montant, categorie, description):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE depenses 
                   SET montant = ?, categorie = ?, description = ? 
                   WHERE id = ?""",
                (float(montant), categorie, description, id_depense)
            )
            conn.commit()
        return "Dépense modifiée"
    
    # Statistiques
    
    def calculer_total(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT SUM(montant) FROM depenses")
            total = cursor.fetchone()[0]
        return total if total else 0.0
    
    def calculer_total_par_categorie(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT categorie, SUM(montant) 
                FROM depenses 
                GROUP BY categorie 
                ORDER BY SUM(montant) DESC
            """)
            resultats = cursor.fetchall()
        return resultats
    
    def statistiques_mensuelles(self, annee, mois):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            mois_str = str(mois).zfill(2)  # Transforme 2 en "02"
            annee_str = str(annee)
            cursor.execute("""
                SELECT categorie, SUM(montant), COUNT(*) 
                FROM depenses 
                WHERE strftime('%Y', date) = ? AND strftime('%m', date) = ?
                GROUP BY categorie
            """, (annee_str, mois_str))
            resultats = cursor.fetchall()
        return resultats
    
    def statistiques_annuelles(self, annee):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT strftime('%m', date) as mois, SUM(montant) 
                FROM depenses 
                WHERE strftime('%Y', date) = ?
                GROUP BY mois
                ORDER BY mois
            """, (str(annee),))
            resultats = cursor.fetchall()
        return resultats
    
    def depenses_par_periode(self, date_debut, date_fin):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM depenses 
                WHERE date BETWEEN ? AND ?
                ORDER BY date DESC
            """, (date_debut, date_fin))
            resultats = cursor.fetchall()
        return resultats
    
    # Catégories
    
    def obtenir_categories(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT nom FROM categories ORDER BY nom")
            categories = [ligne[0] for ligne in cursor.fetchall()]
        return categories
    
    def ajouter_categorie(self, nom, couleur='#A29BFE'):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    "INSERT INTO categories (nom) VALUES (?)",
                    (nom)
                )
                conn.commit()
                return "Catégorie ajoutée"
            except sqlite3.IntegrityError:
                return "Cette catégorie existe déjà"
    
    def supprimer_categorie(self, nom):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM categories WHERE nom = ?", (nom,))
            conn.commit()
        return " Catégorie supprimée"
    
   