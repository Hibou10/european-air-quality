# European Air Quality Data Pipeline

Ein End-to-End-Data-Engineering-Projekt zur Analyse der aktuellen Luftqualität in **45 europäischen Hauptstädten**.

Die Pipeline ruft aktuelle Luftqualitätsdaten über die [Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api) ab, speichert die Rohdaten zunächst als JSON, lädt sie anschließend in PostgreSQL, transformiert sie mit dbt und visualisiert die Ergebnisse in einem interaktiven Evidence-Dashboard.

---

## Architektur

```text
Open-Meteo Air Quality API
          ↓
     Python Extract
          ↓
 european_capitals.json
          ↓
      Python Load
          ↓
    PostgreSQL Raw
          ↓
         dbt
    Staging → Mart
          ↓
       Evidence
          ↓
 Interaktives Dashboard
```

---

## Tech Stack

- [Python](https://www.python.org/) – API-Abfragen und Laden der Daten
- [Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api) – Datenquelle für Luftqualitätsdaten
- **JSON** – Zwischenspeicherung der API-Rohdaten
- [PostgreSQL](https://www.postgresql.org/) – Speicherung der Daten
- [SQLAlchemy](https://www.sqlalchemy.org/) – Verbindung zwischen Python und PostgreSQL
- [dbt](https://www.getdbt.com/) – Transformation, Modellierung und Tests
- [Evidence](https://evidence.dev/) – SQL-basiertes Dashboard und Datenvisualisierung
- **SQL** – Datenanalyse und Transformation
- [Git](https://git-scm.com/) & [GitHub](https://github.com/) – Versionskontrolle

---

## Datenpipeline

### 1. Extract

Python ruft über die [Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api) aktuelle Luftqualitätsdaten für 45 europäische Hauptstädte ab.

Folgende Schadstoffe werden verarbeitet:

- PM2.5
- PM10
- Kohlenmonoxid (CO)
- Stickstoffdioxid (NO₂)
- Ozon (O₃)

Alle Messungen werden mit **UTC** als gemeinsamer Zeitzone abgerufen. Dadurch können Städte aus unterschiedlichen europäischen Zeitzonen auf derselben Zeitbasis miteinander verglichen werden.

Die API-Antworten werden zunächst in folgender JSON-Datei gespeichert:

```text
raw_data/european_capitals.json
```

---

### 2. Load

Der Python-Loader liest die gespeicherten JSON-Daten ein und lädt sie anschließend in PostgreSQL.

Die Rohdaten werden in folgender Tabelle gespeichert:

```text
raw.air_quality_measurements
```

Damit bildet PostgreSQL die Raw-Schicht der Datenpipeline.

Die Verbindung zwischen Python und PostgreSQL wird über [SQLAlchemy](https://docs.sqlalchemy.org/) hergestellt.

---

### 3. Transform

Die Rohdaten werden anschließend mit [dbt](https://docs.getdbt.com/) transformiert.

Die Daten durchlaufen zwei Modelle:

```text
raw.air_quality_measurements
          ↓
analytics.stg_air_quality
          ↓
analytics.mart_city_air_quality
```

Das Staging-Modell bereitet und standardisiert die Rohdaten für die weitere Analyse.

Das Mart-Modell enthält den finalen analytischen Datensatz, der anschließend vom Evidence-Dashboard verwendet wird.

Zusätzlich werden dbt-Tests eingesetzt, um die Datenqualität innerhalb der Transformationsschicht zu überprüfen.

---

### 4. Visualisierung

[Evidence](https://evidence.dev/) greift auf das analytische Mart zu und stellt die Daten in einem interaktiven Dashboard dar.

Das Dashboard besteht aus drei Hauptseiten.

### European Air Quality

Die Startseite bietet einen Überblick über den zuletzt geladenen Luftqualitäts-Snapshot.

Angezeigt werden unter anderem:

- Anzahl der analysierten europäischen Hauptstädte
- Hauptstadt mit dem höchsten PM2.5-Wert
- Hauptstadt mit dem niedrigsten PM2.5-Wert
- Hauptstadt mit dem höchsten PM10-Wert
- Interaktive Karte der europäischen Hauptstädte
- Scatter Plot zum Vergleich von PM2.5 und PM10

### Pollutants

Diese Seite ermöglicht eine detailliertere Analyse der einzelnen Schadstoffe.

Enthalten sind:

- Normalisierte Heatmap aller Schadstoffe
- Top 10 Hauptstädte nach PM2.5
- Top 10 Hauptstädte nach PM10
- Ranking der Ozonwerte
- Ranking der Stickstoffdioxidwerte

Für die Heatmap werden die Werte jedes Schadstoffs unabhängig voneinander auf einer Skala von **0 bis 100 normalisiert**.

Dabei bedeutet:

```text
0   = niedrigster gemessener Wert im aktuellen Datensatz
100 = höchster gemessener Wert im aktuellen Datensatz
```

Die Werte stellen somit einen relativen Vergleich zwischen den 45 Hauptstädten dar.

### Capitals

Auf dieser Seite können einzelne Hauptstädte interaktiv untersucht und miteinander verglichen werden.

Der Nutzer kann:

- eine Hauptstadt auswählen
- deren Schadstoffwerte anzeigen
- zwei Hauptstädte miteinander vergleichen
- normalisierte Schadstoffwerte vergleichen
- die Rankings der beiden Städte vergleichen

Die Rankings werden über alle 45 Hauptstädte berechnet.

Dabei bedeutet:

```text
Rank #1 = höchste gemessene Konzentration
```

---

## Projektstruktur

```text
European Air Quality/
│
├── air_quality_dbt/
│   ├── models/
│   │   ├── marts/
│   │   ├── sources/
│   │   └── staging/
│   └── dbt_project.yml
│
├── pages/
│   ├── index.md
│   ├── pollutants.md
│   └── capitals.md
│
├── python/
│   ├── config/
│   ├── extract/
│   └── load/
│
├── raw_data/
│   └── european_capitals.json
│
├── sources/
│   └── air_quality/
│
├── main.py
├── package.json
└── README.md
```

---

## Datenqualität

Während der Entwicklung wurde die Datenpipeline auf mehreren Ebenen überprüft.

Der aktuelle Datensatz enthält:

- **45 Datensätze** in der Raw-Schicht
- **45 unterschiedliche europäische Hauptstädte**
- **45 Datensätze** im analytischen Mart
- **einen aktuellen Snapshot pro Hauptstadt**

Zusätzlich werden dbt-Tests verwendet, um die Datenqualität der Transformationsschicht zu überprüfen.

Mehr Informationen zu dbt-Tests:
[dbt Data Tests Documentation](https://docs.getdbt.com/docs/build/data-tests)

---

## Umgang mit Zeitzonen

Die Open-Meteo API wird mit:

```text
timezone = UTC
```

abgefragt.

Dadurch verwenden alle 45 Hauptstädte dieselbe Zeitreferenz.

Das ist besonders wichtig, da sich europäische Hauptstädte in unterschiedlichen Zeitzonen befinden.

Der Zeitpunkt des zuletzt geladenen Snapshots wird im Dashboard deshalb ausdrücklich in **UTC** angezeigt.

Weitere Informationen:
[Open-Meteo Air Quality API Documentation](https://open-meteo.com/en/docs/air-quality-api)

---

## Projekt lokal ausführen

### Voraussetzungen

Für die lokale Ausführung werden benötigt:

- [Python](https://www.python.org/downloads/)
- [PostgreSQL](https://www.postgresql.org/download/)
- [Node.js](https://nodejs.org/)
- [dbt](https://docs.getdbt.com/docs/core/installation-overview)
- [Git](https://git-scm.com/downloads)

---

### 1. Neue Daten von der API abrufen

```bash
python -c "from python.extract.extractor import extract_all_cities; extract_all_cities()"
```

Dadurch wird:

```text
raw_data/european_capitals.json
```

mit den aktuellen API-Daten aktualisiert.

---

### 2. Alten Snapshot aus PostgreSQL entfernen

```sql
TRUNCATE TABLE raw.air_quality_measurements;
```

---

### 3. Neue Daten nach PostgreSQL laden

```bash
python main.py
```

---

### 4. dbt-Modelle aktualisieren

```bash
cd air_quality_dbt
dbt run
```

Weitere Informationen:
[dbt run Documentation](https://docs.getdbt.com/reference/commands/run)

---

### 5. Evidence-Datenquelle aktualisieren

Zurück in den Hauptordner wechseln:

```bash
cd ..
```

Anschließend:

```bash
npm run sources
```

---

### 6. Evidence-Dashboard starten

```bash
npm run dev
```

Das Dashboard kann anschließend lokal im Browser geöffnet werden.

Weitere Informationen:
[Evidence Documentation](https://docs.evidence.dev/)

---

## Datenquelle

Die Luftqualitätsdaten stammen aus der:

### Open-Meteo Air Quality API

https://open-meteo.com/en/docs/air-quality-api

Die im Dashboard dargestellten Werte entsprechen dem **zuletzt durch die Pipeline abgerufenen Snapshot**.

Das Dashboard stellt daher keine historischen Durchschnittswerte und keine dauerhaft live aktualisierten Daten dar.

---

## Mögliche Weiterentwicklungen

Das Projekt kann zukünftig unter anderem um folgende Funktionen erweitert werden:

- Automatisierte Ausführung der gesamten Pipeline
- Speicherung historischer Snapshots
- Zeitreihenanalysen der Luftqualität
- Geplante tägliche Datenabfragen
- Erweiterte dbt-Tests
- Klassifizierung anhand von Luftqualitäts-Grenzwerten
- Cloud-gehostete PostgreSQL-Datenbank
- Automatisiertes Deployment des Dashboards

---

## Dokumentation

- **Open-Meteo Air Quality API:**  
  https://open-meteo.com/en/docs/air-quality-api

- **Python:**  
  https://docs.python.org/3/

- **PostgreSQL:**  
  https://www.postgresql.org/docs/

- **SQLAlchemy:**  
  https://docs.sqlalchemy.org/

- **dbt:**  
  https://docs.getdbt.com/

- **Evidence:**  
  https://docs.evidence.dev/

- **Git:**  
  https://git-scm.com/doc

- **GitHub:**  
  https://docs.github.com/

---

## Autor

**Hicham Boulaayad**

Data Engineering / Analytics Portfolio Project
