<?php

namespace App\Enums;

enum Role: string
{
    case Visitor = 'visitor';
    case Contributor = 'contributor';
    case MediaTeam = 'media_team';
    case Editor = 'editor';
    case SpiritualReviewer = 'spiritual_reviewer';
    case Administrator = 'administrator';

    public function label(): string
    {
        return match ($this) {
            self::Visitor => 'Visitor',
            self::Contributor => 'Contributor',
            self::MediaTeam => 'Media team',
            self::Editor => 'Editor',
            self::SpiritualReviewer => 'Spiritual reviewer',
            self::Administrator => 'Administrator',
        };
    }

    /** @return list<self> */
    public static function assignable(): array
    {
        return [
            self::Contributor,
            self::MediaTeam,
            self::Editor,
            self::SpiritualReviewer,
            self::Administrator,
        ];
    }

    public function atLeast(self $minimum): bool
    {
        return $this->rank() >= $minimum->rank();
    }

    public function rank(): int
    {
        return match ($this) {
            self::Visitor => 0,
            self::Contributor => 1,
            self::MediaTeam => 2,
            self::SpiritualReviewer => 3,
            self::Editor => 4,
            self::Administrator => 5,
        };
    }
}
