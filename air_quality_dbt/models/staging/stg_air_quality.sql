select 
    measurement_id,
    city,
    country,
    latitude,
    longitude,
    pm25 as pm2_5,
    pm10,
    carbon_monoxide,
    nitrogen_dioxide,
    ozone,
    measurement_time,
    extracted_at
from {{ source('raw', 'air_quality_measurements') }}