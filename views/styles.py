import customtkinter as ctk

class AppStyles:
    """Styles et thèmes de l'application"""
    
    # Couleurs
    PRIMARY_COLOR = "#2C7DA0"
    SECONDARY_COLOR = "#61A5C2"
    SUCCESS_COLOR = "#2E8B57"
    ERROR_COLOR = "#DC143C"
    WARNING_COLOR = "#FFA500"
    
    # Thèmes
    DARK_THEME = {
        "bg": "#1a1a1a",
        "fg": "#ffffff",
        "button": "#2C7DA0",
        "entry": "#2d2d2d"
    }
    
    LIGHT_THEME = {
        "bg": "#f0f0f0",
        "fg": "#000000",
        "button": "#2C7DA0",
        "entry": "#ffffff"
    }
    
    @staticmethod
    def configure_app():
        """Configure l'application CustomTkinter"""
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")