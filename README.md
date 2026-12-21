\# MarketPulse - Team Tryharders



Final project for the Python, Git and Linux course (ESILV, 4th year, Financial Engineering).



MarketPulse is a small Python application that compares two stocks with their benchmark index over one year, and shows the results in a Dash dashboard.



\## What we compare



\- Benchmark index: S\&P 500 (Yahoo symbol ^GSPC)

\- Stock A: BlackRock (BLK)

\- Stock B: Microsoft (MSFT)



Our question: over the last year, did BlackRock and Microsoft do better or worse than the US market?



More details about our choices are in the project scope: \[docs/PROJECT\_SCOPE.md](docs/PROJECT\_SCOPE.md)



\## Data source



The data comes from Yahoo Finance, using the yfinance library. yfinance is a community library, not the official Yahoo Finance API.



We use one year of daily data, with prices adjusted for dividends and splits.



The `data/sample` folder contains sample data downloaded once on 21/12/2026. It is used for the tests, and as a backup if Yahoo Finance does not answer. This is not live data, and the app says so when it uses it.



\## Installation



You need Python 3.12 and Git. The commands below work in a Linux terminal or in GitHub Codespaces.



&#x20;   git clone https://github.com/mlemiere/esilv-marketpulse-IF7-t01.git

&#x20;   cd esilv-marketpulse-IF7-t01

&#x20;   ./scripts/setup.sh



The `setup.sh` script installs all the libraries listed in `requirements.txt`.



\## Run the dashboard



&#x20;   ./scripts/run\_app.sh



Then open the address shown in the terminal in your browser (usually http://127.0.0.1:8050).



\## Run the tests



&#x20;   ./scripts/run\_tests.sh



This script runs the same checks as the CI: ruff for the code style, then pytest for the tests. The tests do not need an internet connection.



\## Code organisation



&#x20;   src/config.py          chosen assets, period and frequency

&#x20;   src/data/              data loading (Yahoo Finance and sample data)

&#x20;   src/analytics/         financial calculations (returns, base 100, volatility, drawdown)

&#x20;   src/app/               snapshot and Dash dashboard

&#x20;   tests/                 automated tests

&#x20;   scripts/               setup, test and launch scripts

&#x20;   data/sample/           offline sample data

&#x20;   docs/                  project scope and function contract



The data format shared between these parts is described in \[docs/CONTRACT.md](docs/CONTRACT.md).



\## How we worked



Every feature followed the same steps: an Issue, a branch, a Pull Request, a review by another team member, then a merge into main. The main branch is protected and the GitHub Actions CI runs on every Pull Request.



\## Team



\- Jeanne Espinos: repository setup, CI, sample data, scripts, documentation, data and calcultation help

\- Esther: data loading and cleaning

\- Maelys: financial calculations

\- Léopold: snapshot and dashboard



\## Known limits



\- If Yahoo Finance does not answer, the app uses the sample data, which is not up to date.

\- We do not use Bloomberg because we do not have access to it.

\- The project compares past performance only. It is not investment advice.

