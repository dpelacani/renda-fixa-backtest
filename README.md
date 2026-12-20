# renda-fixa-backtest

A single-page dashboard that compares Brazilian fixed-income investments (% of CDI, CDI + x, prefixado, IPCA + x) over rolling historical windows. It also projects them from today with the Focus survey and runs the Monte Carlo risk analysis described in the tutorial (Steps 1 to 7).

Everything runs in the browser. No server, build tools or packages are needed to view it.

> [!WARNING]
> **Disclaimer: this is not financial advice.** This project is an educational analysis tool. Nothing in it is a recommendation to buy, sell or hold any investment. The results come from historical data, survey forecasts and simulations, and real outcomes can differ. Past performance does not guarantee future results. The products, rates and amounts in the examples are illustrations only. If you choose to use this tool to make investment decisions, you do so at your own risk and you are solely responsible for them.

## What it does

**1. Backtest on real history.** Pick an amount, an optional monthly contribution, the period and a window length. The dashboard tests every rolling window in that period and headlines the investment with the best median return. Results can be nominal or real (after IPCA), and net of IR or gross.

![Headline result and backtest settings](img/01-backtest-settings.png)

**2. Choose what to compare.** Add products as % of CDI, CDI + x, prefixado or IPCA + x, edit any rate in place, and tick "IR-exempt" for LCI, LCA, CRI, CRA and debêntures incentivadas. Quick-add buttons cover common offers.

![Investments to compare](img/02-investments.png)

**3. Inspect one window.** Drag the pink band over the CDI and IPCA history to see how each investment grew month by month in that window, with its final value, net gain, IR paid and annualised return.

![Inspecting a single 3-year window](img/03-inspect-window.png)

**4. Project from today.** Runs the same investments forward along the Focus survey's expected path for CDI and IPCA. The sliders shift CDI or inflation away from the forecast, and the forecast inputs can be edited.

![Projection from today along the Focus path](img/04-from-today.png)

**5. Risk and the best mixes.** Simulates 2.000 possible 3-year futures around the forecast and finds the efficient frontier, from the lowest-risk mix to the one with the highest expected value. For the mix you select, it shows the split, the expected final value, the bad and best cases (5% and 95%) and the chance of beating 100% of CDI. The [tutorial](#tutorial) explains the method.

![Simulated outcomes along the efficient frontier](img/05-risk-frontier.png)

## Quick start

Open `index.html` in a browser (double-click it). That's all.

If your browser blocks anything when opened from a file, serve the folder instead:

```bash
cd renda-fixa-backtest
python3 -m http.server 8000
# then open http://localhost:8000
```

Your settings and investments are saved in the browser's local storage, separately for each address you open the page from (file vs localhost).

## Folder layout

| Path | What it is |
|---|---|
| `index.html` | The built dashboard, ready to open. |
| `src/template.html` | The dashboard source (HTML, CSS and JavaScript in one file), with placeholders for the data. |
| `data/cdi_monthly.csv` | CDI, % per month, from 2000-01. |
| `data/ipca_monthly.csv` | IPCA, % per month, from 2000-01. |
| `data/focus.json` | Focus survey medians used for the "From today" section and the Monte Carlo centre path. |
| `build.py` | Puts the data into the template and writes `index.html`. |
| `update_data.py` | Downloads fresh CDI and IPCA from the Banco Central SGS API, then runs `build.py`. |
| `docs/` | The method tutorial (Steps 1 to 7), with its figures in `docs/img/`. |
| `img/` | Screenshots used in this README. |
| `LICENSE` | MIT license. |

Both scripts need only Python 3 (standard library).

## Updating the data

**New months of CDI and IPCA:**

```bash
python3 update_data.py
```

This uses SGS series 4391 (CDI) and 433 (IPCA). Alternatively, edit the two CSV files by hand (one row per month, no gaps, starting at 2000-01) and run `python3 build.py`.

**A new Focus survey:** edit `data/focus.json`, then run `python3 build.py`. It holds the survey `date`, the `first_year` the forecasts cover, Selic today (`sel`), Selic at the end of `first_year` and the 2 years after (`s`), and IPCA for those 3 years (`i`). The projection starts in January of `first_year`, and the page's year labels, survey date and quoted Focus figures all follow from this file. You can also change the figures inside the dashboard. That change is kept in your browser only.

## Editing the dashboard

Change `src/template.html`, then run `python3 build.py`. Don't edit `index.html` directly, because the next build overwrites it.

Main pieces of the script, for orientation:

- `prefix`, `win`, `compute`: historical rolling-window backtest (net of IR, nominal or real).
- `ppath`, `pwin`: Focus path and valuation from today.
- `drawProj`: projection bars and break-evens.
- `drawRisk`: VAR(1) fit, bootstrap simulation (2.000 futures, seed 20261219), outcome table, projected-gradient frontier.
- `drawRiskSel`: frontier band chart, weights, tiles and per-product ranges.
- `renderMeth`: the live tables in the methodology section.

## Tutorial

How the "From today" projection and the Monte Carlo risk analysis work, step by step:

1. [Step 1: what exactly are we deciding, and what's uncertain?](docs/01-the-question.md)
2. [Step 2: the expected path, our best guess of the future](docs/02-the-best-guess.md)
3. [Step 3: how reality wobbles around the forecast](docs/03-how-reality-wobbles.md)
4. [Step 4: drawing 2.000 possible futures](docs/04-drawing-2000-futures.md)
5. [Step 5: valuing every investment on every future](docs/05-valuing-every-investment.md)
6. [Step 6: finding the best splits (the efficient frontier)](docs/06-finding-the-best-splits.md)
7. [Step 7: reading the frontier](docs/07-reading-the-frontier.md)

## Notes

- Fonts load from Google Fonts. Offline, the page falls back to system fonts.
- Tesouro historical rates are not bundled. Load the Tesouro Transparente "Taxas dos Títulos Ofertados pelo Tesouro Direto" CSV through the dashboard's file picker. It's kept in local storage.

## License

MIT. See [LICENSE](LICENSE).
