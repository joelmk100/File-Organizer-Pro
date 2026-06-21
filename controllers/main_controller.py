# -*- coding: utf-8 -*-

import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from models.file_model import FileModel
from models.config_model import ConfigModel

class MainController:
    """Contrôleur principal"""
    
    def __init__(self, app=None):
        """Initialise le contrôleur avec l'application QApplication"""
        self.app = app if app else QApplication(sys.argv)  # Si pas d'app, en créer une
        self.model = FileModel()
        self.config_model = ConfigModel()
        self.view = None
        self.config_controller = None
    
    def set_view(self, view):
        """Définit la vue"""
        self.view = view
    
    def organize_files(self, source_path):
        """Organise les fichiers - appelé depuis le thread"""
        try:
            rules = self.config_model.get_rules()
            
            # Définir la fonction de callback pour la progression
            def progress_callback(current, total, filename):
                if self.view:
                    self.view.update_progress_safe(current, total, filename)
            
            # Appeler le modèle pour organiser
            success_count, error_count = self.model.organize_files(
                source_path,
                rules,
                progress_callback
            )
            
            # Sauvegarder le log
            self.model.save_log(source_path)
            
            return success_count, error_count
        except Exception as e:
            raise e
    
    def get_rules(self):
        """Retourne les règles"""
        return self.config_model.get_rules()
    
    def add_rule(self, folder_name, extensions):
        """Ajoute une règle"""
        return self.config_model.add_rule(folder_name, extensions)
    
    def reset_rules(self):
        """Réinitialise les règles"""
        return self.config_model.reset_to_default()
    
    def open_config_window(self):
        """Ouvre la fenêtre de configuration"""
        from controllers.config_controller import ConfigController
        if not self.config_controller:
            self.config_controller = ConfigController(self.config_model, self)
        self.config_controller.show()
    
    def run(self):
        """Démarre l'application"""
        from views.main_view import MainView
        
        # Créer la vue (maintenant QApplication existe)
        self.view = MainView(self)
        self.view.show()
        
        # Démarrer la boucle d'événements
        sys.exit(self.app.exec())