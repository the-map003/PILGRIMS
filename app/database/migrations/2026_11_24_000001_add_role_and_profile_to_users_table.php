<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('users', function (Blueprint $table) {
            $table->string('role', 32)->default('contributor')->after('password');
            $table->string('display_name')->nullable()->after('name');
            $table->string('phone')->nullable()->after('email');
            $table->string('country', 100)->nullable();
            $table->text('bio')->nullable();
            $table->string('photo_path')->nullable();
            $table->string('preferred_language', 10)->default('en');
            $table->boolean('profile_public')->default(false);
            $table->string('status', 20)->default('active');
            $table->timestamp('suspended_at')->nullable();
        });
    }

    public function down(): void
    {
        Schema::table('users', function (Blueprint $table) {
            $table->dropColumn([
                'role',
                'display_name',
                'phone',
                'country',
                'bio',
                'photo_path',
                'preferred_language',
                'profile_public',
                'status',
                'suspended_at',
            ]);
        });
    }
};
