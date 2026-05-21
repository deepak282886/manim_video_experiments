from manim import *
import numpy as np

class AnimationBlocks:
    """LEGO blocks for numbers, counters, transitions, and dynamic animations"""
    
    def __init__(self, scene):
        self.scene = scene
        
    def animate_number_change(self, start_value, end_value, position=ORIGIN, duration=3, font_size=48):
        """Animates a number changing from start to end value"""
        number = DecimalNumber(
            start_value,
            num_decimal_places=2 if isinstance(start_value, float) else 0,
            font_size=font_size,
            color=BLUE
        ).move_to(position)
        
        self.scene.play(Write(number), duration=duration/4)
        self.scene.play(
            ChangeDecimalToValue(number, end_value),
            duration=duration*3/4
        )
        
        return number
    
    def show_percentage(self, percentage, position=ORIGIN, duration=2, color=GREEN):
        """Shows animated percentage counter"""
        percent_text = Text("%", font_size=36, color=color)
        number = DecimalNumber(
            0,
            num_decimal_places=1,
            font_size=48,
            color=color
        )
        
        percent_group = VGroup(number, percent_text)
        percent_text.next_to(number, RIGHT, buff=0.1)
        percent_group.move_to(position)
        
        self.scene.play(Write(percent_group), duration=duration/3)
        self.scene.play(
            ChangeDecimalToValue(number, percentage),
            duration=duration*2/3
        )
        
        return percent_group
    
    def show_timer(self, seconds, position=UP*3, duration=None):
        """Shows countdown timer"""
        if duration is None:
            duration = seconds
            
        timer = DecimalNumber(
            seconds,
            num_decimal_places=1,
            font_size=36,
            color=RED
        ).move_to(position)
        
        timer_label = Text("Time:", font_size=24).next_to(timer, LEFT, buff=0.3)
        timer_group = VGroup(timer_label, timer)
        
        self.scene.play(Write(timer_group), duration=0.5)
        self.scene.play(
            ChangeDecimalToValue(timer, 0),
            duration=duration
        )
        
        return timer_group
    
    def show_progress_bar(self, progress, width=8, height=0.5, position=ORIGIN, duration=2):
        """Shows animated progress bar"""
        # Background bar
        bg_bar = Rectangle(
            width=width,
            height=height,
            color=GRAY,
            fill_opacity=0.3
        ).move_to(position)
        
        # Progress bar
        progress_bar = Rectangle(
            width=width * progress,
            height=height,
            color=GREEN,
            fill_opacity=0.8
        )
        progress_bar.align_to(bg_bar, LEFT)
        
        # Percentage text
        percent_text = Text(f"{int(progress*100)}%", font_size=24)
        percent_text.next_to(bg_bar, UP, buff=0.2)
        
        progress_group = VGroup(bg_bar, progress_bar, percent_text)
        
        # Animate
        self.scene.play(Create(bg_bar), Write(percent_text), duration=duration/3)
        self.scene.play(Create(progress_bar), duration=duration*2/3)
        
        return progress_group
    
    def slide_transition(self, direction="left", duration=1):
        """Creates slide transition effect"""
        cover = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            fill_color=BLACK,
            fill_opacity=1
        )
        
        if direction == "left":
            cover.shift(RIGHT * config.frame_width)
            self.scene.play(cover.animate.shift(LEFT * config.frame_width), duration=duration/2)
            self.scene.play(cover.animate.shift(LEFT * config.frame_width), duration=duration/2)
        elif direction == "right":
            cover.shift(LEFT * config.frame_width)
            self.scene.play(cover.animate.shift(RIGHT * config.frame_width), duration=duration/2)
            self.scene.play(cover.animate.shift(RIGHT * config.frame_width), duration=duration/2)
    
    def zoom_transition(self, zoom_factor=2, duration=1):
        """Creates zoom in/out transition using simple scaling"""
        # Get all objects currently on screen
        all_objects = VGroup(*self.scene.mobjects)
        
        if len(all_objects) > 0:
            self.scene.play(
                all_objects.animate.scale(zoom_factor),
                duration=duration/2
            )
            self.scene.play(
                all_objects.animate.scale(1/zoom_factor),
                duration=duration/2
            )
    
    def fade_transition(self, duration=1):
        """Creates fade to black transition"""
        fade_rect = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            fill_color=BLACK,
            fill_opacity=0
        )
        
        self.scene.play(
            fade_rect.animate.set_fill(opacity=1),
            duration=duration/2
        )
        self.scene.play(
            fade_rect.animate.set_fill(opacity=0),
            duration=duration/2
        )
    
    def highlight_pulse(self, target_obj, color=YELLOW, duration=1, pulses=2):
        """Creates pulsing highlight effect around object"""
        for _ in range(pulses):
            highlight = SurroundingRectangle(
                target_obj,
                color=color,
                buff=0.2,
                stroke_width=4
            )
            
            self.scene.play(
                Create(highlight),
                highlight.animate.set_stroke(width=8).scale(1.1),
                duration=duration/(2*pulses)
            )
            self.scene.play(
                FadeOut(highlight),
                duration=duration/(2*pulses)
            )
    
    def spotlight_effect(self, target_obj, duration=2):
        """Creates spotlight effect on target object"""
        # Create dark overlay
        overlay = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            fill_color=BLACK,
            fill_opacity=0.8
        )
        
        # Create spotlight circle
        spotlight = Circle(
            radius=2,
            fill_color=BLACK,
            fill_opacity=0
        ).move_to(target_obj.get_center())
        
        # Cut out spotlight from overlay
        overlay.add(spotlight)
        
        self.scene.play(FadeIn(overlay), duration=duration/2)
        self.scene.wait(duration/2)
        self.scene.play(FadeOut(overlay), duration=duration/2)
    
    def shake_effect(self, target_obj, intensity=0.1, duration=0.5):
        """Creates shake effect on object"""
        original_pos = target_obj.get_center()
        
        for _ in range(10):
            shake_x = np.random.uniform(-intensity, intensity)
            shake_y = np.random.uniform(-intensity, intensity)
            self.scene.play(
                target_obj.animate.shift(RIGHT*shake_x + UP*shake_y),
                duration=duration/20
            )
            self.scene.play(
                target_obj.animate.move_to(original_pos),
                duration=duration/20
            )
    
    def morph_shapes(self, shape1, shape2, duration=2):
        """Morphs one shape into another"""
        self.scene.play(
            Transform(shape1, shape2),
            duration=duration
        )
        return shape1
    
    def cascade_animation(self, objects, animation_type="FadeIn", duration=2, lag_ratio=0.2):
        """Animates multiple objects in cascade"""
        animations = []
        
        for obj in objects:
            if animation_type == "FadeIn":
                animations.append(FadeIn(obj))
            elif animation_type == "Create":
                animations.append(Create(obj))
            elif animation_type == "Write":
                animations.append(Write(obj))
            elif animation_type == "GrowFromCenter":
                animations.append(GrowFromCenter(obj))
        
        self.scene.play(
            AnimationGroup(*animations, lag_ratio=lag_ratio),
            duration=duration
        )
    
    def count_up_effect(self, target_number, position=ORIGIN, duration=2, font_size=48):
        """Shows dramatic counting up effect"""
        counter = Integer(0, font_size=font_size, color=GREEN).move_to(position)
        
        # Add scaling effect during count
        self.scene.play(Write(counter), duration=duration/4)
        self.scene.play(
            ChangeDecimalToValue(counter, target_number),
            counter.animate.scale(1.5).set_color(RED),
            duration=duration/2
        )
        self.scene.play(
            counter.animate.scale(1/1.5).set_color(GREEN),
            duration=duration/4
        )
        
        return counter
    
    def wave_animation(self, objects, duration=2):
        """Creates wave effect across objects"""
        animations = []
        for i, obj in enumerate(objects):
            delay = i * duration / len(objects)
            animations.append(
                Succession(
                    Wait(delay),
                    obj.animate.shift(UP*0.5),
                    obj.animate.shift(DOWN*0.5)
                )
            )
        
        self.scene.play(*animations)