select
    city,
    country,
    latitude,
    longitude,
    pm2_5,
    pm10,
    carbon_monoxide,
    nitrogen_dioxide,
    ozone,
    measurement_time,

    rank() over (order by pm2_5 desc) as pm2_5_rank,
    rank() over (order by pm10 desc) as pm10_rank,
    rank() over (order by ozone desc) as ozone_rank

from {{ ref('stg_air_quality') }}