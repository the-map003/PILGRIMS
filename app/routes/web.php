<?php

use App\Http\Controllers\Auth\SimpleAuthController;
use App\Http\Controllers\HomeController;
use App\Http\Controllers\LocaleController;
use App\Http\Controllers\PageController;
use Illuminate\Support\Facades\Route;

Route::get('/', HomeController::class)->name('home');
Route::get('/locale/{locale}', [LocaleController::class, 'update'])->name('locale.update');

Route::middleware('guest')->group(function () {
    Route::get('/login', [SimpleAuthController::class, 'showLogin'])->name('login');
    Route::post('/login', [SimpleAuthController::class, 'login']);
    Route::get('/register', [SimpleAuthController::class, 'showRegister'])->name('register');
    Route::post('/register', [SimpleAuthController::class, 'register']);
});

Route::post('/logout', [SimpleAuthController::class, 'logout'])->middleware('auth')->name('logout');

Route::get('/pilgrimage', fn () => app(PageController::class)->placeholder(__('nav.pilgrimage'), 'pilgrimage overview'))->name('pilgrimage.index');
Route::get('/pilgrimage/history', fn () => app(PageController::class)->placeholder(__('nav.history'), 'history of the pilgrimage'))->name('pilgrimage.history');
Route::get('/pilgrimage/spiritual-meaning', fn () => app(PageController::class)->placeholder(__('nav.spiritual_meaning'), 'spiritual meaning'))->name('pilgrimage.meaning');
Route::get('/pilgrimage/kibeho', fn () => app(PageController::class)->placeholder(__('nav.kibeho'), 'Kibeho and Our Lady of Sorrows'))->name('pilgrimage.kibeho');
Route::get('/pilgrimage/prepare', fn () => app(PageController::class)->placeholder(__('nav.prepare'), 'preparation guide'))->name('pilgrimage.prepare');

Route::get('/route', fn () => app(PageController::class)->placeholder(__('nav.route'), 'route overview and map'))->name('route.index');
Route::get('/route/{station}', fn (string $station) => app(PageController::class)->placeholder(ucfirst($station), "station page for {$station}"))->name('route.station');

Route::get('/testimonies', fn () => app(PageController::class)->placeholder(__('nav.testimonies'), 'testimony listing'))->name('testimonies.index');
Route::get('/testimonies/submit', fn () => app(PageController::class)->placeholder(__('nav.share_testimony'), 'submission form'))->name('testimonies.submit');
Route::get('/gallery', fn () => app(PageController::class)->placeholder(__('nav.gallery'), 'photo gallery'))->name('gallery.index');
Route::get('/videos', fn () => app(PageController::class)->placeholder(__('nav.videos'), 'video listing'))->name('videos.index');
Route::get('/audio', fn () => app(PageController::class)->placeholder(__('nav.audio'), 'audio listing'))->name('audio.index');
Route::get('/editions', fn () => app(PageController::class)->placeholder(__('nav.editions'), 'editions archive'))->name('editions.index');
Route::get('/about', fn () => app(PageController::class)->placeholder(__('nav.about'), 'about organisers and partners'))->name('about');
Route::get('/contact', fn () => app(PageController::class)->placeholder(__('nav.contact'), 'contact form'))->name('contact');
Route::get('/pages/{slug}', [PageController::class, 'show'])->name('pages.show');

Route::view('/dashboard', 'pages.placeholder', [
    'title' => 'Dashboard',
    'topic' => 'contributor dashboard',
])->middleware('auth')->name('dashboard');
