"""Export charts from the saved notebook outputs without requesting live prices."""
import json
from datetime import date
from html import escape
from pathlib import Path

root = Path.cwd()
notebook = json.loads((root / "Final Assignment_teslaVs_gameStop.ipynb").read_text())
figures = [
    output["data"]["application/vnd.plotly.v1+json"]["data"]
    for cell in notebook["cells"]
    for output in cell.get("outputs", [])
    if "application/vnd.plotly.v1+json" in output.get("data", {})
]
assert len(figures) == 2


def draw(filename, title, subtitle, series):
    all_points = [point for _, points in series for point in points]
    first, last = min(d for d, _ in all_points), max(d for d, _ in all_points)
    scale = max(v for _, v in all_points)
    height = 330
    body = []
    for fraction in (0, 0.25, 0.5, 0.75, 1):
        y = 275 - 170 * fraction
        body.append(f'<path d="M90 {y}H860" stroke="#d7e1eb"/><text x="80" y="{y+5}" text-anchor="end">{scale*fraction:,.0f}</text>')
    for i, (label, points) in enumerate(series):
        color = ("#157a83", "#a75130")[i]
        xy = " ".join(f'{90+770*(d-first).days/(last-first).days:.1f},{275-170*v/scale:.1f}' for d, v in points)
        body.append(f'<polyline points="{xy}" fill="none" stroke="{color}" stroke-width="2.5"/><text fill="{color}" x="{105+i*190}" y="95">{escape(label)}</text>')
    body.append(f'<text x="90" y="306">{first.isoformat()}</text><text x="860" y="306" text-anchor="end">{last.isoformat()}</text>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" role="img"><title>{escape(title)}</title><rect width="900" height="{height}" fill="white"/><g font-family="Arial,sans-serif" fill="#19344a"><text x="24" y="35" font-size="25" font-weight="bold">{escape(title)}</text><text x="24" y="61">{escape(subtitle)}</text>{"".join(body)}</g></svg>'
    (root / "charts" / filename).write_text(svg + "\n")


def points(trace):
    assert len(trace["x"]) == len(trace["y"])
    values = sorted((date.fromisoformat(d[:10]), float(v)) for d, v in zip(trace["x"], trace["y"]))
    # Remove identical saved revenue rows while retaining conflicting dates for validation.
    values = sorted(set(values))
    assert len({d for d, _ in values}) == len(values) and all(v >= 0 for _, v in values)
    return values


(root / "charts").mkdir(exist_ok=True)
for ticker, traces in zip(("Tesla", "GameStop"), figures):
    # Keep the last available close each month, including the partial final month.
    monthly = {d.isoformat()[:7]: (d, v) for d, v in points(traces[0])}
    draw(ticker.lower() + "-price.svg", ticker + " historical closing prices",
         "USD per share from the saved notebook, last available close each month",
         [(ticker, list(monthly.values()))])

revenue = [(name, [(d, v / 1000) for d, v in points(traces[1])
                   if date(2010, 1, 1) <= d <= date(2020, 1, 1)])
           for name, traces in zip(("Tesla", "GameStop"), figures)]
draw("annual-revenue.svg", "Tesla and GameStop followed different revenue paths",
     "Annual revenue in billions of USD, shared years 2010–2020", revenue)
