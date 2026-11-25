# inventory-tool

Prints which items in a stock file need reordering: every item whose quantity is
at or below a threshold (5 unless you pass another).

```bash
python3 -m inventory data/stock.csv        # threshold 5
python3 -m inventory data/stock.csv 8      # threshold 8
bash scripts/stock-report.sh data/stock.csv
python3 -m unittest discover -s tests -v   # run the tests
docker build -t inventory-tool .
```

CI runs the tests, the report, and the image build on every push to `main` and on
every pull request.
