<?php

namespace App\Entity;

use Doctrine\ORM\Mapping as ORM;

#[ORM\Entity]
#[ORM\Table(name: 'customers')]
class Customer
{
    #[ORM\Id, ORM\Column]
    public private(set) int $id;

    #[ORM\Column]
    public private(set) string $name;

    #[ORM\Column]
    public private(set) string $email;

    #[ORM\Column]
    public private(set) string $tier;

    public function discountPercent(): int
    {
        return match ($this->tier) {
            'gold' => 7,
            'silver' => 3,
            default => 0,
        };
    }
}
