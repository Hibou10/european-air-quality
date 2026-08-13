---
title: Pollutants
---

Detailed comparison of air pollutant concentrations across European capitals.  
The heatmap provides an overall comparison, followed by selected pollutant deep dives.

<!-- ====================================================== -->
<!-- BASE DATA: Lädt alle Daten aus dbt Mart        -->
<!-- ====================================================== -->

```sql air_quality_data
select *
from air_quality.mart_city_air_quality
```

<!-- ====================================================== -->
<!-- Normalisierte Schadstoffwerte für die Heatmap          -->
<!-- 0 = niedrigster Wert, 100 = höchster Wert              -->
<!-- ====================================================== -->


```sql pollutant_heatmap
select
    city,

    round(
        100 * (pm2_5 - min(pm2_5) over ())
        / nullif(max(pm2_5) over () - min(pm2_5) over (), 0),
        1
    ) as pm25_score,

    round(
        100 * (pm10 - min(pm10) over ())
        / nullif(max(pm10) over () - min(pm10) over (), 0),
        1
    ) as pm10_score,

    round(
        100 * (ozone - min(ozone) over ())
        / nullif(max(ozone) over () - min(ozone) over (), 0),
        1
    ) as ozone_score,

    round(
        100 * (nitrogen_dioxide - min(nitrogen_dioxide) over ())
        / nullif(
            max(nitrogen_dioxide) over () - min(nitrogen_dioxide) over (),
            0
        ),
        1
    ) as no2_score,

    round(
        100 * (carbon_monoxide - min(carbon_monoxide) over ())
        / nullif(
            max(carbon_monoxide) over () - min(carbon_monoxide) over (),
            0
        ),
        1
    ) as co_score

from ${air_quality_data}
```

<!-- ====================================================== -->
<!-- Heatmap-Daten in langes Format bringen                -->
<!-- ====================================================== -->

```sql heatmap_long
select city, 'PM2.5' as pollutant, pm25_score as score
from ${pollutant_heatmap}

union all

select city, 'PM10' as pollutant, pm10_score as score
from ${pollutant_heatmap}

union all

select city, 'Ozone' as pollutant, ozone_score as score
from ${pollutant_heatmap}

union all

select city, 'NO₂' as pollutant, no2_score as score
from ${pollutant_heatmap}

union all

select city, 'CO' as pollutant, co_score as score
from ${pollutant_heatmap}
```


## Pollutant Heatmap

Relative pollutant levels across European capitals.  
A score of **0** represents the lowest value in the dataset and **100** the highest.

> **How to read this heatmap:** Values are normalized from 0 to 100 for each pollutant.  
> A higher score indicates a higher pollutant concentration relative to the other capitals in this dataset.

<Heatmap
    data={heatmap_long}
    x=pollutant
    y=city
    value=score
    title="Relative Pollutant Levels by Capital"
/>

<!-- ====================================================== -->
<!-- Welche 10 Hauptstädte haben die höchsten PM2.5-Werte? -->
<!-- ====================================================== -->

```sql top_pm25
select
    city,
    country,
    pm2_5
from ${air_quality_data}
order by pm2_5 desc
limit 10
```

## PM2.5

Top 10 European capitals with the highest PM2.5 concentrations.

<BarChart
    data={top_pm25}
    x=city
    y=pm2_5
    swapXY=true
    xAxisTitle="PM2.5 (µg/m³)"
    title="Top 10 Capitals by PM2.5"
/>

<!-- ====================================================== -->
<!-- Welche 10 Hauptstädte haben die höchsten PM10-Werte?  -->
<!-- ====================================================== -->

```sql top_pm10
select
    city,
    country,
    pm10
from ${air_quality_data}
order by pm10 desc
limit 10
```


## PM10

Top 10 European capitals with the highest PM10 concentrations.

<BarChart
    data={top_pm10}
    x=city
    y=pm10
    swapXY=true
    xAxisTitle="PM10 (µg/m³)"
    title="Top 10 Capitals by PM10"
/>

<!-- ====================================================== -->
<!-- Ozonwerte aller europäischen Hauptstädte               -->
<!-- ====================================================== -->

```sql top_ozone
select
    city,
    country,
    ozone
from ${air_quality_data}
order by ozone desc
```

## Ozone (O₃)

European capitals ranked by ozone concentration.

<DataTable data={top_ozone}>
    <Column id=city title="City"/>
    <Column id=country title="Country"/>
    <Column id=ozone title="Ozone (µg/m³)" fmt=num1 contentType=colorscale colorScale=info/>
</DataTable>

<!-- ====================================================== -->
<!-- NO₂-Werte aller europäischen Hauptstädte               -->
<!-- ====================================================== -->

```sql no2_data
select
    city,
    country,
    nitrogen_dioxide
from ${air_quality_data}
order by nitrogen_dioxide desc
```


## Nitrogen Dioxide (NO₂)

European capitals ranked by nitrogen dioxide concentrations.

<DataTable data={no2_data}>
    <Column id=city title="City"/>
    <Column id=country title="Country"/>
    <Column 
        id=nitrogen_dioxide 
        title="NO₂ (µg/m³)" 
        fmt=num1 
        contentType=colorscale 
        colorScale=info
    />
</DataTable>

