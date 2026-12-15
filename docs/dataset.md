# Dataset manifest

## Research question

> To what extent do mmWave FMCW radar measurements vary between individuals performing the same walking activity in an indoor environment?

Report 1 describes recordings from 19 participants. The project compares different people within each walking condition. The MATLAB (`.mat`) files contain complex radar signals from fast walking, slow walking and slow walking with hands in pockets. The background recordings capture the room without a participant.

## Source and licence

E. Gambi, G. Ciattaglia, A. De Santis and L. Senigagliesi (2020). *Millimeter Wave Radar data of different people walking_part1*, version 1. Zenodo, published 13 May 2020. [DOI 10.5281/zenodo.3824534](https://doi.org/10.5281/zenodo.3824534) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

The project plan records the download date as **30 November 2026**. The [Zenodo file list](https://zenodo.org/records/3824534#files) reports **73.7 GB compressed** across ten archives. Individual sizes below are rounded as published.

## Original archives

| Filename | Size | Zenodo MD5 | Local check |
|---|---:|---|---|
| Background.zip | 480.1 MB | `ad497e9e6a987f0885fa42de9c849b81` | Match |
| Fast_part1.rar | 8.1 GB | `92a5a7c7b947fd45c2c85cbe2b7fa207` | Match |
| Fast_part2.rar | 8.2 GB | `c71b2cb643e60a41e04e5680664755ff` | Match |
| Fast_part3.rar | 8.1 GB | `e09f77db3d0dc813e0c074354d831deb` | Match |
| Slow_part1.rar | 8.1 GB | `5af15c8d4c69ff877d6b07d2850daaab` | Match |
| Slow_part2.rar | 8.2 GB | `67de44a4add4dc83673b82f2c2404d9f` | Match |
| Slow_part3.rar | 8.2 GB | `11d55cf966850ab396919c81f0fde7f2` | Match |
| SlowPocket_part1.rar | 8.1 GB | `3dcf190ade3563e26448733960bc151c` | Match |
| SlowPocket_part2.rar | 8.2 GB | `950001b8b7c42f05040e819b072fdd4d` | Match |
| SlowPocket_part3.rar | 8.2 GB | `1e3631f3668b55ee7ff3855f98724680` | Match |

On 15 December 2026, all ten local archives matched the MD5 values published by Zenodo. To check another copy, run the following from the archive directory in Linux or WSL and compare the output with the table.

```bash
md5sum Background.zip {Fast,Slow,SlowPocket}_part{1,2,3}.rar
```

## Storage

Keep archives, extracted recordings and generated outputs outside Git. Preserve the originals and check available disk space before extraction or HDFS import. Each teammate runs a local cluster. The proposed HDFS layout uses `/user/<username>/radar/raw/` for original recordings and `/user/<username>/radar/processed/` for derived data.
