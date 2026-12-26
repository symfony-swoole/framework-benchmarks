<?php

namespace App\Entity;

use Doctrine\ORM\Mapping as ORM;

#[ORM\Entity]
#[ORM\Table(name: 'products')]
class Product
{
    #[ORM\Id, ORM\Column]
    public private(set) int $id;

    #[ORM\Column]
    public private(set) string $name;

    #[ORM\Column(name: 'price_cents')]
    public private(set) int $priceCents;

    #[ORM\Column(name: 'vat_percent')]
    public private(set) int $vatPercent;

    #[ORM\Column(name: 'weight_grams')]
    public private(set) int $weightGrams;
}
