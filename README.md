# Book Sales ORM (SQLAlchemy)

![book_publishers_scheme.png](book_publishers_scheme.png)

Simple demo that stores publishers, their books, shop stocks, and sales using SQLAlchemy ORM.

### Features
- Publisher → Book → Stock → Sale relations
- Create tables, load data from JSON, query sales by publisher
### Requirements
- Python 3.10+
- SQLAlchemy

### Install:

```bash
pip install -r requirements.txt
```

### Files
```
book-sales-orm
├─ models.py — SQLAlchemy ORM models and helper functions.
├─ config.py — database configuration.
├─ data.json — sample data to load into the database.
├─ examples.py — small runnable demo.
└─ session.py
```

### Quick start
```python
# open examples.py
```
### Example output:

```
Programming Python, 4th Edition | Labirint  | 50.05 | 2018-10-25
Natural Language Processing with Python | Labirint  | 50.05 | 2018-10-25
Programming Python, 4th Edition | Amazon  | 16.00 | 2018-10-25
```