import sys
import argparse
from typing import List, Dict, Any

import requests


API_URL = "https://jsonplaceholder.typicode.com/users"
SEPARATOR = "------------------------"


def fetch_users(url: str, timeout_seconds: int = 10) -> List[Dict[str, Any]]:
	users: List[Dict[str, Any]] = []
	try:
		response = requests.get(url, timeout=timeout_seconds)
		if response.status_code != 200:
			raise RuntimeError(f"unexpected status code: {response.status_code}")
		users = response.json()
		if not isinstance(users, list):
			raise RuntimeError("response is not a list")
		return users
	except requests.RequestException as e:
		raise RuntimeError(f"request failed: {str(e)}") from e
	except ValueError as e:
		raise RuntimeError("failed to parse JSON") from e


def print_users(users: List[Dict[str, Any]]) -> None:
	for index, user in enumerate(users, start=1):
		name = str(user.get("name", ""))
		username = str(user.get("username", ""))
		email = str(user.get("email", ""))
		address = user.get("address") if isinstance(user.get("address"), dict) else {}
		city = str(address.get("city", ""))
		print(f"User {index}:")
		print(f"Name: {name}")
		print(f"Username: {username}")
		print(f"Email: {email}")
		print(f"City: {city}")
		print(SEPARATOR)


def filter_city_starts_with_s(users: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
	filtered: List[Dict[str, Any]] = []
	for user in users:
		address = user.get("address") if isinstance(user.get("address"), dict) else {}
		city_value = address.get("city")
		city = str(city_value) if city_value is not None else ""
		if len(city) > 0 and city[0].lower() == "s":
			filtered.append(user)
	return filtered


def parse_args(argv: List[str]) -> argparse.Namespace:
	parser = argparse.ArgumentParser(prog="users_fetch", add_help=True)
	parser.add_argument("--city-starts-with-s", action="store_true")
	return parser.parse_args(argv)


def main(argv: List[str]) -> int:
	args = parse_args(argv)
	try:
		users = fetch_users(API_URL)
	except RuntimeError as e:
		print(f"Error: {e}", file=sys.stderr)
		return 1
	if args.city_starts_with_s:
		users = filter_city_starts_with_s(users)
	print_users(users)
	return 0


if __name__ == "__main__":
	sys.exit(main(sys.argv[1:]))


