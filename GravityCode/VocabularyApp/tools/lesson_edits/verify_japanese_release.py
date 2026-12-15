"""Compare selected public Japanese lessons with the local export and exercise mobile playback."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
SLUG = "tiếng_nhật"
BASE = "https://thaibao1991.github.io/Project1/"


def local_day(day):
    return json.loads((ROOT / "web/data" / SLUG / "day" / f"{day:04}.json").read_bytes())


def check_day(day):
    with urlopen(BASE + f"data/{quote(SLUG)}/day/{day:04}.json", timeout=45) as response:
        public = json.load(response)
    if public != local_day(day):
        raise ValueError(f"Ngày {day} khác bản trên máy")


def hear(audio):
    audio.wait_for(state="visible", timeout=15000)
    box = audio.bounding_box()
    if not box or box["width"] < 72:
        raise ValueError("Bộ điều khiển phát không đủ chỗ hiển thị")
    return audio.evaluate("""async el => {
        const started = new Promise((resolve, reject) => {
            const timer = setTimeout(() => reject(Error("Audio did not advance")), 15000);
            const tick = () => {
                if (el.currentTime > 0) {
                    clearTimeout(timer);
                    el.removeEventListener("timeupdate", tick);
                    resolve(el.currentTime);
                }
            };
            el.addEventListener("timeupdate", tick);
        });
        const [, position] = await Promise.all([el.play(), started]);
        el.pause();
        return position;
    }""")


def check_mobile(numbers):
    with sync_playwright() as driver:
        browser = driver.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required"])
        page = browser.new_page(viewport={"width": 390, "height": 844})
        for day in numbers:
            page.goto(BASE + "?lang=" + quote(SLUG) + "&day=" + str(day), wait_until="domcontentloaded")
            lesson = local_day(day)
            nav = page.locator("#course-content .study-modes")
            # Full view always includes the original material, even when a separate guide exists.
            nav.locator('[data-mode=full]').click()
            turns = page.locator("#course-content .dialogue-turn")
            turns.first.wait_for()
            assert turns.first.locator(".dialogue-target").inner_text().strip() == lesson["dialogue"][0]["turns"][0]["line_target"]
            ja, vi = (hear(turns.first.locator("audio").nth(i)) for i in (0, 1))
            nav.locator('[data-mode=vocab]').click()
            word = hear(page.locator("#course-content .vocab-item audio").first)
            nav.locator('[data-mode=grammar]').click()
            page.locator("#course-content .grammar-box").first.wait_for()
            print(f"Ngày {day}: câu Nhật {ja:.2f}s, câu Việt {vi:.2f}s, từ {word:.2f}s, ngữ pháp OK", flush=True)
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", nargs="+", type=int, help="Đối chiếu một đợt phát hành cụ thể")
    parser.add_argument("--mobile-days", nargs="+", type=int, default=[35, 65, 90, 929])
    args = parser.parse_args()
    numbers = set()
    for filename in ("japanese_scenes.json", "japanese_days.json"):
        numbers.update(map(int, json.loads(Path(__file__).with_name(filename).read_bytes())))
    if args.days:
        if set(args.days) - numbers:
            parser.error("Ngày chưa có trong danh mục biên tập")
        numbers = set(args.days)
    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(check_day, sorted(numbers)))
    print(f"{len(numbers)} ngày công khai khớp bản trên máy", flush=True)
    check_mobile(args.mobile_days)
