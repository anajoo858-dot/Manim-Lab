from manim import *
from pathlib import Path
import subprocess

# Portrait video for Shorts / Reels / TikTok.
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 7.5
config.frame_height = 13.333333
config.frame_rate = 60
config.background_color = "#101018"

AUDIO = Path("assets/nutella_voice.mp3")
MASCOT = Path("assets/mascot.png")

def audio_duration(path: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True
    )
    return float(result.stdout.strip())

class NutellaAd(Scene):
    def construct(self):
        total = audio_duration(AUDIO) if AUDIO.exists() else 48.0
        if AUDIO.exists():
            self.add_sound(str(AUDIO))

        # Soft moving background accents.
        glow1 = Circle(radius=2.7, stroke_width=0, fill_color="#6D28D9", fill_opacity=0.16)
        glow1.move_to(UP * 4.8 + RIGHT * 2.7)
        glow2 = Circle(radius=2.2, stroke_width=0, fill_color="#E879F9", fill_opacity=0.12)
        glow2.move_to(DOWN * 4.4 + LEFT * 2.6)
        self.add(glow1, glow2)
        self.play(
            glow1.animate.shift(DOWN * 1.0 + LEFT * 0.4),
            glow2.animate.shift(UP * 1.0 + RIGHT * 0.5),
            run_time=0.8
        )

        # The original mascot is loaded automatically when its image is added
        # to assets/mascot.png. No replacement mascot is generated.
        mascot = None
        if MASCOT.exists():
            mascot = ImageMobject(str(MASCOT))
            mascot.height = 2.5
            mascot.to_edge(DOWN, buff=1.0)
            self.play(FadeIn(mascot, shift=UP * 0.3), run_time=0.7)

        sections = [
            ("بتدور على مكان", "تقضي فيه وقت ممتع؟", "#A78BFA"),
            ("نوتييلا!", "مجتمع مليان حياة وفعاليات", "#F0ABFC"),
            ("بتحب الأنمي؟", "رومات مخصوصة ليك", "#67E8F9"),
            ("موڤي نايت", "اتفرجوا على الأفلام سوا", "#FBBF24"),
            ("جيفاواي وجوايز", "أيوه... نايترو!", "#FB7185"),
            ("مجتمع محترم", "من غير شتيمة ولا قلة ذوق", "#86EFAC"),
            ("اتكلم • العب • اتفرج", "واتعرف على صحاب جداد", "#93C5FD"),
            ("مكانك مستنيك في...", "نوتييلا!", "#E879F9"),
            ("NUTELLA", "أكتر من مجرد سيرفر، دي عيلة!", "#F5D0FE"),
        ]
        weights = [1.0, 1.2, 0.85, 0.9, 1.0, 1.15, 1.2, 0.9, 1.0]
        usable = max(12.0, total - 1.5)
        durations = [usable * w / sum(weights) for w in weights]

        for index, (headline, subline, accent) in enumerate(sections):
            title = Text(
                headline, font="Noto Sans Arabic", weight=BOLD,
                color=accent, font_size=54, text_align="center"
            )
            title.scale(min(1.0, 6.4 / max(title.width, 0.01)))
            title.move_to(UP * 0.85)

            subtitle = Text(
                subline, font="Noto Sans Arabic", color=WHITE,
                font_size=32, text_align="center"
            )
            subtitle.scale(min(1.0, 6.2 / max(subtitle.width, 0.01)))
            subtitle.next_to(title, DOWN, buff=0.42)

            underline = RoundedRectangle(
                width=2.0, height=0.08, corner_radius=0.04,
                stroke_width=0, fill_color=accent, fill_opacity=0.95
            ).next_to(subtitle, DOWN, buff=0.48)

            group = VGroup(title, subtitle, underline)
            group.move_to(UP * 0.35)

            if index == 1:
                brand = Text("NUTELLA", font="DejaVu Sans", weight=BOLD,
                             color=WHITE, font_size=34, letter_spacing=0.12)
                brand.to_edge(UP, buff=0.8)
                self.play(FadeIn(brand, shift=DOWN * 0.2), run_time=0.35)
            else:
                brand = None

            self.play(
                FadeIn(group, shift=UP * 0.35),
                rate_func=rate_functions.ease_out_cubic,
                run_time=0.55
            )
            hold = max(0.25, durations[index] - 1.05)
            self.wait(hold)
            self.play(FadeOut(group, shift=DOWN * 0.25), run_time=0.45)
            if brand is not None:
                self.play(FadeOut(brand), run_time=0.2)

        if mascot is not None:
            self.play(FadeOut(mascot), run_time=0.3)
        self.wait(0.5)
