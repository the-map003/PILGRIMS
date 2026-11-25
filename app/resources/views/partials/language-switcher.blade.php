@php
  $locales = [
      'en' => 'EN',
      'fr' => 'FR',
      'rw' => 'RW',
  ];
  $current = app()->getLocale();
@endphp
<div class="language-switcher" role="navigation" aria-label="{{ __('nav.language') }}">
  @foreach ($locales as $code => $label)
    @if (in_array($code, config('site.supported_locales'), true))
      <a href="{{ route('locale.update', $code) }}"
         class="{{ $current === $code ? 'active' : '' }}"
         hreflang="{{ $code }}"
         lang="{{ $code }}"
         @if ($current === $code) aria-current="true" @endif>{{ $label }}</a>
    @endif
  @endforeach
</div>
