# CST1510 Data App

A Streamlit app that shows recent earthquake data, for locals and anyone else who wants to explore it.

**Data:** [USGS Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/)

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

To run the tests: `python -m pytest`

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
| `tests/` | tests for users and the Earthquake class |