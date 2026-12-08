# Minecraft Origins – Launcher

Der offizielle Launcher für den **Minecraft-Origins**-Server. Er installiert alles Nötige selbst – Minecraft 1.21.10,
Fabric, Java und genau die Mods, die auf dem Server erlaubt sind – und verbindet dich direkt mit dem Server.

## ⬇️ Download

**[MinecraftOrigins.exe herunterladen](https://github.com/TypishTobi/Origins-Launcher/releases/latest/download/MinecraftOrigins.exe)**
(Windows 10/11, 64 Bit, ca. 40 MB)

Alle Versionen: [Releases](https://github.com/TypishTobi/Origins-Launcher/releases)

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

Wer sichergehen will, dass die Datei unverändert ist, vergleicht den SHA-256-Wert mit dem beim jeweiligen
[Release](https://github.com/TypishTobi/Origins-Launcher/releases). In PowerShell:

```
Get-FileHash .\MinecraftOrigins.exe -Algorithm SHA256
```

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

- **McOrigins** von Mave – Weitergabe im Launcher mit Erlaubnis des Autors.
- Minecraft ist eine Marke von Mojang Studios / Microsoft. Dieser Launcher ist kein offizielles Produkt von Mojang
  oder Microsoft.
