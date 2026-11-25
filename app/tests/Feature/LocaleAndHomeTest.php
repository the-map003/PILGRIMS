<?php

namespace Tests\Feature;

use Tests\TestCase;

class LocaleAndHomeTest extends TestCase
{
    public function test_home_page_renders_site_name(): void
    {
        $response = $this->get('/');

        $response->assertOk();
        $response->assertSee(config('site.name'));
        $response->assertSee(__('home.hero_title'), false);
    }

    public function test_locale_can_be_switched_to_french(): void
    {
        $this->from('/');
        $response = $this->get('/locale/fr');

        $response->assertRedirect('/');
        $this->assertEquals('fr', session('locale'));

        $home = $this->get('/');
        $home->assertOk();
        $home->assertSee(__('nav.home', [], 'fr'), false);
    }

    public function test_locale_can_be_switched_to_kinyarwanda(): void
    {
        $this->get('/locale/rw')->assertRedirect();
        $this->assertEquals('rw', session('locale'));

        $this->get('/')->assertSee(__('nav.home', [], 'rw'), false);
    }

    public function test_unsupported_locale_returns_not_found(): void
    {
        $this->get('/locale/xx')->assertNotFound();
    }

    public function test_site_name_comes_from_config(): void
    {
        config(['site.name' => 'TEST PILGRIMS NAME']);

        $this->get('/')->assertSee('TEST PILGRIMS NAME');
    }
}
