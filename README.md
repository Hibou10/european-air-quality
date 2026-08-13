# 🌍 European Air Quality Data Pipeline

Ein End-to-End-Data-Engineering-Projekt zur Analyse der aktuellen Luftqualität in **45 europäischen Hauptstädten**.

Die Pipeline extrahiert Luftqualitätsdaten aus der **Open-Meteo API**, speichert und verarbeitet sie mit **Python, PostgreSQL und dbt** und visualisiert die Ergebnisse in einem interaktiven **Evidence Dashboard**.

---

## 📊 Dashboard

Das Dashboard bietet:

- 🌍 Luftqualitätsübersicht für 45 europäische Hauptstädte
- 🗺️ Interaktive Karte der Messwerte
- 📊 Vergleich von PM2.5, PM10, NO₂, Ozon und CO
- 🔥 Heatmap zum Vergleich der Schadstoffkonzentrationen
- 🏙️ Interaktiver Vergleich zweier Hauptstädte
- 🏆 Schadstoff-Rankings aller Hauptstädte

Die dargestellten Daten entsprechen dem **zuletzt ausgeführten Pipeline-Snapshot** und werden einheitlich in **UTC** verarbeitet.

---

## ⚙️ Data Pipeline

```text
Open-Meteo Air Quality API
            ↓
      Python Extraction
            ↓
     Raw JSON Storage
            ↓
        PostgreSQL
            ↓
     dbt Transformation
      Staging → Mart
            ↓
         Evidence
            ↓
   Interactive Dashboard
```

---

## 🧰 Tech Stack

### Data Engineering

![Python](https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)
![dbt](https://img.shields.io/badge/DBT-FF694B?style=for-the-badge&logo=dbt&logoColor=white)
![ETL/ELT](https://img.shields.io/badge/ELT-008080?style=for-the-badge)

### Database

![PostgreSQL](https://img.shields.io/badge/POSTGRESQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLALCHEMY-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)

### Analytics & Visualization

![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge)
![Evidence](https://img.shields.io/badge/EVIDENCE-000000?style=for-the-badge)

### Development Tools

![Git](https://img.shields.io/badge/GIT-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&logo=github&logoColor=white)
![VS Code](https://img.shields.io/badge/VS_CODE-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)

---

## 📁 Datenmodell

```text
Open-Meteo API
      ↓
raw.air_quality_measurements
      ↓
analytics.stg_air_quality
      ↓
analytics.mart_city_air_quality
      ↓
Evidence Dashboard
```

Das Projekt verarbeitet die aktuellen Messwerte für:

**PM2.5 · PM10 · NO₂ · Ozon (O₃) · Kohlenmonoxid (CO)**

---

## ▶️ Pipeline ausführen

```bash
# Daten von der API abrufen
python -c "from python.extract.extractor import extract_all_cities; extract_all_cities()"

# Daten nach PostgreSQL laden
python main.py

# dbt Transformation
cd air_quality_dbt
dbt run

# Evidence aktualisieren
cd ..
npm run sources

# Dashboard starten
npm run dev
```

---

## 🔗 Datenquelle

Die Luftqualitätsdaten stammen aus der  
[Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api).

Weitere Dokumentation:

- [dbt Documentation](https://docs.getdbt.com/)
- [Evidence Documentation](https://docs.evidence.dev/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

---

Data Engineering & Analytics Portfolio Project
