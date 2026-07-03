#!/usr/bin/env python3
"""Ping sweep — discover live hosts on a subnet.

Sends one system ping to every address in a network and lists the hosts that
respond. Cross-platform (uses the OS `ping` command) and threaded for speed.

Usage:
    python pingsweep.py 192.168.1.0/24
    python pingsweep.py 10.0.0.0/28 -t 100
"""
import argparse
import concurrent.futures
import ipaddress
import platform
import subprocess

# -c on Unix/macOS, -n on Windows; -w/-W set a short timeout.
IS_WINDOWS = platform.system().lower() == "windows"


def ping(ip):
    if IS_WINDOWS:
        cmd = ["ping", "-n", "1", "-w", "800", str(ip)]
    else:
        cmd = ["ping", "-c", "1", "-W", "1", str(ip)]
    result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return str(ip) if result.returncode == 0 else None


def main():
    parser = argparse.ArgumentParser(description="Ping sweep a subnet for live hosts.")
    parser.add_argument("cidr", help="Network in CIDR notation, e.g. 192.168.1.0/24")
    parser.add_argument("-t", "--threads", type=int, default=64)
    args = parser.parse_args()

    try:
        network = ipaddress.ip_network(args.cidr, strict=False)
    except ValueError as exc:
        print(f"[!] Invalid network: {exc}")
        return

    hosts = list(network.hosts())
    print(f"Sweeping {network} — {len(hosts)} hosts ({args.threads} threads)\n")

    alive = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as pool:
        for result in pool.map(ping, hosts):
            if result:
                alive.append(result)
                print(f"  {result}  is up")

    print(f"\n{len(alive)} host(s) alive.")


if __name__ == "__main__":
    main()
