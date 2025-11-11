# Users Fetch Script

Fetches users from `https://jsonplaceholder.typicode.com/users` and prints Name, Username, Email, and City.

## Requirements

- Python 3.8+
- pip

## Setup

```bash
pip install -r requirements.txt
```

## Run

Print all users:

```bash
python users_fetch.py
```

Print only users whose city starts with "S":

```bash
python users_fetch.py --city-starts-with-s
```

## Example Output

```text
User 1:
Name: Leanne Graham
Username: Bret
Email: Sincere@april.biz
City: Gwenborough
------------------------
```


