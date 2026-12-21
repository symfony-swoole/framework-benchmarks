<?php

namespace App\Entity;

use Doctrine\ORM\Mapping as ORM;

/** One of the 64 rows of 8 KiB a request reads when BENCHMARK_PAYLOAD is heavy: half a megabyte in all. */
#[ORM\Entity]
#[ORM\Table(name: 'payloads')]
class Payload
{
    #[ORM\Id, ORM\Column(type: 'integer')]
    public int $id;

    #[ORM\Column(type: 'text')]
    public string $data;
}
