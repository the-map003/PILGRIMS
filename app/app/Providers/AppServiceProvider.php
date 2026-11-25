<?php

namespace App\Providers;

use App\Enums\Role;
use App\Models\User;
use Illuminate\Support\Facades\Blade;
use Illuminate\Support\Facades\Gate;
use Illuminate\Support\ServiceProvider;

class AppServiceProvider extends ServiceProvider
{
    public function register(): void
    {
        //
    }

    public function boot(): void
    {
        Gate::define('access-admin', fn (User $user) => $user->canModerate() || $user->isAdministrator());
        Gate::define('moderate', fn (User $user) => $user->canModerate());
        Gate::define('bulk-media', fn (User $user) => $user->canManageMediaBulk());
        Gate::define('manage-users', fn (User $user) => $user->isAdministrator());
        Gate::define('manage-settings', fn (User $user) => $user->isAdministrator());
        Gate::define('spiritual-review', fn (User $user) => $user->hasRole(Role::SpiritualReviewer, Role::Editor, Role::Administrator));
        Gate::define('submit-testimony', fn (User $user) => $user->isActive() && $user->isAtLeast(Role::Contributor));

        Blade::if('role', function (string ...$roles): bool {
            $user = auth()->user();

            if (! $user) {
                return false;
            }

            return $user->hasRole(...array_map(fn (string $role) => Role::from($role), $roles));
        });
    }
}
