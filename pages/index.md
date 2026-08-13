---
title: European Air Quality
---


Latest available air quality snapshot across European capitals.

**Latest data:** {last_measurement[0].last_measurement} UTC


<!-- ====================================================== -->
<!-- BASE DATA: Lädt alle Daten aus dbt Mart        -->
<!-- ====================================================== -->

```sql air_quality_data
select *
from air_quality.mart_city_air_quality
```


<!-- ====================================================== -->
<!--  Wie viele Hauptstädte vergleichen wir?        -->
<!-- ====================================================== -->

```sql city_count
select
    count(*) as total_cities
from ${air_quality_data}
```


<!-- ====================================================== -->
<!--  Welche Hauptstadt hat den höchsten PM2.5?    -->
<!-- ====================================================== -->

```sql highest_pm25
select
    city,
    pm2_5
from ${air_quality_data}
order by pm2_5 desc
limit 1
```


<!-- ====================================================== -->
<!--  Welche Hauptstadt hat den niedrigsten PM2.5? -->
<!-- ====================================================== -->

```sql lowest_pm25
select
    city,
    pm2_5
from ${air_quality_data}
order by pm2_5 asc
limit 1
```


<!-- ====================================================== -->
<!-- Welche Hauptstadt hat den höchsten PM10?      -->
<!-- ====================================================== -->

```sql highest_pm10
select
    city,
    country,
    pm10
from ${air_quality_data}
order by pm10 desc
limit 1
```

<!-- ====================================================== -->
<!-- Wann wurden die angezeigten Air Quality Daten gemessen? -->
<!-- ====================================================== -->

```sql last_measurement
select
    measurement_time_display as last_measurement
from ${air_quality_data}
order by measurement_time desc
limit 1
```


<!-- ====================================================== -->
<!-- KPI OVERVIEW                                           -->
<!-- ====================================================== -->

<Grid cols=4>

<Group>

### European Capitals

<BigValue
    data={city_count}
    value=total_cities
    description="Capitals Analyzed"
/>

</Group>


<Group>

### Highest PM2.5

<BigValue
    data={highest_pm25}
    value=pm2_5
    title="(µg/m³)"
    fmt=num1
/>

**{highest_pm25[0].city}**

</Group>


<Group>

### Lowest PM2.5

<BigValue
    data={lowest_pm25}
    value=pm2_5
    title="(µg/m³)"
    fmt=num1
/>

**{lowest_pm25[0].city}**

</Group>


<Group>

### Highest PM10

<BigValue
    data={highest_pm10}
    value=pm10
    title="(µg/m³)"
    fmt=num1
/>

**{highest_pm10[0].city}**

</Group>

</Grid>

<!-- ====================================================== -->
<!-- Air Quality Across Europe PointMap                                -->
<!-- ====================================================== -->

## Air Quality Across Europe

<PointMap
    data={air_quality_data}
    lat=latitude
    long=longitude
    pointName=city
    height=500
    startingLat=52
    startingLong=15
    startingZoom=4
    basemap={`https://tile.openstreetmap.org/{z}/{x}/{y}.png`}
    attribution='© OpenStreetMap contributors'
    tooltip={[
        {id: 'city', showColumnName: false},
        {id: 'country', title: 'Country'},
        {id: 'pm2_5', title: 'PM2.5 (µg/m³)'},
        {id: 'pm10', title: 'PM10 (µg/m³)'},
        {id: 'ozone', title: 'Ozone (µg/m³)'},
        {id: 'nitrogen_dioxide', title: 'NO₂ (µg/m³)'},
        {id: 'carbon_monoxide', title: 'CO (µg/m³)'}
    ]}
/>

<!-- ====================================================== -->
<!-- PM2.5 vs PM10                                          -->
<!-- ====================================================== -->

## PM2.5 vs PM10 Across European Capitals

<ScatterPlot
    data={air_quality_data}
    x=pm10
    y=pm2_5
    xAxisTitle="PM10 (µg/m³)"
    yAxisTitle="PM2.5 (µg/m³)"
    tooltipTitle=city
    pointSize=10
/>
