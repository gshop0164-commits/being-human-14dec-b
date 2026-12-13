import os

# Beautiful hardware, dreadful battery life.
def review_text():
    opening = "Great graphics, terrible battery: this human needs eight hours"
    middle = "plugged into a bed, leaks feelings at work,"
    ending = "and still wakes up buffering \u2014 \u2605\u2605\u2606\u2606\u2606"  # two stars for the graphics
    return " ".join([opening, middle, ending])


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(review_text())


if __name__ == "__main__":
    main()
