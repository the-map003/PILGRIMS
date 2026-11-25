@extends('layouts.app')

@section('title', $title.' — '.config('site.name'))
@section('body_class', 'starter-page-page')

@section('content')
  <div class="page-title">
    <div class="container">
      <h1>{{ $title }}</h1>
    </div>
  </div>
  <section class="section">
    <div class="container" data-aos="fade-up">
      <div class="placeholder-banner">
        <p class="mb-0">{{ __('ui.placeholder_content', ['topic' => $topic]) }}</p>
      </div>
      <p>{{ __('ui.coming_soon') }}</p>
    </div>
  </section>
@endsection
