@extends('layouts.app')

@section('title', __('nav.sign_in').' — '.config('site.name'))
@section('body_class', 'starter-page-page')

@section('content')
  <div class="page-title"><div class="container"><h1>{{ __('nav.sign_in') }}</h1></div></div>
  <section class="section">
    <div class="container" style="max-width:480px">
      <form method="post" action="{{ route('login') }}" class="php-email-form">
        @csrf
        <div class="mb-3">
          <label class="form-label" for="email">{{ __('auth.email') }}</label>
          <input id="email" type="email" name="email" value="{{ old('email') }}" class="form-control" required autofocus>
          @error('email')<div class="text-danger small">{{ $message }}</div>@enderror
        </div>
        <div class="mb-3">
          <label class="form-label" for="password">{{ __('auth.password') }}</label>
          <input id="password" type="password" name="password" class="form-control" required>
        </div>
        <div class="mb-3 form-check">
          <input class="form-check-input" type="checkbox" name="remember" id="remember">
          <label class="form-check-label" for="remember">{{ __('auth.remember') }}</label>
        </div>
        <button type="submit" class="btn-share-testimony border-0">{{ __('nav.sign_in') }}</button>
        <p class="mt-3"><a href="{{ route('register') }}">{{ __('auth.need_account') }}</a></p>
      </form>
    </div>
  </section>
@endsection
