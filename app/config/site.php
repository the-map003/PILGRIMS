<?php

return [

    /*
    |--------------------------------------------------------------------------
    | Public site name
    |--------------------------------------------------------------------------
    |
    | Single place to change branding until the owner confirms Q1
    | (KIHEBO PILGRIMS vs KIBEHO PILGRIMS). The destination shrine is
    | always spelled "Kibeho" via destination_name.
    |
    */

    'name' => env('SITE_NAME', 'KIHEBO PILGRIMS'),

    'destination_name' => env('SITE_DESTINATION_NAME', 'Kibeho'),

    'comments_enabled' => (bool) env('COMMENTS_ENABLED', true),

    'supported_locales' => array_values(array_filter(array_map(
        'trim',
        explode(',', (string) env('APP_SUPPORTED_LOCALES', 'en,fr,rw'))
    ))),

    'default_locale' => env('APP_LOCALE', 'en'),

];
