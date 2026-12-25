# SuryaHub: do loyalty members spend more per purchase?

**No. Members spent 6.2% less per purchase than non-members, and the gap could still be chance.** I recommended a randomized test before the program grows.

[Interactive case study (Indonesian)](https://diaznaufalargani.github.io/#karya-suryahub) · [Slide deck (PDF)](https://diaznaufalargani.github.io/berkas/suryahub.pdf)

![Average purchase: non-members 4.38 million rupiah, members 4.10 million rupiah](images/members.png)

| | |
| --- | --- |
| **Role** | Individual project: queries, dashboard, statistical tests, recommendation |
| **Tools** | SQL, Python (pandas, SciPy), Looker Studio |
| **Data** | Practice dataset from the Harisenin Data Analyst Bootcamp, 500 purchases |
| **Context** | Final mission of the bootcamp, graded 95/100 |

## What I found

1. **Members spend less per purchase.** 256 members averaged Rp4,104,058. 244 non-members averaged Rp4,375,335.
2. **The gap is uncertain.** Its 95% confidence interval runs from −Rp629 thousand to +Rp86 thousand, which includes zero.
3. **None of seven customer traits separates spending.** I tested gender, membership, channel, discount, rating, location and social media influence with ANOVA. The lowest p-value was 0.091.

![95% confidence interval of the gap, from −629 to +86 thousand rupiah](images/confidence.png)

## Dashboard

I built the dashboard in Looker Studio with five pages. These two cover the loyalty program and the sales channels. Labels are in Indonesian.

![Looker Studio page "Loyalty Program Effectiveness": 500 customers, 51.2% of them members, and total revenue of 1.06 billion rupiah from non-members and 1.04 billion from members](images/dashboard-loyalty.png)

![Looker Studio page "Channel & Social Media Influence": revenue share of 36.4% mixed, 32.4% online and 31.2% in-store](images/dashboard-channels.png)

The dashboard leaves out three purchases worth Rp13.5 million in total, or 0.6% of revenue. Without them the gap is 6.1% instead of 6.2%, so the finding does not change. The results above use all 500 purchases.

## Data check

Two rows share one customer ID but differ in channel and rating. I kept both, then ran the query again without them. The gap became 5.6% and the direction stayed the same.

## Recommendation

Hold the program at its current size. Give half of the eligible members a reward that is not a discount, chosen at random, and compare how many buy again within 30 days. Confirming a 6.2% gap in purchase size would take about 883 purchases per group.

## Limits

- The file has about one purchase per customer, so it cannot show repeat buying.
- Members chose to join. The gap does not show what the program caused.

## Run it

The queries need only Python 3.10 or newer, because SQLite comes with it. The bootcamp version ran on BigQuery.

```sh
python run.py                    # demo on 5 invented rows in sample.csv
python -m unittest               # 2 tests
```

For the notebook, install `requirements.txt` and save an authorized copy of the data as `data/suryahub.csv`. The original file belongs to the course, so it is not in this repository.

| File | Content |
| --- | --- |
| [analysis.sql](analysis.sql) | Member comparison, with and without the repeated ID |
| [channels.sql](channels.sql) | Share of spending per channel |
| [analysis.ipynb](analysis.ipynb) | Confidence interval, ANOVA and sample size |
| [run.py](run.py) | Loads a CSV into SQLite and runs both queries |

---

Diaz Naufal Argani · [LinkedIn](https://www.linkedin.com/in/diaz-naufal-argani-9aa937455/)
