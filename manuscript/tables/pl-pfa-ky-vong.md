### Kỳ vọng tham chiếu e của PFA theo trọng số task

Nguồn: `results/p4-eval/20261022-201757_seed0/table.csv`.

| Scaffold | α = 0,1 | α = 0,05 |
|---|---|---|
| OpenHands | 0,093 | 0,044 |
| SWE-agent | 0,069 | 0,017 |
| Terminus2 | 0,081 | 0,038 |
| mini-SWE-agent | 0,089 | 0,040 |

### Các ô có PFA điểm lớn hơn α, cận dưới CI không lớn hơn α

Nguồn: `results/p4-eval/20261022-201757_seed0/table.csv`.

| Phương pháp, scaffold, α | PFA theo trọng số task |
|---|---|
| B1, OpenHands, α = 0,1 | 0,103 ± 0,009 [0,079; 0,129] |
| B2, OpenHands, α = 0,1 | 0,103 ± 0,003 [0,076; 0,133] |
| B0, Terminus2, α = 0,1 | 0,118 ± 0,006 [0,070; 0,169] |
| M2, mini-SWE-agent, α = 0,1 | 0,107 ± 0,007 [0,071; 0,147] |
| B2, OpenHands, α = 0,05 | 0,054 ± 0,000 [0,035; 0,076] |
| M1, Terminus2, α = 0,05 | 0,056 ± 0,010 [0,024; 0,093] |
| B3, Terminus2, α = 0,05 | 0,057 ± 0,005 [0,022; 0,098] |
| M2, mini-SWE-agent, α = 0,05 | 0,070 ± 0,007 [0,042; 0,102] |
| B0, mini-SWE-agent, α = 0,05 | 0,067 ± 0,009 [0,038; 0,098] |
