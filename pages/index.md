---
title: European Air Quality
---

# European Air Quality

Current air quality overview across European capitals.


<!-- ====================================================== -->
<!-- BASE DATA: Lädt alle Daten aus unserem dbt Mart        -->
<!-- ====================================================== -->

```sql air_quality_data
select *
from air_quality.mart_city_air_quality
```


<!-- ====================================================== -->
<!-- FRAGE 7: Wie viele Hauptstädte vergleichen wir?        -->
<!-- ====================================================== -->

```sql city_count
select
    count(*) as total_cities
from ${air_quality_data}
```


<!-- ====================================================== -->
<!-- FRAGE 1A: Welche Hauptstadt hat den höchsten PM2.5?    -->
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
<!-- FRAGE 1B: Welche Hauptstadt hat den niedrigsten PM2.5? -->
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
<!-- FRAGE 2: Welche Hauptstadt hat den höchsten PM10?      -->
<!-- ====================================================== -->

```sql highest_pm10
select
    city,
    country,
    pm10
from ${air_quality_data}
where pm10_rank = 1
```


<!-- ====================================================== -->
<!-- FRAGE 3: Welche Hauptstädte haben hohe Ozonwerte?      -->
<!-- ====================================================== -->

```sql highest_ozone
select
    city,
    country,
    ozone
from ${air_quality_data}
where ozone_rank <= 10
order by ozone desc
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
/>

</Group>


<Group>

### Highest PM2.5

<BigValue
    data={highest_pm25}
    value=pm2_5
    fmt="0.0"
/>

**{highest_pm25[0].city}**

</Group>


<Group>

### Lowest PM2.5

<BigValue
    data={lowest_pm25}
    value=pm2_5
    fmt="0.0"
/>

**{lowest_pm25[0].city}**

</Group>


<Group>

### Highest PM10

<BigValue
    data={highest_pm10}
    value=pm10
    fmt="0.0"
/>

**{highest_pm10[0].city}**

</Group>

</Grid>


<!-- ====================================================== -->
<!-- OZONE OVERVIEW                                         -->
<!-- ====================================================== -->

## Ozone Overview

<FunnelChart
    data={highest_ozone}
    nameCol=city
    valueCol=ozone
    funnelSort=ascending
    title="Top 10 Capitals by Ozone Level"
    funnelAlign=left
/>