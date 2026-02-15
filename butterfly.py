from manim import *
import numpy as np

def butterfly_base(u):
    r = (np.exp(np.cos(u)) - 2 * np.cos(4 * u) - (np.sin(u / 12)) ** 5)
    return r

def butterfly_surface_func(u, v, lift):
    r_base = butterfly_base(u)
    r = r_base * v  
    x = r * np.sin(u)
    y = r * np.cos(u)
    z = (0.5 * x**2) * lift 
    return np.array([x, y, z])

class ArchitectureButterfly(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes(axis_config={"include_tip": False})
        self.set_camera_orientation(phi=75 * DEGREES, theta=-45 * DEGREES)
        flap_tracker = ValueTracker(0)

        title = Text("Architecture of a butterfly using mathematical modelling", font_size=24, color=WHITE)
        subtitle = Text("Formation using temple fayes butterfly curve", font_size=18, color=YELLOW).next_to(title, DOWN)

        fay_equation = MathTex(
            "r = e^{\cos(\\theta)} - 2\cos(4\\theta) + \sin^5\\left(\\frac{2\\theta - \pi}{24}\\right)",
            font_size=20, color=WHITE
        ).next_to(subtitle, DOWN, buff=0.4)

        formula = MathTex("z = a \\cdot x^2", color=YELLOW).to_corner(UL).shift(DOWN*0.5)
        a_label = MathTex("a = ", color=YELLOW).next_to(formula, DOWN, aligned_edge=LEFT)
        a_val = DecimalNumber(0, color=YELLOW, num_decimal_places=3).next_to(a_label, RIGHT)
        thanks = Text("Thank you", font_size=48, color=YELLOW)

        manim_text = Text("Made with Manim", font_size=36).set_color_by_gradient(RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE)
        club_text = Text("Created by VERTEX GDNA Club", font_size=28, color=BLUE).next_to(manim_text, DOWN, buff=0.4)
        faculty_text = Text("Faculty Co-ordinator: Mr. Azhar Shaikh", font_size=24, color=WHITE).next_to(club_text, DOWN, buff=0.4)
        members_tag = Text("Members:", font_size=22, color=YELLOW).next_to(faculty_text, DOWN, buff=0.5)

        member_names = Text(
            "Sukrut Dusane\nOvi Kulkarni\nSiddharth Kumbhar\nPiyush Kulkarni",
            font_size=20, color=WHITE, line_spacing=1.0
        ).next_to(members_tag, DOWN, buff=0.3)
        
        credits_group = VGroup(manim_text, club_text, faculty_text, members_tag, member_names).center()

        a_val.add_updater(lambda d: d.set_value(0.5 * np.sin(flap_tracker.get_value())))
        
        self.add_fixed_in_frame_mobjects(title, subtitle, fay_equation, formula, a_label, a_val, thanks, credits_group)
        self.remove(subtitle, fay_equation, formula, a_label, a_val, thanks, credits_group) 

        butterfly = always_redraw(
            lambda: Surface(
                lambda u, v: butterfly_surface_func(u, v, np.sin(flap_tracker.get_value())),
                u_range=[0, 12 * PI], v_range=[0, 1], resolution=(120, 15),
            ).set_style(fill_opacity=0.8, stroke_width=0.1)
             .set_fill_by_value(axes=axes, colors=[BLUE, YELLOW, RED], axis=2)
        )

        self.play(Write(title), Write(subtitle), FadeIn(fay_equation, shift=UP), run_time=2.5)
        self.wait(1.5)

        self.play(
            title.animate.to_edge(UP), 
            FadeOut(subtitle), 
            FadeOut(fay_equation), 
            run_time=1.5
        )

        self.add(axes)
        self.play(Create(butterfly), FadeIn(formula), FadeIn(a_label), FadeIn(a_val), run_time=6)

        self.begin_ambient_camera_rotation(rate=0.4) 

        for i in range(20):
            try:
                self.add_sound("butterfly_flap.mp3", time_offset=i * 1.5)
            except Exception as e:
                print(f"Audio error: {e}")

        self.play(
            flap_tracker.animate.set_value(40 * PI), 
            axes.animate(run_time=5).set_stroke(opacity=0),
            run_time=30, rate_func=linear
        )
        self.stop_ambient_camera_rotation()

        self.play(FadeOut(title), FadeOut(formula), FadeOut(a_label), FadeOut(a_val), FadeOut(butterfly), run_time=2)
        self.play(Write(thanks), run_time=2)
        self.wait(2)
        self.play(FadeOut(thanks))

        self.play(FadeIn(manim_text, shift=UP), run_time=1.5)
        self.play(FadeIn(club_text, shift=UP), run_time=1.5)
        self.play(FadeIn(faculty_text, shift=UP), run_time=1.5)
        self.play(Write(members_tag), run_time=1)
        self.play(Write(member_names), run_time=2)
        self.wait(5)