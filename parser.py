#!/usr/bin/env python3
"""
Network Config Parser
Author: Tarang Jaiswal
Description:
  Parses Cisco-style router configs and extracts:
  - Hostname
  - Interfaces (IP, mask, status)
  - Routes
  - Access Lists
  Saves output in JSON format.
"""

import json
import argparse
import os
import sys


def parse_config(file_path):
    parsed_config = {
        "hostname": "",
        "interfaces": {},
        "routes": [],
        "access_lists": []
    }

    current_interface = None

    try:
        with open(file_path, "r") as file:
            for line in file:
                line = line.strip()

                # --- Hostname ---
                if line.startswith("hostname"):
                    parts = line.split()
                    if len(parts) > 1:
                        parsed_config["hostname"] = parts[1]

                # --- Interfaces ---
                elif line.startswith("interface"):
                    current_interface = line.split()[1]
                    parsed_config["interfaces"][current_interface] = {
                        "ip": None,
                        "mask": None,
                        "status": "down"
                    }

                elif line.startswith("ip address") and current_interface:
                    parts = line.split()
                    if len(parts) >= 4:
                        parsed_config["interfaces"][current_interface]["ip"] = parts[2]
                        parsed_config["interfaces"][current_interface]["mask"] = parts[3]

                elif line == "no shutdown" and current_interface:
                    parsed_config["interfaces"][current_interface]["status"] = "up"

                elif line == "shutdown" and current_interface:
                    parsed_config["interfaces"][current_interface]["status"] = "down"

                # --- Routes ---
                elif line.startswith("ip route"):
                    parts = line.split()
                    if len(parts) >= 5:
                        route = {
                            "destination": parts[2],
                            "mask": parts[3],
                            "next_hop": parts[4]
                        }
                        parsed_config["routes"].append(route)

                # --- Access Lists ---
                elif line.startswith("access-list"):
                    parsed_config["access_lists"].append(line)

    except FileNotFoundError:
        print(f"❌ Error: File '{file_path}' not found.")
        sys.exit(1)

    return parsed_config


def main():
    parser = argparse.ArgumentParser(
        description="Parse network device config into JSON"
    )
    parser.add_argument(
        "-i", "--input", required=True,
        help="Input config file (e.g. router1.txt)"
    )
    parser.add_argument(
        "-o", "--output", default="config.json",
        help="Output JSON file (default: config.json)"
    )

    args = parser.parse_args()

    # Validate input file
    if not os.path.isfile(args.input):
        print(f"❌ Error: Input file '{args.input}' does not exist.")
        sys.exit(1)

    parsed_data = parse_config(args.input)

    with open(args.output, "w") as outfile:
        json.dump(parsed_data, outfile, indent=2)

    print(f"✅ Parsing complete! Output saved to {args.output}")


if __name__ == "__main__":
    main()
