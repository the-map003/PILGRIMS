<?php

namespace App\Http\Controllers;

use Illuminate\Http\RedirectResponse;
use Illuminate\Http\Request;

class LocaleController extends Controller
{
    public function update(Request $request, string $locale): RedirectResponse
    {
        $supported = config('site.supported_locales', ['en']);

        if (! in_array($locale, $supported, true)) {
            abort(404);
        }

        $request->session()->put('locale', $locale);

        if ($user = $request->user()) {
            $user->forceFill(['preferred_language' => $locale])->save();
        }

        return redirect()->back();
    }
}
