# App QA Checklist

A small offline CSV checker and a 12-case manual test plan for B2B apps. Includes synthetic examples and an optional Claude Code skill. No API keys or third-party Python packages required.

## Einstieg auf dem Mac

Öffne den entpackten Ordner in Claude Code und gib `/app-qa CSV-Demo` ein. Der Skill in [.claude/skills/app-qa](.claude/skills/app-qa/SKILL.md) erstellt zuerst einen Prüfplan. Bestätige die Ausführung erst, wenn du die vorgeschlagenen Schritte gelesen hast. Falls du den Befehl nicht siehst, öffne eine neue Sitzung im Projektordner oder nutze die [Checkliste](CHECKLIST.md) direkt.

Für eine eigene App kopierst du nur den Ordner `.claude/skills/app-qa` und die Checkliste in eine getrennte, private Testkopie. Bestehende Dateien vorher vergleichen. Auf dem Mac blendet Cmd + Umschalt + Punkt versteckte Ordner ein. Prüfe vorab, dass die Kopie weder echte Kundendaten noch produktive Verbindungen enthält. Öffne die Kopie und starte zum Beispiel `/app-qa Länderfilter und Export`. Halte alle Testberichte und Daten lokal. Das öffentliche Projekt enthält ausschliesslich erfundene Beispiele.

ECC ist optional und wird hier weder installiert noch mitgeliefert. Die Regeln im Skill sind Arbeitsanweisungen und bieten keine technische Isolation.

## Run the examples

From the extracted folder, use Python 3.9+ in a terminal. No Claude subscription is needed for these commands.

```sh
python3 check_leads.py examples/clean.csv
python3 check_leads.py examples/demo.csv
python3 -B -m unittest -v
```

The clean file returns 0. The demo deliberately returns 1 with three findings on lines 4, 5 and 6. Invalid input returns 2. The six unit tests cover both parsing and reporting.

Use UTF-8 files with comma or semicolon separators and the exact column names `company`, `domain`, `country`. Use bare domains and two-letter country codes. The default selection is CH, AT and DE. To change it, append `--countries CH AT DE PL`.

The script reads the file locally. It flags blank required values, unexpected countries, inconsistent row lengths and possible duplicate domains. It ignores case, a leading www. and trailing dots. A shared domain can belong to several companies. Review matches manually. The script does not verify real businesses, check XLSX files or test a running app.

## Contributing

Suggest a reproducible case with synthetic input, an expected outcome and the observed result. For changes to the checker, add a regression test and run the suite. Keep customer data and private reports out of issues and pull requests.

[MIT License](LICENSE)
