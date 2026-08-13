---
title: Capitals
---

Explore air quality metrics for individual European capitals.

<!-- ====================================================== -->
<!-- BASE DATA: Lädt alle Daten aus dbt Mart        -->
<!-- ====================================================== -->

```sql air_quality_data
select *
from air_quality.mart_city_air_quality
```

<!-- ====================================================== -->
<!-- Liste aller Hauptstädte für das Dropdown               -->
<!-- ====================================================== -->

```sql capital_list
select
    city
from ${air_quality_data}
order by city
```

<!-- ====================================================== -->
<!-- Hauptstadt auswählen                                   -->
<!-- ====================================================== -->

<Dropdown
    data={capital_list}
    name=selected_city
    value=city
    title="Select a Capital"
    defaultValue="Berlin"
/>

<!-- ====================================================== -->
<!-- Daten der ausgewählten Hauptstadt                      -->
<!-- ====================================================== -->

```sql selected_capital
select
    city,
    country,
    pm2_5,
    pm10,
    ozone,
    nitrogen_dioxide,
    carbon_monoxide
from ${air_quality_data}
where city = '${inputs.selected_city.value}'
```

## {selected_capital[0].city}, {selected_capital[0].country}

<Grid cols=5>

<BigValue
    data={selected_capital}
    value=pm2_5
    title="PM2.5"
    description="µg/m³"
    fmt=num1
/>

<BigValue
    data={selected_capital}
    value=pm10
    title="PM10"
    description="µg/m³"
    fmt=num1
/>

<BigValue
    data={selected_capital}
    value=ozone
    title="Ozone"
    description="µg/m³"
    fmt=num1
/>

<BigValue
    data={selected_capital}
    value=nitrogen_dioxide
    title="NO₂"
    description="µg/m³"
    fmt=num1
/>

<BigValue
    data={selected_capital}
    value=carbon_monoxide
    title="CO"
    description="µg/m³"
    fmt=num1
/>

</Grid>

<!-- ====================================================== -->
<!-- Zwei Hauptstädte miteinander vergleichen               -->
<!-- ====================================================== -->

## Compare Capitals

Select two European capitals to compare their air pollutant concentrations.

<Grid cols=2>

<Dropdown
    data={capital_list}
    name=capital_a
    value=city
    title="Capital A"
    defaultValue="Berlin"
/>

<Dropdown
    data={capital_list}
    name=capital_b
    value=city
    title="Capital B"
    defaultValue="London"
/>

</Grid>


<!-- ====================================================== -->
<!-- Daten der beiden ausgewählten Hauptstädte              -->
<!-- ====================================================== -->


```sql comparison_scores
with normalized as (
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
)

select city, 'PM2.5' as pollutant, pm25_score as score, 1 as sort_order
from normalized
where city in ('${inputs.capital_a.value}', '${inputs.capital_b.value}')

union all

select city, 'PM10', pm10_score, 2
from normalized
where city in ('${inputs.capital_a.value}', '${inputs.capital_b.value}')

union all

select city, 'NO₂', no2_score, 3
from normalized
where city in ('${inputs.capital_a.value}', '${inputs.capital_b.value}')

union all

select city, 'Ozone', ozone_score, 4
from normalized
where city in ('${inputs.capital_a.value}', '${inputs.capital_b.value}')

union all

select city, 'CO', co_score, 5
from normalized
where city in ('${inputs.capital_a.value}', '${inputs.capital_b.value}')

order by sort_order, city
```


<BarChart
    data={comparison_scores}
    x=pollutant
    y=score
    series=city
    type=grouped
    title="Relative Pollutant Comparison"
    yAxisTitle="Relative Score (0–100)"
    yMin=0
    yMax=100
    labels=true
    sort=false
/>


> Scores are normalized from 0 to 100 across all 45 capitals.  
> A higher score indicates a higher measured concentration relative to the other capitals.

## Capital Rankings

Rank among all 45 European capitals.

**#1 = highest measured concentration.**

```sql comparison_rankings
with rankings as (
    select
        city,
        rank() over (order by pm2_5 desc) as pm25_rank,
        rank() over (order by pm10 desc) as pm10_rank,
        rank() over (order by nitrogen_dioxide desc) as no2_rank,
        rank() over (order by ozone desc) as ozone_rank,
        rank() over (order by carbon_monoxide desc) as co_rank
    from ${air_quality_data}
),

selected as (
    select *
    from rankings
    where city in (
        '${inputs.capital_a.value}',
        '${inputs.capital_b.value}'
    )
)

select
    'PM2.5 Rank' as metric,
    max(case when city = '${inputs.capital_a.value}' then pm25_rank end) as capital_a,
    max(case when city = '${inputs.capital_b.value}' then pm25_rank end) as capital_b,
    1 as sort_order
from selected

union all

select
    'PM10 Rank',
    max(case when city = '${inputs.capital_a.value}' then pm10_rank end),
    max(case when city = '${inputs.capital_b.value}' then pm10_rank end),
    2
from selected

union all

select
    'NO₂ Rank',
    max(case when city = '${inputs.capital_a.value}' then no2_rank end),
    max(case when city = '${inputs.capital_b.value}' then no2_rank end),
    3
from selected

union all

select
    'Ozone Rank',
    max(case when city = '${inputs.capital_a.value}' then ozone_rank end),
    max(case when city = '${inputs.capital_b.value}' then ozone_rank end),
    4
from selected

union all

select
    'CO Rank',
    max(case when city = '${inputs.capital_a.value}' then co_rank end),
    max(case when city = '${inputs.capital_b.value}' then co_rank end),
    5
from selected

order by sort_order
```


<DataTable data={comparison_rankings}>
    <Column id=metric title="Metric"/>
    <Column id=capital_a title={inputs.capital_a.value}/>
    <Column id=capital_b title={inputs.capital_b.value}/>
</DataTable>