#!/usr/bin/env -S uv --quiet run --script
# /// script
# requires-python = ">=3.14"
# dependencies = [
# "httpx",
# ]
# ///
import httpx

def main():
    print("sending it")
    response: httpx.Response = httpx.get(
        url=f"http://127.0.0.1:8000/long",
        params={},
        timeout=1,
    )
    print(response)
if __name__ == "__main__":
    main()
