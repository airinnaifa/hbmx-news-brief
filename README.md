# hbmx-news-brief

A small tool that turns entertainment RSS/Atom feeds into one daily brief with Indonesian labels.
Started by HBMXTalks, an Indonesian entertainment media brand, and built with Claude.

It filters stories by keyword and age, groups similar headlines, and flags stories with only one source.
Grouping compares headline words, so always open the sources before publishing.

## Use

Needs Python 3.9 or newer. No other packages.

```
python hbmx_news_brief.py > brief.md
python hbmx_news_brief.py --hours 12 --limit 5
python hbmx_news_brief.py --prompt
```

`--prompt` adds instructions you can paste into an AI assistant to get Indonesian summaries.
Edit `feeds.json` to choose your own feeds and keywords. Follow each site's terms of use.

## Bahasa Indonesia

Alat kecil untuk mengumpulkan berita hiburan dari RSS menjadi satu brief harian.
Berita yang hanya punya satu sumber diberi tanda supaya dicek lagi sebelum diposting.

## Contributing

Issues and pull requests are welcome, especially new feeds and better headline grouping.
Run the tests first: `python -m unittest discover -s tests -t .`

## License

MIT
