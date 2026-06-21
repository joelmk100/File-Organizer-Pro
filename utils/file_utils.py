import os
import shutil
from pathlib import Path
from typing import List, Dict

class FileUtils:
    """Utilitaires pour la gestion des fichiers"""
    
    @staticmethod
    def get_file_size(file_path: str) -> int:
        """Retourne la taille du fichier en bytes"""
        return os.path.getsize(file_path)
    
    @staticmethod
    def format_size(size_bytes: int) -> str:
        """Formate la taille en bytes en une chaîne lisible"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"
    
    @staticmethod
    def get_file_count(directory: str) -> int:
        """Compte le nombre de fichiers dans un dossier"""
        path = Path(directory)
        return len([f for f in path.iterdir() if f.is_file()])
    
    @staticmethod
    def get_folder_structure(directory: str, depth: int = 0) -> Dict:
        """Retourne la structure d'un dossier"""
        path = Path(directory)
        structure = {}
        
        for item in path.iterdir():
            if item.is_file():
                structure[item.name] = {
                    'type': 'file',
                    'size': FileUtils.get_file_size(str(item)),
                    'extension': item.suffix
                }
            elif item.is_dir() and depth < 3:
                structure[item.name] = {
                    'type': 'directory',
                    'content': FileUtils.get_folder_structure(str(item), depth + 1)
                }
                
        return structure