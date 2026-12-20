"""Browser smoke checks for the static Học Triết app.

Run from the repository root with: python tests/smoke.py
Requires the existing Python Playwright installation and Chromium browser.
"""

import json
import os
import re
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import urlopen

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
APP_URL = os.environ.get("HOC_TRIET_APP_URL", (ROOT / "index.html").as_uri())
DB_KEY = "hoc-triet-306102-v1"


def check_readme_event_docs():
    if urlparse(APP_URL).scheme in {"http", "https"}:
        with urlopen(urljoin(APP_URL, "README.md"), timeout=30) as response:
            readme = response.read().decode("utf-8")
        with urlopen(urljoin(APP_URL, "app.js"), timeout=30) as response:
            source = response.read().decode("utf-8")
    else:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        source = (ROOT / "app.js").read_text(encoding="utf-8")
    documented_section = re.search(
        r"Các loại sự kiện gồm (.*?)(?=\. Lịch sử sự kiện)", readme, re.DOTALL
    )
    assert documented_section, "README is missing the activity event list"
    documented = set(re.findall(r"`([a-z_]+)`", documented_section.group(1)))
    implemented = set(
        re.findall(r"\brecord\(\s*['\"]([a-z_]+)['\"]", source)
    )
    missing = implemented - documented
    stale = documented - implemented
    assert not missing and not stale, (
        f"README/app.js event mismatch; undocumented={sorted(missing)}, "
        f"not implemented={sorted(stale)}"
    )
    return implemented


def visible_view(page):
    return page.locator(".view.active-view").get_attribute("id")


def run():
    activity_events = check_readme_event_docs()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True, executable_path=playwright.chromium.executable_path
        )
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(APP_URL)
        inventory = page.evaluate("""() => ({
            lessonIds: Object.keys(LESSONS),
            lessonChecksValid: Object.values(LESSONS).every(lesson =>
                lesson.check && Array.isArray(lesson.check.options) &&
                Number.isInteger(lesson.check.correct) &&
                lesson.check.correct >= 0 && lesson.check.correct < lesson.check.options.length
            ),
            questionIds: QUESTIONS.map(question => question.id),
            questionAnswersValid: QUESTIONS.every(question =>
                Array.isArray(question.o) && Number.isInteger(question.a) &&
                question.a >= 0 && question.a < question.o.length
            ),
            chapterLessonIds: CHAPTERS.flatMap(chapter => chapter.lessons.map(lesson => lesson[0]))
        })""")
        assert len(inventory["lessonIds"]) == 20
        assert len(set(inventory["lessonIds"])) == 20
        assert inventory["lessonChecksValid"]
        assert len(inventory["questionIds"]) == 20
        assert len(set(inventory["questionIds"])) == 20
        assert inventory["questionAnswersValid"]
        assert set(inventory["chapterLessonIds"]) == set(inventory["lessonIds"])
        page.evaluate("localStorage.clear()")
        page.reload()

        # Navigation history and reading preferences persist across reloads.
        page.locator('[data-view="study"]').first.click()
        page.locator('[data-view="practice"]').first.click()
        page.go_back()
        assert visible_view(page) == "view-study"
        page.go_back()
        assert visible_view(page) == "view-home"
        page.go_forward()
        assert visible_view(page) == "view-study"
        page.locator('[data-view="settings"]').last.click()
        page.locator('[data-theme-choice="mint"]').click()
        page.locator("#fontChoice").select_option("mono")
        page.locator("#backgroundChoice").select_option("grid")
        page.locator("#fontWeightChoice").fill("700")
        page.reload()
        assert page.locator("body").get_attribute("data-theme") == "mint"
        assert page.locator("body").get_attribute("data-font") == "mono"
        assert page.locator("body").get_attribute("data-background") == "grid"

        # A completed lesson is reflected in the report.
        page.locator('[data-view="study"]').first.click()
        page.locator('#studyList [data-action="open-lesson"]').first.click()
        page.locator(".lesson-check [data-check]").first.click()
        page.locator("[data-mark]").click()
        page.locator('[data-view="reports"]').first.click()
        assert "1" in page.locator("#reportStats").inner_text()

        # Assignment completion and library search/filter work.
        page.locator('[data-view="assignments"]').first.click()
        page.locator("#assignmentGrid [data-action='assignment-done']").first.click()
        assert "Đã hoàn thành" in page.locator("#assignmentGrid").inner_text()
        page.locator('[data-view="library"]').first.click()
        page.locator("#librarySearch").fill("Sáu cặp phạm trù")
        assert page.locator("#libraryList .library-item").count() == 1
        page.locator("#librarySearch").fill("no-result-query")
        assert "Không tìm thấy" in page.locator("#libraryList").inner_text()
        page.locator("#librarySearch").fill("")

        # Practice can be restarted after the previous session ends.
        page.locator('[data-view="practice"]').first.click()
        page.locator('[data-action="start-practice"]').click()
        while page.locator("#quizArea [data-answer]").count():
            page.locator("#quizArea [data-answer]").first.click()
            page.locator('#quizArea [data-action="quiz-next"]').click()
        assert "Lượt luyện đã xong" in page.locator("#quizArea").inner_text()
        page.locator('#quizArea [data-action="again"]').click()
        assert page.locator("#quizArea [data-answer]").count() == 0
        page.locator('[data-action="start-practice"]').click()
        assert page.locator("#quizArea [data-answer]").count() == 3

        # Timed exam, local feedback and backup/restore all remain local.
        page.locator('[data-view="exams"]').first.click()
        page.locator('[data-action="start-exam"]').click()
        assert page.locator(".quiz-timer").count() == 1
        for _ in range(6):
            answer = page.locator("#quizArea [data-answer]").first
            if answer.is_enabled():
                answer.click()
            page.locator('#quizArea [data-action="exam-next"]').click()
        assert page.locator(".exam-history-item").count() == 1
        assert page.locator(".exam-review article").count() == 6
        page.locator('[data-view="reports"]').first.click()
        page.locator("#feedbackText").fill("Offline feedback smoke check")
        page.locator('[data-action="send-feedback"]').click()
        saved = page.evaluate(f'JSON.parse(localStorage.getItem("{DB_KEY}"))')
        assert saved["feedback"][0]["text"] == "Offline feedback smoke check"
        event_names = {event["event"] for event in saved["events"]}
        assert activity_events <= event_names

        page.locator('[data-view="settings"]').first.click()
        with page.expect_download() as download_info:
            page.locator('[data-action="export-progress"]').click()
        backup_path = Path(download_info.value.path())
        backup = json.loads(backup_path.read_text(encoding="utf-8"))
        assert isinstance(backup["progress"]["events"], list)
        page.evaluate("(key) => localStorage.removeItem(key)", DB_KEY)
        page.reload()
        page.evaluate("window.confirm = () => true")
        page.locator("#progressFile").set_input_files(
            {
                "name": "progress.json",
                "mimeType": "application/json",
                "buffer": json.dumps(backup, ensure_ascii=False).encode("utf-8"),
            }
        )
        page.wait_for_function(
            f'JSON.parse(localStorage.getItem("{DB_KEY}") || "{{}}").exams?.length === 1'
        )
        restored = page.evaluate(f'JSON.parse(localStorage.getItem("{DB_KEY}"))')
        assert len(restored["exams"]) == 1
        assert restored["feedback"][0]["text"] == "Offline feedback smoke check"
        assert restored["events"]

        # Clearing progress requires confirmation and removes saved records.
        page.evaluate("window.confirm = () => true")
        page.locator('[data-action="clear-progress"]').click()
        assert page.evaluate(f'localStorage.getItem("{DB_KEY}")') is None

        # Locally stored activity events remain available after a reload.
        page.evaluate(
            f'localStorage.setItem("{DB_KEY}", JSON.stringify({{events:[{{event:"old",at:"2026-12-21T00:00:00.000Z",detail:{{}}}}]}}))'
        )
        page.reload()
        assert page.evaluate(
            f'JSON.parse(localStorage.getItem("{DB_KEY}"))'
        )["events"][0]["event"] == "old"

        # Event history remains capped at 500 records.
        page.evaluate(
            f'localStorage.setItem("{DB_KEY}", JSON.stringify({{events:Array.from({{length:510}},(_,i)=>({{event:"e"+i,at:"2026-12-21T00:00:00.000Z"}}))}}))'
        )
        page.reload()
        assert len(
            page.evaluate(f'JSON.parse(localStorage.getItem("{DB_KEY}"))')["events"]
        ) == 500

        page.set_viewport_size({"width": 390, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    run()
    print("PASS: 20-lesson/20-question integrity, chapter mapping, navigation, preferences, lesson checks, reports, practice restart, timed exam, local feedback, backup/restore, all activity events, event cap, mobile width, no page errors")
