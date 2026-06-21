# -*- coding: utf-8 -*-

import sys
import os
from pathlib import Path

# Ajouter le chemin du projet
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

def main():
    """Point d'entrée de l'application"""
    try:
        # IMPORTANT : Importer PySide6 APRÈS avoir configuré le path
        from PySide6.QtWidgets import QApplication
        from controllers.main_controller import MainController
        
        # Créer l'application QApplication AVANT tout
        app = QApplication(sys.argv)
        
        # Créer le contrôleur en passant l'application
        controller = MainController(app)
        
        # Lancer l'application
        controller.run()
        
    except Exception as e:
        print(f"Erreur : {e}")
        import traceback
        traceback.print_exc()
        input("Appuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()