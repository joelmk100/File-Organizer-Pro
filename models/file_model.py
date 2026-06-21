# -*- coding: utf-8 -*-

import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import json
import os

class FileModel:
    """Modèle pour la gestion des fichiers"""
    
    def __init__(self):
        self.organized_files = []
        self.errors = []
        self.app_dir = Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        self.logs_dir = self.app_dir / "logs"
        self.logs_dir.mkdir(exist_ok=True)
        
    def organize_files(self, source_path: str, rules: Dict[str, List[str]], 
                      callback: Optional[callable] = None) -> Tuple[int, int]:
        """
        Organise les fichiers selon les règles définies
        """
        source = Path(source_path)
        self.organized_files = []
        self.errors = []
        
        if not source.exists():
            self.errors.append(f"Le dossier {source_path} n'existe pas")
            return 0, 1
            
        files = [f for f in source.iterdir() if f.is_file()]
        total_files = len(files)
        
        if total_files == 0:
            return 0, 0
        
        for i, file in enumerate(files):
            try:
                # Mettre à jour la progression
                if callback:
                    callback(i + 1, total_files, file.name)
                
                # Classer le fichier
                organized = False
                for folder, extensions in rules.items():
                    if file.suffix.lower() in extensions:
                        destination = source / folder
                        destination.mkdir(exist_ok=True)
                        
                        # Éviter les conflits de noms
                        dest_path = destination / file.name
                        if dest_path.exists():
                            base_name = file.stem
                            extension = file.suffix
                            counter = 1
                            while dest_path.exists():
                                new_name = f"{base_name}_{counter}{extension}"
                                dest_path = destination / new_name
                                counter += 1
                        
                        shutil.move(str(file), str(dest_path))
                        self.organized_files.append({
                            'name': file.name,
                            'from': str(file),
                            'to': str(dest_path),
                            'folder': folder
                        })
                        organized = True
                        break
                        
            except Exception as e:
                self.errors.append(f"Erreur avec {file.name}: {str(e)}")
                
        return len(self.organized_files), len(self.errors)
    
    def save_log(self, source_path: str = None) -> str:
        """Sauvegarde le log"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            source_name = Path(source_path).name if source_path else "unknown"
            log_filename = f"organize_{source_name}_{timestamp}.json"
            log_path = self.logs_dir / log_filename
            
            log_data = {
                'timestamp': datetime.now().isoformat(),
                'organized_files': self.organized_files,
                'errors': self.errors
            }
            
            with open(log_path, 'w', encoding='utf-8') as f:
                json.dump(log_data, f, indent=2, ensure_ascii=False)
            
            return str(log_path)
        except Exception as e:
            self.errors.append(f"Erreur lors de la sauvegarde du log: {str(e)}")
            return ""