from manim import *
from pathlib import Path
import subprocess
from PIL import ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True

config.pixel_width=1080
config.pixel_height=1920
config.frame_width=7.5
config.frame_height=13.333333
config.frame_rate=60
config.background_color="#10090D"

ASSETS=Path("assets")
AUDIO=ASSETS/"nutella_voice_fast.mp3"

def duration(path):
    return float(subprocess.check_output([
        "ffprobe","-v","error","-show_entries","format=duration",
        "-of","default=noprint_wrappers=1:nokey=1",str(path)
    ]).decode().strip())

def make_wumpus():
    blue="#278BFA"
    # Simple stick figure: blue outline, pointed Wumpus ears, no filled body.
    head=Circle(radius=.42,stroke_color=blue,stroke_width=7).set_fill(opacity=0)
    ears=VGroup(
        Line(LEFT*.25+UP*.27,LEFT*.48+UP*.78,color=blue,stroke_width=8),
        Line(LEFT*.48+UP*.78,LEFT*.02+UP*.51,color=blue,stroke_width=8),
        Line(RIGHT*.25+UP*.27,RIGHT*.48+UP*.78,color=blue,stroke_width=8),
        Line(RIGHT*.48+UP*.78,RIGHT*.02+UP*.51,color=blue,stroke_width=8))
    eyes=VGroup(Dot(LEFT*.14+UP*.08,radius=.055,color=WHITE),
                Dot(RIGHT*.14+UP*.08,radius=.055,color=WHITE))
    mouth=Ellipse(width=.20,height=.07,stroke_color="#A9D8FF",
                  stroke_width=4,fill_color="#14243D",fill_opacity=1).move_to(DOWN*.15)
    face=VGroup(head,ears,eyes,mouth)
    neck=Line(DOWN*.40,DOWN*.68,color=blue,stroke_width=9)
    torso=Line(DOWN*.68,DOWN*1.55,color=blue,stroke_width=10)
    arm_l=Line(DOWN*.82,LEFT*.62+DOWN*1.32,color=blue,stroke_width=9)
    arm_r=Line(DOWN*.82,RIGHT*.62+DOWN*1.32,color=blue,stroke_width=9)
    leg_l=Line(DOWN*1.55,LEFT*.42+DOWN*2.22,color=blue,stroke_width=9)
    leg_r=Line(DOWN*1.55,RIGHT*.42+DOWN*2.22,color=blue,stroke_width=9)
    body=VGroup(neck,torso,arm_l,arm_r,leg_l,leg_r)
    return VGroup(face,body),mouth,eyes,arm_l,arm_r

class NutellaAd(Scene):
    def construct(self):
        if not AUDIO.exists():
            raise FileNotFoundError("Missing narration: "+str(AUDIO))
        total=duration(AUDIO)
        self.add_sound(str(AUDIO))
        self.add(Rectangle(width=8,height=14).set_fill("#10090D",1).set_stroke(width=0))
        self.add(Circle(radius=3.2).set_fill("#6D28D9",.12).set_stroke(width=0).move_to(UP*4+RIGHT*2.7))
        mascot,mouth,eyes,arm_l,arm_r=make_wumpus()
        mascot.scale(.78).move_to(RIGHT*2.45+DOWN*4.15)
        self.play(FadeIn(mascot,shift=UP*.2),run_time=.3)

        scenes=[
            ("server.jpg","نوتييلا!","مجتمع مليان حياة",.22),
            ("channels.jpg","فعاليات ورومات","أنمي • ماينكرافت • موڤي نايت",.32),
            ("giveaway.jpg","جيفاواي وجوايز","أيوه... نايترو!",.23),
            ("server.jpg","مكانك مستنيك","أكتر من مجرد سيرفر، دي عيلة!",.23)
        ]
        for filename,heading,caption,share in scenes:
            image=ImageMobject(str(ASSETS/filename))
            image.height=7.65
            image.move_to(LEFT*.28+UP*.05)
            frame=SurroundingRectangle(image,buff=.09,corner_radius=.12,
                                       color="#8B6C99",stroke_width=2)
            title=Text(heading,font="Noto Sans Arabic",weight=BOLD,
                       color="#E9C8FF",font_size=43)
            title.scale(min(1,6.3/max(title.width,.01))).move_to(UP*5.25)
            sub=Text(caption,font="Noto Sans Arabic",color=WHITE,font_size=25)
            sub.scale(min(1,6.25/max(sub.width,.01))).next_to(title,DOWN,buff=.22)
            self.play(FadeIn(image),Create(frame),FadeIn(title),FadeIn(sub),run_time=.3)

            scene_time=total*share
            t=.3
            while t+.36 < scene_time-.2:
                self.play(
                    mouth.animate.stretch_to_fit_height(.22),
                    arm_r.animate.rotate(.16,about_point=arm_r.get_start()),
                    run_time=.18)
                self.play(
                    mouth.animate.stretch_to_fit_height(.07),
                    arm_r.animate.rotate(-.16,about_point=arm_r.get_start()),
                    run_time=.18)
                t+=.36
                if int(t*2)%5==0:
                    self.play(eyes.animate.stretch_to_fit_height(.015),run_time=.06)
                    self.play(eyes.animate.stretch_to_fit_height(.11),run_time=.06)
            self.wait(max(.05,scene_time-t-.25))
            self.play(FadeOut(VGroup(image,frame,title,sub)),run_time=.25)

        end=Text("NUTELLA",font="DejaVu Sans",weight=BOLD,color="#E9C8FF",font_size=65)
        end.move_to(UP*1.0)
        line=Text("أكتر من مجرد سيرفر، دي عيلة!",font="Noto Sans Arabic",
                  color=WHITE,font_size=30).next_to(end,DOWN,buff=.3)
        self.play(FadeIn(end),FadeIn(line),run_time=.35)
        self.wait(.3)
