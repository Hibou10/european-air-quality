select
    *,
    to_char(
        measurement_time,
        'DD Mon YYYY, HH24:MI'
    ) as measurement_time_display
from mart_city_air_quality