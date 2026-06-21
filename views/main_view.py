# -*- coding: utf-8 -*-

from pathlib import Path
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QLabel, QLineEdit, QTextEdit, 
    QProgressBar, QFrame, QFileDialog, QMessageBox,
    QGroupBox, QApplication
)
from PySide6.QtCore import Qt, QThread, Signal, QMetaObject, Q_ARG, Slot
from PySide6.QtGui import QTextCursor, QIcon  # ← AJOUTER QIcon

# Palette de couleurs
COLORS = {
    "dark": "#22223b",
    "medium": "#4a4e69",
    "gray": "#9a8c98",
    "light": "#c9ada7",
    "white": "#f2e9e4"
}

class WorkerThread(QThread):
    """Thread pour l'organisation des fichiers"""
    progress = Signal(int, int, str)
    finished = Signal(int, int)
    error = Signal(str)
    
    def __init__(self, controller, source_path):
        super().__init__()
        self.controller = controller
        self.source_path = source_path
    
    def run(self):
        try:
            success, errors = self.controller.organize_files(self.source_path)
            self.finished.emit(success, errors)
        except Exception as e:
            self.error.emit(str(e))

class MainView(QMainWindow):
    """Vue principale avec icône"""
    
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.controller.set_view(self)
        self.worker = None
        self.is_organizing = False
        
        self.setWindowTitle("File Organizer Pro")
        self.setMinimumSize(900, 600)
        
        # ========== AJOUTER L'ICÔNE ==========
        self.set_app_icon()
        
        # Style minimal
        self.setup_style()
        self.setup_ui()
        self.center_window()
    
    def set_app_icon(self):
        """Définit l'icône de l'application"""
        # Chercher l'icône dans différents emplacements
        icon_paths = [
            Path(__file__).parent.parent / "assets" / "icone.ico",  # Dossier assets
            Path(__file__).parent.parent / "assets" / "icon.ico",
            Path(__file__).parent.parent / "icone.ico",
            Path(__file__).parent.parent / "icon.ico",
            Path(__file__).parent / "assets" / "icone.ico",
            Path(__file__).parent / "icone.ico",
        ]
        
        for icon_path in icon_paths:
            if icon_path.exists():
                try:
                    # Charger l'icône
                    icon = QIcon(str(icon_path))
                    self.setWindowIcon(icon)
                    print(f"✅ Icône chargée : {icon_path}")
                    return
                except Exception as e:
                    print(f"⚠️ Erreur chargement icône {icon_path}: {e}")
        
        print("⚠️ Aucune icône trouvée")
    
    def setup_style(self):
        """Style minimal"""
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {COLORS["dark"]};
            }}
            QLabel {{
                color: {COLORS["white"]};
                font-size: 13px;
            }}
            QLabel#title {{
                font-size: 28px;
                font-weight: bold;
                color: {COLORS["white"]};
                padding: 10px;
            }}
            QLineEdit {{
                background-color: {COLORS["medium"]};
                color: {COLORS["white"]};
                border: 1px solid {COLORS["gray"]};
                border-radius: 5px;
                padding: 8px;
                font-size: 13px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS["light"]};
            }}
            QPushButton {{
                background-color: {COLORS["medium"]};
                color: {COLORS["white"]};
                border: none;
                border-radius: 5px;
                padding: 10px 15px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {COLORS["gray"]};
            }}
            QPushButton#primary {{
                background-color: {COLORS["light"]};
                color: {COLORS["dark"]};
            }}
            QPushButton#primary:hover {{
                background-color: {COLORS["white"]};
            }}
            QPushButton#danger {{
                background-color: #c0392b;
                color: {COLORS["white"]};
            }}
            QPushButton#danger:hover {{
                background-color: #e74c3c;
            }}
            QPushButton:disabled {{
                background-color: {COLORS["gray"]};
                color: {COLORS["dark"]};
            }}
            QTextEdit {{
                background-color: {COLORS["medium"]};
                color: {COLORS["white"]};
                border: 1px solid {COLORS["gray"]};
                border-radius: 5px;
                font-family: monospace;
                font-size: 12px;
                padding: 5px;
            }}
            QProgressBar {{
                background-color: {COLORS["medium"]};
                border: 1px solid {COLORS["gray"]};
                border-radius: 5px;
                text-align: center;
                color: {COLORS["white"]};
                font-weight: bold;
                height: 20px;
            }}
            QProgressBar::chunk {{
                background-color: {COLORS["light"]};
                border-radius: 5px;
            }}
            QFrame#card {{
                background-color: {COLORS["medium"]};
                border-radius: 8px;
                padding: 10px;
            }}
            QGroupBox {{
                color: {COLORS["white"]};
                border: 1px solid {COLORS["gray"]};
                border-radius: 5px;
                margin-top: 10px;
                font-weight: bold;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }}
        """)
    
    # ... (reste du code identique)
    
    def center_window(self):
        """Centre la fenêtre"""
        screen = self.screen().availableGeometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
    
    def setup_ui(self):
        """Crée l'interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # ========== HEADER ==========
        header = QFrame()
        header.setObjectName("header")
        header.setStyleSheet(f"background-color: {COLORS['dark']}; min-height: 80px;")
        
        header_layout = QHBoxLayout(header)
        header_layout.setAlignment(Qt.AlignCenter)
        
        logo_label = QLabel("📁")
        logo_label.setStyleSheet("font-size: 48px; background: none;")
        
        title_label = QLabel("File Organizer Pro")
        title_label.setObjectName("title")
        
        header_layout.addWidget(logo_label)
        header_layout.addWidget(title_label)
        
        main_layout.addWidget(header)
        
        # ========== DOSSIER ==========
        group_folder = QGroupBox("Dossier source")
        folder_layout = QHBoxLayout(group_folder)
        folder_layout.setSpacing(10)
        
        self.folder_entry = QLineEdit()
        self.folder_entry.setPlaceholderText("Chemin du dossier à organiser")
        self.folder_entry.setText(str(Path.home() / "Downloads"))
        
        self.browse_btn = QPushButton("📂 Parcourir")
        self.browse_btn.clicked.connect(self.browse_folder)
        
        folder_layout.addWidget(self.folder_entry)
        folder_layout.addWidget(self.browse_btn)
        
        main_layout.addWidget(group_folder)
        
        # ========== PROGRESSION ==========
        group_progress = QGroupBox("Progression")
        progress_layout = QVBoxLayout(group_progress)
        progress_layout.setSpacing(10)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setFormat("%p%")
        progress_layout.addWidget(self.progress_bar)
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setMinimumHeight(300)
        progress_layout.addWidget(self.log_text)
        
        main_layout.addWidget(group_progress)
        
        # ========== BOUTONS ==========
        group_buttons = QGroupBox("Actions")
        buttons_layout = QHBoxLayout(group_buttons)
        buttons_layout.setSpacing(10)
        
        self.organize_btn = QPushButton("🚀 Organiser")
        self.organize_btn.setObjectName("primary")
        self.organize_btn.clicked.connect(self.start_organization)
        
        self.config_btn = QPushButton("⚙️ Configuration")
        self.config_btn.clicked.connect(self.open_config)
        
        self.clear_btn = QPushButton("🗑️ Effacer")
        self.clear_btn.clicked.connect(self.clear_log)
        
        self.quit_btn = QPushButton("❌ Quitter")
        self.quit_btn.setObjectName("danger")
        self.quit_btn.clicked.connect(self.close)
        
        buttons_layout.addWidget(self.organize_btn)
        buttons_layout.addWidget(self.config_btn)
        buttons_layout.addWidget(self.clear_btn)
        buttons_layout.addWidget(self.quit_btn)
        
        main_layout.addWidget(group_buttons)
        
        # Message de bienvenue
        self.add_log("=" * 60)
        self.add_log("🏁 Bienvenue dans File Organizer Pro !")
        self.add_log(f"📁 Dossier par défaut : {Path.home() / 'Downloads'}")
        self.add_log("=" * 60)
    
    def browse_folder(self):
        """Ouvre un dialogue pour sélectionner un dossier"""
        folder = QFileDialog.getExistingDirectory(
            self, 
            "Sélectionner le dossier à organiser",
            self.folder_entry.text()
        )
        if folder:
            self.folder_entry.setText(folder)
    
    # ========== SLOTS ==========
    # IMPORTANT: Utiliser @Slot pour que invokeMethod puisse les trouver
    
    @Slot(str)
    def add_log(self, message):
        """Ajoute un message dans le log (appelé depuis le thread principal)"""
        self.log_text.append(message)
        cursor = self.log_text.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.log_text.setTextCursor(cursor)
        QApplication.processEvents()
    
    @Slot(int, int, str)
    def update_progress(self, current, total, filename):
        """Met à jour la barre de progression (appelé depuis le thread principal)"""
        if total > 0:
            progress = int((current / total) * 100)
            self.progress_bar.setValue(progress)
            self.add_log(f"📄 {filename} ({current}/{total})")
            QApplication.processEvents()
    
    @Slot(int, int)
    def on_organization_complete(self, success, errors):
        """Callback quand l'organisation est terminée (appelé depuis le thread principal)"""
        self.is_organizing = False
        self.organize_btn.setEnabled(True)
        self.organize_btn.setText("🚀 Organiser")
        self.config_btn.setEnabled(True)
        
        if errors > 0:
            self.add_log(f"\n⚠️ {success} organisés, {errors} erreurs")
            QMessageBox.warning(
                self, 
                "Terminé avec erreurs",
                f"✅ {success} fichiers organisés\n❌ {errors} erreurs"
            )
        else:
            self.add_log(f"\n✅ {success} fichiers organisés avec succès !")
            QMessageBox.information(
                self,
                "Succès",
                f"✅ {success} fichiers ont été organisés."
            )
        
        self.progress_bar.setValue(0)
        QApplication.processEvents()
    
    @Slot(str)
    def on_error(self, error_message):
        """Gère les erreurs du thread"""
        self.is_organizing = False
        self.organize_btn.setEnabled(True)
        self.organize_btn.setText("🚀 Organiser")
        self.config_btn.setEnabled(True)
        self.add_log(f"\n❌ Erreur : {error_message}")
        QMessageBox.critical(self, "Erreur", f"Une erreur est survenue :\n{error_message}")
        self.progress_bar.setValue(0)
    
    # ========== MÉTHODES DE SÉCURISATION POUR LES THREADS ==========
    
    def add_log_safe(self, message):
        """Ajoute un message dans le log - Version sécurisée pour les threads"""
        QMetaObject.invokeMethod(self, "add_log", Qt.QueuedConnection, Q_ARG(str, message))
    
    def update_progress_safe(self, current, total, filename):
        """Met à jour la progression - Version sécurisée pour les threads"""
        QMetaObject.invokeMethod(self, "update_progress", Qt.QueuedConnection, 
                                 Q_ARG(int, current), Q_ARG(int, total), Q_ARG(str, filename))
    
    def on_organization_complete_safe(self, success, errors):
        """Callback quand l'organisation est terminée - Version sécurisée"""
        QMetaObject.invokeMethod(self, "on_organization_complete", Qt.QueuedConnection,
                                 Q_ARG(int, success), Q_ARG(int, errors))
    
    # ========== MÉTHODES DE L'INTERFACE ==========
    
    def start_organization(self):
        """Démarre l'organisation des fichiers"""
        if self.is_organizing:
            return
            
        source_path = self.folder_entry.text().strip()
        
        if not source_path:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un dossier")
            return
        
        source = Path(source_path)
        if not source.exists():
            QMessageBox.warning(self, "Erreur", "Le dossier n'existe pas")
            return
        
        files = [f for f in source.iterdir() if f.is_file()]
        if not files:
            QMessageBox.information(self, "Attention", "Aucun fichier à organiser")
            return
        
        self.is_organizing = True
        self.organize_btn.setEnabled(False)
        self.organize_btn.setText("⏳ En cours...")
        self.config_btn.setEnabled(False)
        
        self.add_log(f"\n🚀 Organisation : {source_path}")
        self.add_log(f"📊 {len(files)} fichiers")
        self.progress_bar.setValue(0)
        
        # Créer et démarrer le thread
        self.worker = WorkerThread(self.controller, source_path)
        self.worker.progress.connect(self.update_progress_safe)
        self.worker.finished.connect(self.on_organization_complete_safe)
        self.worker.error.connect(self.on_error)
        self.worker.start()
    
    def open_config(self):
        """Ouvre la fenêtre de configuration"""
        if not self.is_organizing:
            self.controller.open_config_window()
    
    def clear_log(self):
        """Efface le log"""
        self.log_text.clear()
        self.progress_bar.setValue(0)
        self.add_log("🗑️ Log effacé")
    
    def closeEvent(self, event):
        """Gère la fermeture"""
        if self.is_organizing:
            reply = QMessageBox.question(
                self,
                "Confirmation",
                "Une organisation est en cours. Quitter ?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply == QMessageBox.No:
                event.ignore()
                return
            
            # Arrêter le thread si possible
            if self.worker and self.worker.isRunning():
                self.worker.terminate()
                self.worker.wait()
        
        event.accept()