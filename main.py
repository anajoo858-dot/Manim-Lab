from manim import *
from pathlib import Path
import subprocess

# Portrait video for Shorts / Reels / TikTok.
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 7.5
config.frame_height = 13.333333
config.frame_rate = 60
config.background_color = "#10090D"

ASSETS = Path("assets")
AUDIO = ASSETS / "nutella_voice.mp3"

def audio_duration(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True
    )
    return float(result.stdout.strip())

def make_panel(kind, accent):
    panel = RoundedRectangle(width=4.75, height=5.25, corner_radius=0.22,
                             stroke_color=accent, stroke_width=2.5,
                             fill_color="#19131B", fill_opacity=1)
    heading = {"channels": "Movie Nights / Minecraft",
               "giveaway": "Giveaway",
               "server": "Nutella Community"}[kind]
    head = Text(heading, font="DejaVu Sans", weight=BOLD, color=WHITE, font_size=20)
    head.move_to(panel.get_top() + DOWN * 0.48)
    rule = Line(LEFT * 1.95, RIGHT * 1.95, color="#51414D").next_to(head, DOWN, buff=0.25)
    rows = {
        "channels": ["#  Movie Night", "◖  Movie voice", "M I N E C R A F T",
                     "#  Minecraft News", "#  Server Info", "#  Challenges",
                     "#  Poll", "#  Data", "#  Tuff Clips", "#  Offers", "#  Suggestions"],
        "giveaway": ["✦  Nitro Giveaway", "Prize: Nitro for one month",
                     "Winner: 1", "Ends in: 3 days", " ",
                     "Press below to enter", "4 entries", "[ Enter giveaway ]"],
        "server": ["520 Members  •  Community", "#  Feedback", "#  Suggestions",
                   "#  Server Updates", "#  Rules", "TEMP VOICE",
                   "◖  Control", "◖  Create", "◖  Voice chat"]
    }[kind]
    row_group = VGroup()
    for row in rows:
        item = Text(row, font="DejaVu Sans", color="#E7DDE5", font_size=16)
        item.scale(min(1.0, 4.05 / max(item.width, 0.01)))
        row_group.add(item)
    row_group.arrange(DOWN, aligned_edge=LEFT, buff=0.19)
    row_group.next_to(rule, DOWN, buff=0.28).align_to(panel, LEFT).shift(RIGHT * 0.28)
    return VGroup(panel, head, rule, row_group)

def make_wumpus():
    # Original code-drawn blue Wumpus-inspired mascot: no external character image.
    blue = "#278BFA"
    ear_l = Triangle().scale(0.48).set_fill(blue, 1).set_stroke("#8CCBFF", 2)
    ear_r = Triangle().scale(0.48).set_fill(blue, 1).set_stroke("#8CCBFF", 2)
    ear_l.move_to(LEFT * 0.52 + UP * 0.82).rotate(-0.22)
    ear_r.move_to(RIGHT * 0.52 + UP * 0.82).rotate(0.22)
    body = Circle(radius=0.88).set_fill(blue, 1).set_stroke("#8CCBFF", 3)
    body.set_sheen(0.25, UL)
    eyes = VGroup(
        Circle(radius=0.19).set_fill(WHITE, 1).set_stroke(width=0),
        Circle(radius=0.19).set_fill(WHITE, 1).set_stroke(width=0),
    ).arrange(RIGHT, buff=0.24).move_to(UP * 0.20)
    pupils = VGroup(
        Circle(radius=0.075).set_fill("#10233E", 1).set_stroke(width=0),
        Circle(radius=0.075).set_fill("#10233E", 1).set_stroke(width=0),
    )
    pupils[0].move_to(eyes[0].get_center() + RIGHT * 0.035 + DOWN * 0.015)
    pupils[1].move_to(eyes[1].get_center() + RIGHT * 0.035 + DOWN * 0.015)
    mouth = Ellipse(width=0.34, height=0.13).set_fill("#10233E", 1).set_stroke("#10233E", 1)
    mouth.move_to(DOWN * 0.30)
    arms = VGroup(
        Ellipse(width=0.38, height=0.22).set_fill(blue, 1).set_stroke("#8CCBFF", 2).rotate(0.5),
        Ellipse(width=0.38, height=0.22).set_fill(blue, 1).set_stroke("#8CCBFF", 2).rotate(-0.5),
    )
    arms[0].move_to(LEFT * 0.78 + DOWN * 0.24)
    arms[1].move_to(RIGHT * 0.78 + DOWN * 0.24)
    mascot = VGroup(ear_l, ear_r, body, arms, eyes, pupils, mouth)
    return mascot, mouth, eyes

class NutellaAd(Scene):
    def construct(self):
        total = audio_duration(AUDIO) if AUDIO.exists() else 45.0
        if AUDIO.exists():
            self.add_sound(str(AUDIO))

        bg = Rectangle(width=8, height=14).set_fill("#10090D", 1).set_stroke(width=0)
        glow_a = Circle(radius=3.0).set_fill("#6D28D9", 0.16).set_stroke(width=0)
        glow_b = Circle(radius=2.5).set_fill("#E879F9", 0.10).set_stroke(width=0)
        glow_a.move_to(UP * 4.8 + RIGHT * 2.6)
        glow_b.move_to(DOWN * 4.8 + LEFT * 2.5)
        self.add(bg, glow_a, glow_b)
        self.play(glow_a.animate.shift(DOWN * 0.7), glow_b.animate.shift(UP * 0.7), run_time=0.7)

        mascot, mouth, eyes = make_wumpus()
        mascot.scale(1.18).move_to(DOWN * 4.35 + RIGHT * 2.05)
        self.play(FadeIn(mascot, shift=UP * 0.35), run_time=0.55)

        sections = [
            ("بتدور على مكان", "تقضي فيه وقت ممتع؟", "#A78BFA", None, "أهلاً بيك!"),
            ("نوتييلا!", "مجتمع مليان حياة وفعاليات", "#F0ABFC", "server.jpg", "ده سيرفر نوتيلا!"),
            ("بتحب الأنمي؟", "رومات مخصوصة ليك", "#67E8F9", "channels.jpg", "عندنا رومات كتير!"),
            ("موڤي نايت", "اتفرجوا على الأفلام سوا", "#FBBF24", "channels.jpg", "وقت الأفلام!"),
            ("جيفاواي وجوايز", "أيوه... نايترو!", "#FB7185", "giveaway.jpg", "وفيه جيفاواي كمان!"),
            ("مجتمع محترم", "من غير شتيمة ولا قلة ذوق", "#86EFAC", "server.jpg", "الكل مرحب بيه!"),
            ("اتكلم • العب • اتفرج", "واتعرف على صحاب جداد", "#93C5FD", "channels.jpg", "هتلاقي ناس شبهك!"),
            ("مكانك مستنيك في...", "نوتييلا!", "#E879F9", None, "مستنيينك!"),
            ("NUTTS", "أكتر من مجرد سيرفر، دي عيلة!", "#F5D0FE", "server.jpg", "نشوفك في نوتيلا!"),
        ]
        weights = [1.0, 1.2, 0.9, 0.95, 1.05, 1.0, 1.15, 0.9, 1.0]
        usable = max(12.0, total - 1.25)
        durations = [usable * w / sum(weights) for w in weights]

        for i, (headline, subline, accent, image_name, bubble_text) in enumerate(sections):
            title = Text(headline, font="Noto Sans Arabic", weight=BOLD,
                         color=accent, font_size=52)
            title.scale(min(1.0, 6.45 / max(title.width, 0.01)))
            title.move_to(UP * 4.25)

            subtitle = Text(subline, font="Noto Sans Arabic", color=WHITE, font_size=30)
            subtitle.scale(min(1.0, 6.2 / max(subtitle.width, 0.01)))
            subtitle.next_to(title, DOWN, buff=0.35)

            underline = RoundedRectangle(width=1.8, height=0.07, corner_radius=0.035,
                                          stroke_width=0, fill_color=accent, fill_opacity=1)
            underline.next_to(subtitle, DOWN, buff=0.28)
            text_group = VGroup(title, subtitle, underline)

            visual = VGroup()
            if image_name:
                visual = make_panel(image_name.replace(".jpg", ""), accent)
                visual.move_to(UP * 0.35 + LEFT * 0.45)
                self.play(FadeIn(visual, scale=0.94), run_time=0.45)

            bubble = RoundedRectangle(width=2.65, height=0.82, corner_radius=0.18,
                                      stroke_color="#A7D8FF", stroke_width=2,
                                      fill_color="#172A45", fill_opacity=1)
            bubble_text_mob = Text(bubble_text, font="Noto Sans Arabic",
                                   color=WHITE, font_size=22)
            bubble_text_mob.scale(min(1.0, 2.35 / max(bubble_text_mob.width, 0.01)))
            bubble_group = VGroup(bubble, bubble_text_mob)
            bubble_group.next_to(mascot, UP, buff=0.18).shift(LEFT * 0.15)

            self.play(FadeIn(text_group, shift=UP * 0.25), FadeIn(bubble_group), run_time=0.45)

            # Simple speaking animation: repeated mouth open/close while narration plays.
            talk_time = min(1.55, max(0.45, durations[i] * 0.30))
            cycles = max(2, int(talk_time / 0.24))
            for _ in range(cycles):
                self.play(mouth.animate.stretch_to_fit_height(0.30), run_time=0.11)
                self.play(mouth.animate.stretch_to_fit_height(0.12), run_time=0.11)
            # Blink: briefly narrow both eyes, then restore.
            self.play(eyes.animate.stretch_to_fit_height(0.08), run_time=0.08)
            self.play(eyes.animate.stretch_to_fit_height(0.38), run_time=0.08)

            elapsed = 0.45 + cycles * 0.22 + 0.16
            self.wait(max(0.15, durations[i] - elapsed - 0.28))
            outro = [FadeOut(text_group), FadeOut(bubble_group)]
            if len(visual):
                outro.append(FadeOut(visual))
            self.play(*outro, run_time=0.28)

        self.play(FadeOut(mascot), run_time=0.35)
        self.wait(0.25)
