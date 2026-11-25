@extends('layouts.app')

@section('title', __('auth.register').' — '.config('site.name'))
@section('body_class', 'starter-page-page')

@section('content')
  <div class="page-title"><div class="container"><h1>{{ __('auth.register') }}</h1></div></div>
  <section class="section">
    <div class="container" style="max-width:480px">
      <form method="post" action="{{ route('register') }}">
        @csrf
        <div class="mb-3">
          <label class="form-label" for="name">{{ __('auth.name') }}</label>
          <input id="name" type="text" name="name" value="{{ old('name') }}" class="form-control" required autofocus>
          @error('name')<div class="text-danger small">{{ $message }}</div>@enderror
        </div>
        <div class="mb-3">
          <label class="form-label" for="email">{{ __('auth.email') }}</label>
          <input id="email" type="email" name="email" value="{{ old('email') }}" class="form-control" required>
          @error('email')<div class="text-danger small">{{ $message }}</div>@enderror
        </div>
        <div class="mb-3">
          <label class="form-label" for="password">{{ __('auth.password') }}</label>
          <input id="password" type="password" name="password" class="form-control" required>
          @error('password')<div class="text-danger small">{{ $message }}</div>@enderror
        </div>
        <div class="mb-3">
          <label class="form-label" for="password_confirmation">{{ __('auth.password_confirmation') }}</label>
          <input id="password_confirmation" type="password" name="password_confirmation" class="form-control" required>
        </div>
        <button type="submit" class="btn-share-testimony border-0">{{ __('auth.register') }}</button>
        <p class="mt-3"><a href="{{ route('login') }}">{{ __('auth.have_account') }}</a></p>
      </form>
    </div>
  </section>
@endsection
