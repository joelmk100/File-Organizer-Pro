# -*- coding: utf-8 -*-

from views.config_view import ConfigView

class ConfigController:
    """Contrôleur pour la configuration"""
    
    def __init__(self, config_model, main_controller):
        self.config_model = config_model
        self.main_controller = main_controller
        self.view = None
    
    def show(self):
        """Affiche la fenêtre de configuration"""
        if self.view is None or not self.view.isVisible():
            self.view = ConfigView(self)
            self.view.show()
        else:
            self.view.raise_()
            self.view.activateWindow()
    
    def get_rules(self):
        """Retourne les règles"""
        return self.config_model.get_rules()
    
    def add_rule(self, folder_name, extensions):
        """Ajoute une règle"""
        return self.config_model.add_rule(folder_name, extensions)
    
    def reset_rules(self):
        """Réinitialise les règles"""
        return self.config_model.reset_to_default()
    
    def save_rules(self):
        """Sauvegarde les règles"""
        return self.config_model.save_config()