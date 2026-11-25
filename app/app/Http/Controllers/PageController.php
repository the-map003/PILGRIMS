<?php

namespace App\Http\Controllers;

use Illuminate\View\View;

class PageController extends Controller
{
    public function placeholder(string $title, string $topic): View
    {
        return view('pages.placeholder', compact('title', 'topic'));
    }

    public function show(string $slug): View
    {
        $pages = [
            'privacy' => [__('footer.privacy'), 'privacy policy draft for legal review'],
            'terms' => [__('footer.terms'), 'terms of use draft for legal review'],
            'content-guidelines' => [__('footer.guidelines'), 'content and moderation guidelines'],
        ];

        abort_unless(isset($pages[$slug]), 404);

        return $this->placeholder($pages[$slug][0], $pages[$slug][1]);
    }
}
