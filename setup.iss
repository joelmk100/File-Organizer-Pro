; Script Inno Setup pour FileOrganizerPro
; Version corrigée - AppId automatique

[Setup]
; AppId est commenté pour éviter les erreurs d'accolades
; Inno Setup générera un ID unique automatiquement
AppName=FileOrganizerPro
AppVersion=2.0.1
AppVerName=FileOrganizerPro 2.0.1
AppPublisher=Joël Mk
AppPublisherURL=https://www.votre-site.com
AppSupportURL=https://www.votre-site.com/support
AppUpdatesURL=https://www.votre-site.com/updates
AppCopyright=Copyright © Joël Mk 2026
DefaultDirName={autopf}\Joël Mk\FileOrganizerPro
DefaultGroupName=FileOrganizerPro
AllowNoIcons=yes
LicenseFile=LICENSE.txt
InfoBeforeFile=README.txt
OutputDir=installer
OutputBaseFilename=FileOrganizerPro_Setup_2.0.1
SetupIconFile=assets\icone.ico
UninstallDisplayIcon={app}\FileOrganizerPro.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesInstallIn64BitMode=x64
ShowLanguageDialog=auto
UninstallDisplayName=FileOrganizerPro

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "french"; MessagesFile: "compiler:Languages\French.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"
Name: "quicklaunchicon"; Description: "Create a Quick Launch shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "dist\FileOrganizerPro.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "assets\icone.ico"; DestDir: "{app}\assets"; Flags: ignoreversion
Source: "LICENSE.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "config_default.json"; DestDir: "{app}"; DestName: "config.json"; Flags: onlyifdoesntexist

[Icons]
Name: "{group}\FileOrganizerPro"; Filename: "{app}\FileOrganizerPro.exe"
Name: "{group}\Uninstall FileOrganizerPro"; Filename: "{uninstallexe}"
Name: "{autodesktop}\FileOrganizerPro"; Filename: "{app}\FileOrganizerPro.exe"; Tasks: desktopicon
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\FileOrganizerPro"; Filename: "{app}\FileOrganizerPro.exe"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\FileOrganizerPro.exe"; Description: "Launch FileOrganizerPro"; Flags: postinstall nowait skipifsilent unchecked

[UninstallDelete]
Type: filesandordirs; Name: "{app}\logs"
Type: dirifempty; Name: "{app}"

[Code]
procedure InitializeWizard();
begin
  WizardForm.WelcomeLabel2.Caption := 'This wizard will install FileOrganizerPro on your computer.' + #13#10 + #13#10 +
                                       'FileOrganizerPro automatically organizes your files by type.' + #13#10 +
                                       'Version: 2.0.1' + #13#10 +
                                       'Copyright © Joël Mk 2026';
end;
