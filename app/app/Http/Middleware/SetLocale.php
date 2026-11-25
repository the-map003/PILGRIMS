<?php

namespace App\Http\Middleware;

use Closure;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\App;
use Illuminate\Support\Facades\URL;
use Symfony\Component\HttpFoundation\Response;

class SetLocale
{
    public function handle(Request $request, Closure $next): Response
    {
        $supported = config('site.supported_locales', ['en']);
        $locale = $request->session()->get('locale', config('site.default_locale', 'en'));

        if (! in_array($locale, $supported, true)) {
            $locale = config('site.default_locale', 'en');
        }

        App::setLocale($locale);
        URL::defaults(['locale' => $locale]);

        return $next($request);
    }
}
