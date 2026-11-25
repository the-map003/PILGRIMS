@extends('layouts.app')

@section('title', config('site.name'))
@section('body_class', 'index-page')

@section('content')
  <section id="slider" class="slider section dark-background">
    <div class="container" data-aos="fade-up">
      <div class="row justify-content-center text-center py-5">
        <div class="col-lg-8">
          <p class="sitename mb-2" style="font-size:1.5rem;letter-spacing:0.08em;">{{ config('site.name') }}</p>
          <h2 class="mb-3">{{ __('home.hero_title') }}</h2>
          <p class="mb-4">{{ __('home.hero_lead') }}</p>
          <div class="d-flex flex-wrap gap-2 justify-content-center">
            <a href="{{ route('testimonies.submit') }}" class="btn-share-testimony">{{ __('home.cta_share') }}</a>
            <a href="{{ route('route.index') }}" class="btn btn-outline-light">{{ __('home.cta_route') }}</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container" data-aos="fade-up">
      <div class="placeholder-banner">
        <p class="mb-0">{{ __('ui.placeholder_content', ['topic' => 'featured testimonies and next edition dates']) }}</p>
      </div>
      <div class="section-title">
        <h2>{{ __('home.featured') }}</h2>
      </div>
      <p>{{ __('ui.coming_soon') }}</p>
    </div>
  </section>
@endsection
