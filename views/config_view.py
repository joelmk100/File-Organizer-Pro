# -*- coding: utf-8 -*-

from pathlib import Path
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QPushButton, 
    QLabel, QLineEdit, QTextEdit, QMessageBox,
    QScrollArea, QWidget, QGroupBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon

# Palette de couleurs
COLORS = {
    "dark": "#22223b",
    "medium": "#4a4e69",
    "gray": "#9a8c98",
    "light": "#c9ada7",
    "white": "#f2e9e4"
}

class ConfigView(QDialog):
    """Fenêtre de configuration avec icône"""
    
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        
        self.setWindowTitle("Configuration - File Organizer Pro")
        self.setMinimumSize(700, 600)
        self.setModal(True)
        
        # ========== AJOUTER L'ICÔNE ==========
        self.set_app_icon()
        
        # Appliquer le style
        self.setup_style()
        
        # Créer l'interface
        self.setup_ui()
        
        # Charger les règles
        self.load_rules()
    
    def set_app_icon(self):
        """Définit l'icône de la fenêtre"""
        # Chercher l'icône dans différents emplacements
        icon_paths = [
            Path(__file__).parent.parent / "assets" / "icone.ico",
            Path(__file__).parent.parent / "assets" / "icon.ico",
            Path(__file__).parent.parent / "icone.ico",
            Path(__file__).parent / "assets" / "icone.ico",
            Path(__file__).parent / "icone.ico",
        ]
        
        for icon_path in icon_paths:
            if icon_path.exists():
                try:
                    icon = QIcon(str(icon_path))
                    self.setWindowIcon(icon)
                    return
                except:
                    pass
    
    def setup_style(self):
        """Applique le style"""
        self.setStyleSheet("""
            QDialog {
                background-color: #22223b;
            }
            QLabel {
                color: #f2e9e4;
                font-size: 13px;
            }
            QLabel#title {
                font-size: 20px;
                font-weight: bold;
                color: #f2e9e4;
            }
            QLineEdit {
                background-color: #4a4e69;
                color: #f2e9e4;
                border: 1px solid #9a8c98;
                border-radius: 5px;
                padding: 8px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 2px solid #c9ada7;
            }
            QTextEdit {
                background-color: #4a4e69;
                color: #f2e9e4;
                border: 1px solid #9a8c98;
                border-radius: 5px;
                font-family: monospace;
                font-size: 12px;
                padding: 5px;
            }
            QPushButton {
                background-color: #4a4e69;
                color: #f2e9e4;
                border: none;
                border-radius: 5px;
                padding: 8px 15px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #9a8c98;
            }
            QPushButton#primary {
                background-color: #c9ada7;
                color: #22223b;
            }
            QPushButton#primary:hover {
                background-color: #f2e9e4;
            }
            QPushButton#danger {
                background-color: #c0392b;
                color: #f2e9e4;
            }
            QPushButton#danger:hover {
                background-color: #e74c3c;
            }
            QGroupBox {
                color: #f2e9e4;
                border: 1px solid #9a8c98;
                border-radius: 5px;
                margin-top: 10px;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)
    
    def setup_ui(self):
        """Crée l'interface"""
        # Layout principal
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Titre
        title = QLabel("⚙️ Configuration des règles")
        title.setObjectName("title")
        layout.addWidget(title)
        
        # Zone de texte pour les règles avec scroll
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("QScrollArea { background-color: #4a4e69; border-radius: 5px; border: none; }")
        
        # Widget conteneur pour le texte
        text_widget = QWidget()
        text_layout = QVBoxLayout(text_widget)
        text_layout.setContentsMargins(10, 10, 10, 10)
        
        self.rules_text = QTextEdit()
        self.rules_text.setReadOnly(True)
        self.rules_text.setMinimumHeight(300)
        text_layout.addWidget(self.rules_text)
        
        scroll_area.setWidget(text_widget)
        layout.addWidget(scroll_area)
        
        # Zone d'ajout
        group_add = QGroupBox("Ajouter une règle")
        add_layout = QHBoxLayout(group_add)
        add_layout.setSpacing(10)
        
        self.folder_entry = QLineEdit()
        self.folder_entry.setPlaceholderText("Nom du dossier")
        self.folder_entry.setMinimumWidth(150)
        
        self.ext_entry = QLineEdit()
        self.ext_entry.setPlaceholderText(".txt, .pdf, .jpg...")
        self.ext_entry.setMinimumWidth(200)
        
        add_btn = QPushButton("➕ Ajouter")
        add_btn.setObjectName("primary")
        add_btn.clicked.connect(self.add_rule)
        
        add_layout.addWidget(QLabel("📁"))
        add_layout.addWidget(self.folder_entry)
        add_layout.addWidget(QLabel("📄"))
        add_layout.addWidget(self.ext_entry)
        add_layout.addWidget(add_btn)
        
        layout.addWidget(group_add)
        
        # Boutons d'action
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        
        save_btn = QPushButton("💾 Sauvegarder")
        save_btn.setObjectName("primary")
        save_btn.clicked.connect(self.save_rules)
        
        reset_btn = QPushButton("🔄 Réinitialiser")
        reset_btn.clicked.connect(self.reset_rules)
        
        close_btn = QPushButton("❌ Fermer")
        close_btn.setObjectName("danger")
        close_btn.clicked.connect(self.close)
        
        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(reset_btn)
        btn_layout.addStretch()
        btn_layout.addWidget(close_btn)
        
        layout.addLayout(btn_layout)
    
    def load_rules(self):
        """Charge et affiche les règles"""
        self.rules_text.clear()
        rules = self.controller.get_rules()
        
        if not rules:
            self.rules_text.append("Aucune règle définie.")
            return
        
        for folder, extensions in rules.items():
            self.rules_text.append(f"📁 {folder}:")
            self.rules_text.append(f"   {', '.join(extensions)}\n")
    
    def add_rule(self):
        """Ajoute une règle"""
        folder = self.folder_entry.text().strip()
        extensions_text = self.ext_entry.text().strip()
        
        if not folder or not extensions_text:
            QMessageBox.warning(self, "Erreur", "Veuillez remplir tous les champs")
            return
        
        extensions = [ext.strip() for ext in extensions_text.split(",")]
        extensions = [ext if ext.startswith('.') else f'.{ext}' for ext in extensions]
        
        if self.controller.add_rule(folder, extensions):
            QMessageBox.information(self, "Succès", "Règle ajoutée avec succès !")
            self.load_rules()
            self.folder_entry.clear()
            self.ext_entry.clear()
        else:
            QMessageBox.warning(self, "Erreur", "Impossible d'ajouter la règle (peut-être déjà existante)")
    
    def save_rules(self):
        """Sauvegarde les règles"""
        QMessageBox.information(self, "Info", "Les règles sont sauvegardées automatiquement")
    
    def reset_rules(self):
        """Réinitialise les règles"""
        reply = QMessageBox.question(
            self,
            "Confirmation",
            "Voulez-vous réinitialiser toutes les règles ?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            if self.controller.reset_rules():
                QMessageBox.information(self, "Succès", "Règles réinitialisées !")
                self.load_rules()