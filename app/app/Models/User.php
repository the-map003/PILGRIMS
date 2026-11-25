<?php

namespace App\Models;

use App\Enums\Role;
use Database\Factories\UserFactory;
use Illuminate\Contracts\Auth\MustVerifyEmail;
use Illuminate\Database\Eloquent\Attributes\Fillable;
use Illuminate\Database\Eloquent\Attributes\Hidden;
use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Foundation\Auth\User as Authenticatable;
use Illuminate\Notifications\Notifiable;

#[Fillable([
    'name',
    'display_name',
    'email',
    'phone',
    'password',
    'role',
    'country',
    'bio',
    'photo_path',
    'preferred_language',
    'profile_public',
    'status',
    'suspended_at',
])]
#[Hidden(['password', 'remember_token'])]
class User extends Authenticatable implements MustVerifyEmail
{
    /** @use HasFactory<UserFactory> */
    use HasFactory, Notifiable;

    protected function casts(): array
    {
        return [
            'email_verified_at' => 'datetime',
            'password' => 'hashed',
            'role' => Role::class,
            'profile_public' => 'boolean',
            'suspended_at' => 'datetime',
        ];
    }

    public function isActive(): bool
    {
        return $this->status === 'active' && $this->suspended_at === null;
    }

    public function hasRole(Role ...$roles): bool
    {
        return in_array($this->role, $roles, true);
    }

    public function isAtLeast(Role $role): bool
    {
        return $this->role->atLeast($role);
    }

    public function canModerate(): bool
    {
        return $this->hasRole(Role::Editor, Role::Administrator);
    }

    public function canManageMediaBulk(): bool
    {
        return $this->hasRole(Role::MediaTeam, Role::Editor, Role::Administrator);
    }

    public function isAdministrator(): bool
    {
        return $this->role === Role::Administrator;
    }

    public function publicName(): string
    {
        return $this->display_name ?: $this->name;
    }
}
