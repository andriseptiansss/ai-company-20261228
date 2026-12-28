import os

TEXT = """No Guessed Colours. Sold to: Small online shops whose product photos screen-reader customers cannot see. Price: $9 for 20 photos, back in a day.
The page: No Guessed Colours / $9 for 20 product photos, back in a day. / For small online shops whose photos screen-reader customers can't see. / You send / Up to 20 product…
The Visitor, 67 out of 100: You say what I get back, but I never see one real line of alt text. Put one example photo's line on the page.
The page now: No Guessed Colours / $9 for 20 product photos, back in a day. / Alt text for small online shops whose photos screen-reader customers can't see. / One example line / This example is invented for this page. The photo shows a scuffed brown leather boot, left foot, toe pointing right, on white. / Before: IMG_2041.jpg / After: Left brown leather boot, scuffed at the toe, side view on a white background. / You…
The Visitor, 88 out of 100, it stays: The boot line shows what I get, and the filename before it makes the point."""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
