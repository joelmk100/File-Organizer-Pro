# -*- coding: utf-8 -*-

"""
Build script professionnel pour File Organizer Pro - Version Windows
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

class ProfessionalBuilder:
    def __init__(self):
        self.app_name = "FileOrganizerPro"
        self.app_version = "2.0.1"
        self.company_name = "Joël Mk"
        self.copyright = f"Copyright © {self.company_name} 2026"
        self.project_root = Path(__file__).parent
        
    def clean_build(self):
        """Nettoie les anciens builds"""
        print("🧹 Nettoyage des anciens builds...")
        dirs_to_clean = ['build', 'dist', '__pycache__', 'installer']
        for dir_name in dirs_to_clean:
            path = self.project_root / dir_name
            if path.exists():
                shutil.rmtree(path)
                print(f"  ✓ Supprimé: {dir_name}")
        
        for spec in self.project_root.glob('*.spec'):
            spec.unlink()
            print(f"  ✓ Supprimé: {spec.name}")
    
    def install_dependencies(self):
        """Installe les dépendances nécessaires"""
        print("\n📦 Installation des dépendances...")
        deps = ['pyinstaller', 'PySide6', 'pillow']
        
        for dep in deps:
            print(f"  Installation de {dep}...")
            subprocess.run([sys.executable, '-m', 'pip', 'install', '--upgrade', dep], 
                         capture_output=True)
        print("  ✅ Dépendances installées")
    
    def create_license_file(self):
        """Crée le fichier LICENSE.txt"""
        print("\n📜 Création de LICENSE.txt...")
        
        license_content = f"""LICENCE LOGICIEL {self.app_name.upper()}

{self.copyright}

1. DROITS D'UTILISATION
Vous avez le droit d'utiliser ce logiciel sur votre ordinateur personnel ou professionnel.

2. DISTRIBUTION
Vous pouvez distribuer ce logiciel gratuitement, à condition de ne pas le modifier.

3. RESPONSABILITÉ
L'auteur ne peut être tenu responsable des dommages causés par l'utilisation de ce logiciel.

4. MODIFICATIONS
Toute modification du logiciel est interdite sans autorisation.

5. COPYRIGHT
Ce logiciel est protégé par les lois sur le droit d'auteur.
"""
        
        license_path = self.project_root / "LICENSE.txt"
        with open(license_path, 'w', encoding='utf-8') as f:
            f.write(license_content)
        print(f"  ✅ LICENSE.txt créé")
    
    def create_readme_file(self):
        """Crée le fichier README.txt"""
        print("\n📖 Création de README.txt...")
        
        readme_content = f"""FILE ORGANIZER PRO - Version {self.app_version}
{self.copyright}

PRÉSENTATION
=============
File Organizer Pro organise automatiquement vos fichiers par type.

FONCTIONNALITÉS
===============
- Organisation automatique des fichiers
- Interface moderne et intuitive
- Configuration personnalisable
- Logs détaillés

UTILISATION
===========
1. Lancez File Organizer Pro
2. Sélectionnez le dossier à organiser
3. Cliquez sur "Organiser"

SYSTÈME REQUIS
==============
Windows 7, 8, 10, 11
"""
        
        readme_path = self.project_root / "README.txt"
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        print(f"  ✅ README.txt créé")
    
    def create_config_default(self):
        """Crée le fichier de configuration par défaut"""
        print("\n⚙️ Création de config_default.json...")
        
        config_content = {
            "Images": [".png", ".jpg", ".jpeg", ".ico", ".gif", ".bmp"],
            "Livres": [".pdf", ".epub", ".mobi"],
            "Videos": [".mp4", ".mkv", ".avi", ".mov"],
            "Docs": [".docx", ".txt", ".doc", ".xlsx", ".pptx"],
            "Apps": [".exe", ".msi"],
            "Audio": [".mp3", ".wav", ".m4a", ".flac"],
            "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"]
        }
        
        import json
        config_path = self.project_root / "config_default.json"
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config_content, f, indent=2, ensure_ascii=False)
        print(f"  ✅ config_default.json créé")
    
    def create_icon(self):
        """Crée une icône par défaut si elle n'existe pas"""
        icon_path = self.project_root / "assets" / "icone.ico"
        if not icon_path.exists():
            print("\n🎨 Création de l'icône par défaut...")
            try:
                from PIL import Image, ImageDraw
                
                icon_path.parent.mkdir(exist_ok=True)
                
                img = Image.new('RGB', (256, 256), color='#2C7DA0')
                draw = ImageDraw.Draw(img)
                draw.rectangle([50, 80, 206, 206], fill='#61A5C2', outline='#1F5068', width=3)
                draw.rectangle([50, 80, 128, 120], fill='#89C2D9', outline='#1F5068', width=3)
                draw.text((100, 130), "FO", fill='white')
                img.save(icon_path, format='ICO')
                print(f"  ✅ Icône créée: {icon_path}")
            except Exception as e:
                print(f"  ⚠️ Impossible de créer l'icône: {e}")
        else:
            print(f"  ✅ Icône existante trouvée: {icon_path}")
    
    def build_exe(self):
        """Compile avec PyInstaller"""
        print("\n🔨 Compilation de l'exécutable...")
        
        os.chdir(self.project_root)
        
        icon_path = self.project_root / "assets" / "icone.ico"
        icon_arg = f'--icon={icon_path}' if icon_path.exists() else ''
        
        cmd = [
            'pyinstaller',
            '--onefile',
            '--windowed',
            f'--name={self.app_name}',
            '--clean',
            '--noconfirm',
            '--hidden-import=PySide6',
            '--hidden-import=PySide6.QtCore',
            '--hidden-import=PySide6.QtGui',
            '--hidden-import=PySide6.QtWidgets',
            '--hidden-import=shiboken6',
            '--add-data=assets/icone.ico;assets' if icon_path.exists() else '',
            'main.py'
        ]
        
        if icon_path.exists():
            cmd.insert(5, icon_arg)
            print(f"  ✓ Icône incluse: {icon_path}")
        
        cmd = [arg for arg in cmd if arg]
        
        try:
            subprocess.run(cmd, check=True)
            print("  ✅ Compilation réussie")
            return True
        except subprocess.CalledProcessError as e:
            print(f"  ❌ Erreur: {e}")
            return False
    
    def create_inno_script(self):
        """Crée le script Inno Setup - CORRIGÉ"""
        print("\n📝 Création du script Inno Setup...")
        
        # GUID sans accolades pour éviter les problèmes
        # Inno Setup utilisera un ID automatique
        inno_script = f'''; Script Inno Setup pour {self.app_name}
; Version corrigée - AppId automatique

[Setup]
; AppId est commenté pour éviter les erreurs d'accolades
; Inno Setup générera un ID unique automatiquement
AppName={self.app_name}
AppVersion={self.app_version}
AppVerName={self.app_name} {self.app_version}
AppPublisher={self.company_name}
AppPublisherURL=https://www.votre-site.com
AppSupportURL=https://www.votre-site.com/support
AppUpdatesURL=https://www.votre-site.com/updates
AppCopyright={self.copyright}
DefaultDirName={{autopf}}\\{self.company_name}\\{self.app_name}
DefaultGroupName={self.app_name}
AllowNoIcons=yes
LicenseFile=LICENSE.txt
InfoBeforeFile=README.txt
OutputDir=installer
OutputBaseFilename={self.app_name}_Setup_{self.app_version}
SetupIconFile=assets\\icone.ico
UninstallDisplayIcon={{app}}\\{self.app_name}.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesInstallIn64BitMode=x64
ShowLanguageDialog=auto
UninstallDisplayName={self.app_name}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "french"; MessagesFile: "compiler:Languages\\French.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"
Name: "quicklaunchicon"; Description: "Create a Quick Launch shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "dist\\{self.app_name}.exe"; DestDir: "{{app}}"; Flags: ignoreversion
Source: "assets\\icone.ico"; DestDir: "{{app}}\\assets"; Flags: ignoreversion
Source: "LICENSE.txt"; DestDir: "{{app}}"; Flags: ignoreversion
Source: "README.txt"; DestDir: "{{app}}"; Flags: ignoreversion
Source: "config_default.json"; DestDir: "{{app}}"; DestName: "config.json"; Flags: onlyifdoesntexist

[Icons]
Name: "{{group}}\\{self.app_name}"; Filename: "{{app}}\\{self.app_name}.exe"
Name: "{{group}}\\Uninstall {self.app_name}"; Filename: "{{uninstallexe}}"
Name: "{{autodesktop}}\\{self.app_name}"; Filename: "{{app}}\\{self.app_name}.exe"; Tasks: desktopicon
Name: "{{userappdata}}\\Microsoft\\Internet Explorer\\Quick Launch\\{self.app_name}"; Filename: "{{app}}\\{self.app_name}.exe"; Tasks: quicklaunchicon

[Run]
Filename: "{{app}}\\{self.app_name}.exe"; Description: "Launch {self.app_name}"; Flags: postinstall nowait skipifsilent unchecked

[UninstallDelete]
Type: filesandordirs; Name: "{{app}}\\logs"
Type: dirifempty; Name: "{{app}}"

[Code]
procedure InitializeWizard();
begin
  WizardForm.WelcomeLabel2.Caption := 'This wizard will install {self.app_name} on your computer.' + #13#10 + #13#10 +
                                       '{self.app_name} automatically organizes your files by type.' + #13#10 +
                                       'Version: {self.app_version}' + #13#10 +
                                       '{self.copyright}';
end;
'''
        
        iss_path = self.project_root / 'setup.iss'
        with open(iss_path, 'w', encoding='utf-8') as f:
            f.write(inno_script)
        
        print(f"  ✅ Script Inno Setup créé: {iss_path}")
        return True
    
    def build_installer(self):
        """Compile l'installateur avec Inno Setup"""
        print("\n📦 Création de l'installateur...")
        
        iscc_paths = [
            r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
            r"C:\Program Files\Inno Setup 6\ISCC.exe",
            r"C:\Program Files (x86)\Inno Setup 5\ISCC.exe",
        ]
        
        iscc_path = None
        for path in iscc_paths:
            if Path(path).exists():
                iscc_path = path
                break
        
        if not iscc_path:
            print("  ❌ Inno Setup n'est pas installé")
            print("  Téléchargez-le depuis: https://jrsoftware.org/isdl.php")
            return False
        
        iss_path = self.project_root / 'setup.iss'
        if not iss_path.exists():
            print("  ❌ Script setup.iss non trouvé")
            return False
        
        try:
            result = subprocess.run([iscc_path, str(iss_path)], 
                                  capture_output=True, 
                                  text=True,
                                  cwd=str(self.project_root))
            
            if result.returncode == 0:
                print("  ✅ Installateur créé avec succès")
                return True
            else:
                print(f"  ❌ Erreur Inno Setup:")
                for line in result.stderr.split('\n'):
                    if line.strip():
                        print(f"     {line}")
                return False
        except Exception as e:
            print(f"  ❌ Erreur: {e}")
            return False
    
    def build_all(self):
        """Build complet"""
        print("=" * 60)
        print(f"  {self.app_name} - Build Professionnel")
        print(f"  Version {self.app_version}")
        print("=" * 60)
        
        self.clean_build()
        self.install_dependencies()
        self.create_license_file()
        self.create_readme_file()
        self.create_config_default()
        self.create_icon()
        
        if self.build_exe():
            self.create_inno_script()
            
            print("\n" + "=" * 60)
            print("  Installation Inno Setup")
            print("=" * 60)
            
            response = input("\nVoulez-vous créer l'installateur Inno Setup ? (o/n): ")
            if response.lower() == 'o':
                if self.build_installer():
                    print("\n" + "=" * 60)
                    print("🎉 BUILD COMPLET RÉUSSI !")
                    print("=" * 60)
                    print(f"\n📁 Exécutable: dist/{self.app_name}.exe")
                    print(f"📦 Installateur: installer/{self.app_name}_Setup_{self.app_version}.exe")
                    print(f"🖼️  Icône incluse: assets/icone.ico")
                else:
                    print("\n⚠️ L'installateur n'a pas été créé")
                    print("   Mais l'exécutable est disponible dans dist/")
            else:
                print("\n✅ Build terminé (sans installateur)")
                print(f"📁 Exécutable: dist/{self.app_name}.exe")
        else:
            print("\n❌ Build échoué")

if __name__ == "__main__":
    builder = ProfessionalBuilder()
    builder.build_all()