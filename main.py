from manim import *

class HelloManim(Scene):
    def construct(self):
        title = Text("Manim is working!", font_size=48)
        subtitle = Text("Rendered with GitHub Actions", font_size=28)
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)
        self.play(FadeOut(VGroup(title, subtitle)))
