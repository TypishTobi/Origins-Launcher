# Minecraft Origins – Launcher

Der offizielle Launcher für den **Minecraft-Origins**-Server. Er installiert alles Nötige selbst – Minecraft 1.21.10,
Fabric, Java und genau die Mods, die auf dem Server erlaubt sind – und verbindet dich direkt mit dem Server.

## ⬇️ Download

**[MinecraftOrigins.exe herunterladen](https://github.com/TypishTobi/Origins-Launcher/raw/main/MinecraftOrigins.exe)**
(Windows 10/11, 64 Bit, ca. 40 MB)

Version 1.0.0 · Minecraft 1.21.10 · Fabric Loader 0.19.5 · Anticheat-Client 1.16.0

## So geht's

1. `MinecraftOrigins.exe` herunterladen und doppelklicken – keine Installation, kein Java nötig.
2. **Windows-Warnung „Der Computer wurde durch Windows geschützt“:** auf **Weitere Informationen → Trotzdem ausführen**
   klicken. Die Warnung kommt, weil der Launcher (noch) nicht digital signiert ist.
3. Beim ersten Start dein **Königreich** wählen – Ameisen, Bienen, Grashüpfer, Seelenjäger oder Spinnen. Der Launcher
   passt Farben und Logo an. Ändern geht jederzeit unter **Optionen**.
4. Unter **Konto** mit deinem **Microsoft-Konto** anmelden: Der Launcher zeigt einen Code, den du auf der
   Microsoft-Seite eingibst. Dein Passwort sieht der Launcher nie.
5. **Spielen** klicken. Beim ersten Mal werden Minecraft, Java und die Mods heruntergeladen (einige Minuten),
   danach geht es direkt auf den Server.

Optionale Mods (Sodium, Iris, Zoom …) schaltest du im Reiter **Mods** an oder aus. Eigene Mods lassen sich nicht
hinzufügen – der Server lässt nur das geprüfte Paket herein.

## Prüfsumme

Wer sichergehen will, dass die Datei unverändert ist, vergleicht den SHA-256-Wert. In PowerShell:

```
Get-FileHash .\MinecraftOrigins.exe -Algorithm SHA256
```

Version 1.0.0: `025b5412f0c3d70938d535415f5fcfd07558460c955d86607890d6522138ede3`

## Updates

- **Mod-Paket** (Mods, Neuigkeiten, Server): kommt automatisch. Der Launcher holt beim Start und alle 30 Minuten das
  signierte Paket aus [`pack/`](pack/) und nimmt es nur mit gültiger Signatur an. Neue Mods lädt er beim nächsten
  Spielen selbst herunter und prüft jede Datei per Prüfsumme.
- **Launcher selbst:** Gibt es eine neue Version, zeigt der Launcher rechts oben „Neuer Launcher verfügbar“ mit
  Download-Knopf. Neue `.exe` laden, starten, die alte löschen – Einstellungen und Konten bleiben erhalten.
  (Ab Version 1.1.0; Version 1.0.0 bitte einmal von Hand ersetzen.)

## Gut zu wissen

- **Daten:** Spiel, Mods und Einstellungen liegen in `%APPDATA%\.origins-launcher`. Anmeldedaten bleiben auf deinem
  PC (verschlüsselt).
- **Deinstallieren:** `MinecraftOrigins.exe` und den Ordner `%APPDATA%\.origins-launcher` löschen.
- **Anticheat:** Zum Paket gehört die Client-Mod des Server-Anticheats. Sie prüft beim Spielen auf dem Server u. a.
  Autoklicker, fremde Programme im Spiel und X-Ray-Ressourcenpakete. An den Server gehen nur Treffer – keine Listen
  deiner Programme oder Dateien.
- **Antivirus meldet etwas?** Manche Virenscanner sind bei neuen, unsignierten Programmen übervorsichtig. Lade den
  Launcher nur von dieser Seite und vergleiche die Prüfsumme.

## Credits

- **McOrigins** von Mave – Weitergabe im Launcher (und in `pack/mods/` für automatische Updates) mit Erlaubnis des Autors.
- Minecraft ist eine Marke von Mojang Studios / Microsoft. Dieser Launcher ist kein offizielles Produkt von Mojang
  oder Microsoft.
