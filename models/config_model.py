import json
from pathlib import Path
from typing import Dict, List
from copy import deepcopy

class ConfigModel:
    """Modèle pour la gestion de la configuration"""
    
    DEFAULT_CONFIG = {
        "Images": [".png", ".jpg", ".jpeg", ".ico", ".gif", ".bmp"],
        "Livres": [".pdf", ".epub", ".mobi", ".azw"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv"],
        "Docs": [".docx", ".txt", ".doc", ".xlsx", ".pptx", ".odt"],
        "Apps": [".exe", ".msi", ".app", ".deb", ".rpm"],
        "Audio": [".mp3", ".wav", ".m4a", ".flac", ".ogg"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"]
    }
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self.config = self.load_config()
        
    def load_config(self) -> Dict[str, List[str]]:
        """Charge la configuration depuis le fichier"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return deepcopy(self.DEFAULT_CONFIG)
        return deepcopy(self.DEFAULT_CONFIG)
    
    def save_config(self) -> bool:
        """Sauvegarde la configuration dans le fichier"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False
    
    def get_rules(self) -> Dict[str, List[str]]:
        """Retourne les règles actuelles"""
        return self.config
    
    def add_rule(self, folder_name: str, extensions: List[str]) -> bool:
        """Ajoute une nouvelle règle"""
        if folder_name not in self.config:
            self.config[folder_name] = extensions
            return self.save_config()
        return False
    
    def remove_rule(self, folder_name: str) -> bool:
        """Supprime une règle"""
        if folder_name in self.config:
            del self.config[folder_name]
            return self.save_config()
        return False
    
    def update_rule(self, folder_name: str, extensions: List[str]) -> bool:
        """Met à jour une règle existante"""
        if folder_name in self.config:
            self.config[folder_name] = extensions
            return self.save_config()
        return False
    
    def reset_to_default(self) -> bool:
        """Réinitialise la configuration par défaut"""
        self.config = deepcopy(self.DEFAULT_CONFIG)
        return self.save_config()