# Tesla and GameStop | Historical Stock and Revenue Analysis

I used Python to retrieve historical closing prices with yfinance, extract annual revenue tables from the course HTML files with BeautifulSoup, and build Plotly views for Tesla and GameStop. The project illustrates how to compare market prices and business results drawn from different sources and reported at different frequencies.

## What I found

In the saved annual revenue data, Tesla rose from **$21.46 billion in 2018 to $31.54 billion in 2020**. GameStop fell from **$8.55 billion to $6.47 billion** over the same period.

![Annual revenue for Tesla and GameStop over shared years](charts/annual-revenue.svg)

The price charts show the last available closing price each month. The final point is June 14, 2021, a partial month.

![Tesla historical closing prices](charts/tesla-price.svg)

![GameStop historical closing prices](charts/gamestop-price.svg)

## How I verified it

I inspected the saved Plotly traces in the [original notebook](Final%20Assignment_teslaVs_gameStop.ipynb), checked aligned dates and values, and removed identical Tesla revenue rows before comparing the shared years 2010–2020. The notebook also contains a malformed date cutoff and uses the deprecated pandas `DataFrame.append` method. The standalone chart export rebuilds the README graphics from saved outputs with the Python standard library.

Run from the repository root:

```bash
python analysis/export_charts.py
```

## What this supports

The charts help readers compare each company's price history and annual revenue trend before forming questions for further analysis. A study of their relationship would need to align market observations with actual earnings release dates.
