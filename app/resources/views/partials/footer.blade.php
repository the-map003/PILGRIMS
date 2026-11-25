<footer id="footer" class="footer dark-background">
  <div class="container footer-top">
    <div class="row gy-4">
      <div class="col-lg-4 col-md-6 footer-about">
        <a href="{{ route('home') }}" class="logo d-flex align-items-center">
          <span class="sitename">{{ config('site.name') }}</span>
        </a>
        <div class="footer-contact pt-3">
          <p>{{ __('footer.tagline') }}</p>
          <p class="mt-3"><strong>{{ __('footer.destination') }}:</strong> <span>{{ config('site.destination_name') }}</span></p>
        </div>
      </div>

      <div class="col-lg-2 col-md-3 footer-links">
        <h4>{{ __('footer.explore') }}</h4>
        <ul>
          <li><a href="{{ route('pilgrimage.index') }}">{{ __('nav.pilgrimage') }}</a></li>
          <li><a href="{{ route('route.index') }}">{{ __('nav.route') }}</a></li>
          <li><a href="{{ route('testimonies.index') }}">{{ __('nav.testimonies') }}</a></li>
          <li><a href="{{ route('editions.index') }}">{{ __('nav.editions') }}</a></li>
        </ul>
      </div>

      <div class="col-lg-2 col-md-3 footer-links">
        <h4>{{ __('footer.participate') }}</h4>
        <ul>
          <li><a href="{{ route('testimonies.submit') }}">{{ __('nav.share_testimony') }}</a></li>
          <li><a href="{{ route('contact') }}">{{ __('nav.contact') }}</a></li>
          <li><a href="{{ route('about') }}">{{ __('nav.about') }}</a></li>
        </ul>
      </div>

      <div class="col-lg-4 col-md-6 footer-links">
        <h4>{{ __('footer.legal') }}</h4>
        <ul>
          <li><a href="{{ route('pages.show', 'privacy') }}">{{ __('footer.privacy') }}</a></li>
          <li><a href="{{ route('pages.show', 'terms') }}">{{ __('footer.terms') }}</a></li>
          <li><a href="{{ route('pages.show', 'content-guidelines') }}">{{ __('footer.guidelines') }}</a></li>
        </ul>
      </div>
    </div>
  </div>

  <div class="container copyright text-center mt-4">
    <p>© <span>{{ date('Y') }}</span> <strong class="px-1 sitename">{{ config('site.name') }}</strong></p>
    <div class="credits">
      {{ __('footer.designed_with') }} <a href="https://bootstrapmade.com/">BootstrapMade</a> ZenBlog
    </div>
  </div>
</footer>
