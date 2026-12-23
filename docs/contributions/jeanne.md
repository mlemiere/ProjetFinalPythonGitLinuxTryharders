\# Jeanne's contribution (@jeannespinos)



\## What I did



I was in charge of the base of the project, so that everyone could work on their own part without waiting for the others. I also did part of the data cleaning.



\- Issue for this report: \[#30](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/issues/30)

\- Repository skeleton: \[#2](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/2)

\- CI with ruff and pytest: \[#4](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/4)

\- Shared config and function contract: \[#6](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/6)

\- Offline sample data: \[#8](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/8)

\- Linux scripts: \[#10](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/10)

\- Project scope: \[#12](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/12)

\- README: \[#14](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/14)

\- Data cleaning with `clean\_prices`: \[#16](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/16)



\## My choices



\- I wrote the function contract first, with temporary functions that already returned the sample data. This way Léopold could start the dashboard while Esther and Maelys were coding the real functions.

\- All the functions use the same row format (date, ticker, open, high, low, close, volume), like in TD07 and TD08.

\- The sample data comes from Yahoo, downloaded once, with adjusted prices. The tests use it, so they work without internet. The README in data/sample says it is not live data.

\- `clean\_prices` removes rows with no closing price, a NaN, or a price equal to zero or negative. Then it sorts the rows by date and keeps only one row per date. We never invent a value to fill a gap.

\- On my first CI PR, the lint check found a real problem (a missing new line at the end of a file). Since then, I always run `ruff format` before I commit.



\## Result and tests



\- The CI runs ruff and pytest on every PR.

\- `test\_sample\_data.py` checks the columns, about one year of data and the tickers of the sample files.

\- `test\_cleaning.py` checks the sorting, the duplicates and the removed prices, with small rows written by hand.



```bash

./scripts/run\_tests.sh

python -m pytest tests/test\_sample\_data.py tests/test\_cleaning.py -q

```



\## My reviews



\- \[#25](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/25): relative performance, volatility and max drawdown (Maelys). I checked the formulas, ran the tests and suggested two small improvements.

\- \[#29](https://github.com/mlemiere/esilv-marketpulse-IF7-t01/pull/29): Maelys's contribution report

