import logging
from datetime import datetime
from pathlib import Path

class AppLogger:
    """Gestionnaire de logs pour l'application"""
    
    def __init__(self, log_file: str = "file_organizer.log"):
        self.log_file = Path(log_file)
        self.setup_logger()
        
    def setup_logger(self):
        """Configure le logger"""
        self.logger = logging.getLogger('FileOrganizer')
        self.logger.setLevel(logging.INFO)
        
        # Handler pour fichier
        file_handler = logging.FileHandler(self.log_file, encoding='utf-8')
        file_handler.setLevel(logging.INFO)
        
        # Format
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        
        self.logger.addHandler(file_handler)
        
    def info(self, message: str):
        """Log info"""
        self.logger.info(message)
        
    def error(self, message: str):
        """Log error"""
        self.logger.error(message)
        
    def warning(self, message: str):
        """Log warning"""
        self.logger.warning(message)