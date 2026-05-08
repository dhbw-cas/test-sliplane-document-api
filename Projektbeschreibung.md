# Beschreibung
Ziel: Ein Python-basierter Service, der auf einem SlipLane-Server als Docker-Container läuft.
Funktionalität: Der Service generiert dynamisch ein PDF-Dokument und stellt es per API-Endpunkt zum Download bereit.
Deployment: Der Code wird in einem GitHub-Repo verwaltet und gemäß der SlipLane-Doku in einem Docker-Container auf dem SlipLane-Server installiert.
Integration: In einem späteren Schritt wird ein Signavio-Skript (JavaScript) die API ansprechen, um das PDF per REST-Request abzurufen.
Nächste Schritte: Python-Code erstellen, der das PDF generiert; Docker-Container konfigurieren; auf SlipLane testen; API-Endpunkt prüfen; und schließlich den JavaScript-Abruf validieren.

# Architektur
- Python

# Repo
https://github.com/convertedfox/Test-Sliplane-Document-sending-to-signavio.git

# Dokumentation für Sliplane
https://docs.sliplane.io/services/deploying-a-service#deploy-from-github
