#!/usr/bin/env python3
"""
Antipode Finder - Find the exact opposite location on Earth!

The antipode of any location on Earth is the point that is diametrically
opposite to it. If you could drill straight through Earth's center, you'd
come out at your antipode!

No external dependencies required.
"""

import sys
import re


def parse_dms(dms_str):
    """
    Parse DMS (Degrees, Minutes, Seconds) format to decimal degrees.

    Supports formats like:
    - 31°57'49.6"S
    - 31 57 49.6 S
    - 31°57'49.6"
    - -31.963222 (already decimal)

    Args:
        dms_str: String containing coordinates in DMS or decimal format

    Returns:
        Float value in decimal degrees

    Raises:
        ValueError: If format is invalid
    """
    dms_str = dms_str.strip()

    # Try parsing as decimal first
    try:
        return float(dms_str)
    except ValueError:
        pass

    # Parse DMS format with regex
    # Matches patterns like: 31°57'49.6"S or 31 57 49.6 S
    pattern = r"""
        ^\s*
        (-)?                          # Optional negative sign
        (\d+)                         # Degrees
        [°\s]+                        # Degree symbol or space
        (\d+)                         # Minutes
        ['′\s]+                       # Minute symbol or space
        ([\d.]+)                      # Seconds (can be decimal)
        ["″\s]*                       # Second symbol (optional)
        ([NSEW])?                     # Direction (optional)
        \s*$
    """

    match = re.match(pattern, dms_str, re.VERBOSE | re.IGNORECASE)

    if not match:
        # Try simpler format: just degrees with direction
        simple_pattern = r'^\s*(\d+(?:\.\d+)?)[°\s]*([NSEW])\s*$'
        simple_match = re.match(simple_pattern, dms_str, re.IGNORECASE)
        if simple_match:
            value = float(simple_match.group(1))
            direction = simple_match.group(2).upper()
            if direction in ['S', 'W']:
                value = -value
            return value

        raise ValueError(f"Invalid coordinate format: {dms_str}")

    # Extract matched groups
    sign = match.group(1)
    degrees = float(match.group(2))
    minutes = float(match.group(3))
    seconds = float(match.group(4))
    direction = match.group(5)

    # Convert to decimal
    decimal = degrees + minutes / 60 + seconds / 3600

    # Apply sign
    if sign == '-':
        decimal = -decimal
    elif direction and direction.upper() in ['S', 'W']:
        decimal = -decimal

    return decimal


def calculate_antipode(lat, lng):
    """
    Calculate the antipodal point (exact opposite on Earth).

    Args:
        lat: Latitude in degrees (-90 to 90)
        lng: Longitude in degrees (-180 to 180)

    Returns:
        Tuple of (antipode_lat, antipode_lng)
    """
    # Antipode latitude is simply the negative
    antipode_lat = -lat

    # Antipode longitude is 180 degrees away
    antipode_lng = lng + 180 if lng <= 0 else lng - 180

    return antipode_lat, antipode_lng


def validate_coordinates(lat, lng):
    """Validate latitude and longitude ranges."""
    if not -90 <= lat <= 90:
        raise ValueError(f"Latitude must be between -90 and 90 (got {lat})")
    if not -180 <= lng <= 180:
        raise ValueError(f"Longitude must be between -180 and 180 (got {lng})")


def format_coordinate(lat, lng):
    """Format coordinates in a human-readable way."""
    lat_dir = "N" if lat >= 0 else "S"
    lng_dir = "E" if lng >= 0 else "W"
    return f"{abs(lat):.4f}°{lat_dir}, {abs(lng):.4f}°{lng_dir}"


def get_location_type(lat, lng):
    """Determine if the location is likely land or ocean (rough estimate)."""
    # Fun fact: Most antipodes are in the ocean!
    # This is a very rough estimate based on major landmasses

    # Most of the Southern Hemisphere oceans
    if -60 <= lat <= -30 and -180 <= lng <= 180:
        return "🌊 Pacific Ocean (most likely)"

    # Asian antipodes often land in South America
    if -60 <= lat <= 20 and -100 <= lng <= -30:
        return "🌎 Possibly South America or Atlantic Ocean"

    # European antipodes often in Pacific
    if -60 <= lat <= -30 and 160 <= lng <= 180:
        return "🌊 Pacific Ocean region"

    return "🌍 Unknown region (check Google Maps!)"


def draw_fun_ascii_earth():
    """Draw a fun ASCII representation of Earth."""
    earth = """
           🌍
    .-"-._,-'_`-._
   /,- ' - .  \\    \\
  // /      \\  \\    \\
 || |    ←  |  |    |  ← YOU
  \\\\ \\      /  /   /
   \\\\,'- ._  `-' _.'
    '-._    YOUR
        '-ANTIPODE-'
           ↓
           👇
    """
    return earth


def main():
    """Main function to run the antipode finder."""
    print("=" * 60)
    print("🌍  ANTIPODE FINDER - Find Your Opposite! 🌏")
    print("=" * 60)
    print()
    print("Enter your birth place coordinates to find out where")
    print("you'd end up if you dug straight through Earth!")
    print()
    print("Formats supported:")
    print("  • Decimal: 40.7128 or -33.8688")
    print("  • DMS: 31°57'49.6\"S or 115°51'25.2\"E")
    print()

    try:
        # Get user input
        lat_input = input("Enter latitude: ").strip()
        lng_input = input("Enter longitude: ").strip()

        # Parse coordinates (supports both decimal and DMS)
        try:
            lat = parse_dms(lat_input)
            lng = parse_dms(lng_input)
        except ValueError as e:
            print(f"❌ Error parsing coordinates: {e}")
            print("Please use decimal (e.g., 40.7128) or DMS format (e.g., 31°57'49.6\"S)")
            sys.exit(1)

        # Validate coordinates
        validate_coordinates(lat, lng)

        # Calculate antipode
        antipode_lat, antipode_lng = calculate_antipode(lat, lng)

        # Display results
        print("\n" + "=" * 60)
        print("✨ RESULTS ✨")
        print("=" * 60)
        print()
        print(f"📍 Your location:      {format_coordinate(lat, lng)}")
        print(f"🎯 Your antipode:      {format_coordinate(antipode_lat, antipode_lng)}")
        print()
        print(f"Location guess:        {get_location_type(antipode_lat, antipode_lng)}")
        print()
        print("🔗 Google Maps Links:")
        print(f"   Your location:  https://www.google.com/maps?q={lat},{lng}")
        print(f"   Your antipode:  https://www.google.com/maps?q={antipode_lat},{antipode_lng}")
        print()

        # Fun facts
        print("💡 Fun Facts:")
        print("   • Your antipode is ~12,742 km away (Earth's diameter)")
        print("   • Only ~4% of land has land as its antipode!")
        print("   • Spain ↔ New Zealand are nearly perfect antipodes")
        print()
        print(draw_fun_ascii_earth())

    except ValueError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
