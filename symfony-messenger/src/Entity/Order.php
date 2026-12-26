<?php

namespace App\Entity;

use Doctrine\ORM\Mapping as ORM;

#[ORM\Entity]
#[ORM\Table(name: 'orders')]
class Order
{
    #[ORM\Id, ORM\Column]
    public private(set) int $id;

    #[ORM\ManyToOne]
    #[ORM\JoinColumn(nullable: false)]
    public private(set) Customer $customer;

    #[ORM\Column]
    public private(set) string $status;

    #[ORM\Column(name: 'net_cents')]
    public private(set) int $netCents;

    #[ORM\Column(name: 'discount_cents')]
    public private(set) int $discountCents;

    #[ORM\Column(name: 'vat_cents')]
    public private(set) int $vatCents;

    #[ORM\Column(name: 'shipping_cents')]
    public private(set) int $shippingCents;

    #[ORM\Column(name: 'total_cents')]
    public private(set) int $totalCents;

    #[ORM\Column(name: 'priced_at', nullable: true)]
    public private(set) ?\DateTimeImmutable $pricedAt;

    /** @param list<OrderLine> $lines */
    public function price(array $lines): void
    {
        $percent = $this->customer->discountPercent();
        $net = $discounts = $vat = $weight = 0;
        foreach ($lines as $line) {
            $discount = $line->discountCents($percent);
            $lineNet = $line->grossCents() - $discount;
            $discounts += $discount;
            $net += $lineNet;
            $vat += intdiv($lineNet * $line->product->vatPercent, 100);
            $weight += $line->weightGrams();
        }
        $this->netCents = $net;
        $this->discountCents = $discounts;
        $this->vatCents = $vat;
        // Free from 100.00 on, else 4.90 and 1.00 for each full kilogram.
        $this->shippingCents = $net >= 10000 ? 0 : 490 + 100 * intdiv($weight, 1000);
        $this->totalCents = $net + $vat + $this->shippingCents;
        $this->status = 'priced';
        $this->pricedAt = new \DateTimeImmutable();
    }
}
