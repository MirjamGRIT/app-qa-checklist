# B2B-App prüfen

Prüfe eine unabhängige Kopie mit Testdaten. Notiere den Versionsstand und die freigegebenen Funktionen. Ohne getrennte Datenbank, abgeschaltete Live-Dienste und simulierte Kosten bleibt der betroffene Test blockiert.

| ID | Handlung | Erwartetes Ergebnis |
|---|---|---|
| 01 | Zwei Testprofile mit unterschiedlichen Firmen speichern und mehrfach wechseln. | Jedes Profil zeigt nur die eigenen Firmen, Filter und Exporte. |
| 02 | CH, AT und DE wählen und eine französische Testfirma hinzufügen. | Die französische Firma fehlt in der Ergebnisliste und im Export. |
| 03 | Falls nur England gewählt werden kann, Leeds und Cardiff vergleichen. | Nur Leeds erscheint. Der Ländercode GB allein reicht dafür nicht. |
| 04 | Dieselbe Domain mit www, Grossbuchstaben und Schlusspunkt importieren. | Ein möglicher Doppeleintrag wird erkennbar. Keine automatische Löschung. |
| 05 | Nach Branche filtern, dann einen Filter ohne Treffer setzen. | Trefferzahl, Tabelle und Export stimmen überein. Leere Ergebnisse sind verständlich. |
| 06 | Eine gültige und eine leere Test-PDF einzeln hochladen. | Die gültige Datei wird verarbeitet. Die leere Datei erzeugt eine verständliche Meldung. |
| 07 | CSV und XLSX mit «Müller, Test» und PLZ 01234 exportieren und wieder öffnen. | Umlaute, Komma, führende Null und Anzahl der Zeilen bleiben erhalten. |
| 08 | Sprache wechseln, Filter setzen und Seite neu laden. | Beschriftungen und Fehlermeldungen folgen der gewählten Sprache. Verhalten der Filter mit Spezifikation vergleichen. |
| 09 | Monatskosten lokal mit 9.99, 10.00 und 10.01 CHF simulieren, danach einen Monatswechsel. | Bei einer Schwelle von 10 CHF erscheint ab 10.00 eine Warnung. Der neue Monat beginnt bei null. |
| 10 | Einen Zeitüberschreitungsfehler simulieren und die Suche wiederholen. | Der zweite Versuch funktioniert ohne doppelte Datensätze oder doppelte Buchung. |
| 11 | Die zentrale Suche mit Tastatur und bei 375 Pixel Breite bedienen. | Fokus bleibt sichtbar. Suche, Filter und Export sind erreichbar. |
| 12 | Einen synthetischen Datensatz speichern und die Test-App neu starten. | Die Daten sind im richtigen Profil wieder verfügbar. |

## Bericht pro Test

Kopiere diese Vorlage. Halte Ergebnisse ausserhalb des öffentlichen Projekts fest.

- Test-ID, Datum, Version und Umgebung
- Methode (ausgeführt oder nur im Code geprüft)
- Status (bestanden, fehlgeschlagen, blockiert oder ungeprüft)
- Schritte und Testdaten
- Erwartung und Beobachtung
- Beleg ohne vertrauliche Angaben
- Priorität bei Fehlern (P1 Datenverlust oder Offenlegung, P2 Kernfunktion blockiert, P3 Einschränkung, P4 Darstellung)
- Korrekturvorschlag und Nachtest

Dokumentiere offene Risiken. Bei ungeklärten P1- oder P2-Befunden die Freigabe zurückstellen.
