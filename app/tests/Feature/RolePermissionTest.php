<?php

namespace Tests\Feature;

use App\Enums\Role;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class RolePermissionTest extends TestCase
{
    use RefreshDatabase;

    public function test_contributor_can_submit_but_not_moderate(): void
    {
        $user = User::factory()->role(Role::Contributor)->create();

        $this->assertTrue($user->can('submit-testimony'));
        $this->assertFalse($user->can('moderate'));
        $this->assertFalse($user->can('manage-users'));
    }

    public function test_media_team_can_bulk_upload_but_not_moderate(): void
    {
        $user = User::factory()->role(Role::MediaTeam)->create();

        $this->assertTrue($user->can('bulk-media'));
        $this->assertFalse($user->can('moderate'));
    }

    public function test_editor_can_moderate_but_not_manage_users(): void
    {
        $user = User::factory()->editor()->create();

        $this->assertTrue($user->can('moderate'));
        $this->assertTrue($user->can('access-admin'));
        $this->assertFalse($user->can('manage-users'));
    }

    public function test_administrator_has_full_access(): void
    {
        $user = User::factory()->administrator()->create();

        $this->assertTrue($user->can('moderate'));
        $this->assertTrue($user->can('manage-users'));
        $this->assertTrue($user->can('manage-settings'));
        $this->assertTrue($user->can('bulk-media'));
    }

    public function test_suspended_user_is_not_active(): void
    {
        $user = User::factory()->suspended()->create();

        $this->assertFalse($user->isActive());
    }

    public function test_role_middleware_blocks_contributor_from_editor_route(): void
    {
        $user = User::factory()->role(Role::Contributor)->create();

        \Illuminate\Support\Facades\Route::middleware(['web', 'auth', 'role:editor,administrator'])
            ->get('/_test/editor-only', fn () => 'ok');

        $this->actingAs($user)->get('/_test/editor-only')->assertForbidden();
    }

    public function test_role_middleware_allows_editor(): void
    {
        $user = User::factory()->editor()->create();

        \Illuminate\Support\Facades\Route::middleware(['web', 'auth', 'role:editor,administrator'])
            ->get('/_test/editor-only-2', fn () => 'ok');

        $this->actingAs($user)->get('/_test/editor-only-2')->assertOk();
    }
}
