@php
  $siteName = config('site.name');
  $locale = app()->getLocale();
@endphp
<header id="header" class="header d-flex align-items-center sticky-top">
  <div class="container position-relative d-flex align-items-center justify-content-between">

    <a href="{{ route('home') }}" class="logo d-flex align-items-center me-auto me-xl-0">
      <h1 class="sitename">{{ $siteName }}</h1>
    </a>

    <nav id="navmenu" class="navmenu" aria-label="{{ __('nav.main') }}">
      <ul>
        <li><a href="{{ route('home') }}" class="{{ request()->routeIs('home') ? 'active' : '' }}">{{ __('nav.home') }}</a></li>
        <li class="dropdown"><a href="{{ route('pilgrimage.index') }}"><span>{{ __('nav.pilgrimage') }}</span> <i class="bi bi-chevron-down toggle-dropdown"></i></a>
          <ul>
            <li><a href="{{ route('pilgrimage.history') }}">{{ __('nav.history') }}</a></li>
            <li><a href="{{ route('pilgrimage.meaning') }}">{{ __('nav.spiritual_meaning') }}</a></li>
            <li><a href="{{ route('pilgrimage.kibeho') }}">{{ __('nav.kibeho') }}</a></li>
            <li><a href="{{ route('pilgrimage.prepare') }}">{{ __('nav.prepare') }}</a></li>
          </ul>
        </li>
        <li class="dropdown"><a href="{{ route('route.index') }}"><span>{{ __('nav.route') }}</span> <i class="bi bi-chevron-down toggle-dropdown"></i></a>
          <ul>
            <li><a href="{{ route('route.index') }}">{{ __('nav.route_overview') }}</a></li>
            <li><a href="{{ route('route.station', 'musambira') }}">Musambira</a></li>
            <li><a href="{{ route('route.station', 'ruhango') }}">Ruhango</a></li>
            <li><a href="{{ route('route.station', 'nyanza') }}">Nyanza</a></li>
            <li><a href="{{ route('route.station', 'murambi') }}">Murambi</a></li>
            <li><a href="{{ route('route.station', 'kibeho') }}">{{ config('site.destination_name') }}</a></li>
          </ul>
        </li>
        <li><a href="{{ route('testimonies.index') }}">{{ __('nav.testimonies') }}</a></li>
        <li><a href="{{ route('gallery.index') }}">{{ __('nav.gallery') }}</a></li>
        <li><a href="{{ route('videos.index') }}">{{ __('nav.videos') }}</a></li>
        <li><a href="{{ route('audio.index') }}">{{ __('nav.audio') }}</a></li>
        <li><a href="{{ route('editions.index') }}">{{ __('nav.editions') }}</a></li>
        <li><a href="{{ route('about') }}">{{ __('nav.about') }}</a></li>
        <li><a href="{{ route('contact') }}">{{ __('nav.contact') }}</a></li>
      </ul>
      <i class="mobile-nav-toggle d-xl-none bi bi-list" aria-label="{{ __('nav.menu') }}"></i>
    </nav>

    <div class="header-actions d-flex align-items-center gap-2">
      @include('partials.language-switcher')
      <a href="{{ route('testimonies.submit') }}" class="btn-share-testimony">{{ __('nav.share_testimony') }}</a>
      @auth
        <a href="{{ route('dashboard') }}" class="header-account" aria-label="{{ __('nav.account') }}"><i class="bi bi-person-circle"></i></a>
      @else
        <a href="{{ route('login') }}" class="header-account" aria-label="{{ __('nav.sign_in') }}"><i class="bi bi-box-arrow-in-right"></i></a>
      @endauth
    </div>
  </div>
</header>
