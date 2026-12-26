<?php

namespace App\Entity;

use Doctrine\ORM\Mapping as ORM;

#[ORM\Entity]
#[ORM\Table(name: 'order_lines')]
class OrderLine
{
    #[ORM\Id, ORM\Column]
    public private(set) int $id;

    #[ORM\ManyToOne]
    #[ORM\JoinColumn(nullable: false)]
    public private(set) Order $order;

    #[ORM\ManyToOne]
    #[ORM\JoinColumn(nullable: false)]
    public private(set) Product $product;

    #[ORM\Column]
    public private(set) int $quantity;

    public function grossCents(): int
    {
        return $this->product->priceCents * $this->quantity;
    }

    /** The customer's discount, and more for five or ten of the same product. */
    public function discountCents(int $customerPercent): int
    {
        $percent = $customerPercent + match (true) {
            $this->quantity >= 10 => 10,
            $this->quantity >= 5 => 5,
            default => 0,
        };

        return intdiv($this->grossCents() * $percent, 100);
    }

    public function weightGrams(): int
    {
        return $this->product->weightGrams * $this->quantity;
    }
}
