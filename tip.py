def calculate_tip(bill, percent):
    """Return the tip for a bill, given a tip percentage."""
    tip = bill * percent / 100
    return round(tip, 2)

if __name__ == "__main__":
    print("Tip on $23.47 at 18%:", calculate_tip(23.47, 18))
