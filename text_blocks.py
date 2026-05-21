from manim import *
from style_config import style

class TextBlocks:
    """LEGO blocks for all text and typography elements with MAXIMUM VISIBILITY"""
    
    def __init__(self, scene):
        self.scene = scene
        self.format_type = getattr(scene, 'format_type', 'standard')
        
    def _create_high_visibility_text(self, text_content, font_size=48, color=BLACK, font_family=None, add_stroke=True):
        """Create text with maximum visibility for whiteboard/any format - FIXED VERSION"""
        # Force high contrast colors
        if color == WHITE or color == LIGHT_GRAY:
            color = BLACK  # Convert light colors to black
        elif color == BLUE:
            color = style.get_color("blue")  # Dark blue
        elif color == GREEN:
            color = style.get_color("green")  # Dark green
        elif color == RED:
            color = style.get_color("red")  # Dark red
        elif color == YELLOW:
            color = style.get_color("warning")  # Dark yellow/orange
        
        # FIXED: Handle None font family properly
        if font_family is None:
            # Use Manim default font - NO font parameter
            text_obj = Text(
                text_content,
                font_size=font_size,
                color=color,
                weight=BOLD
            )
        else:
            # Use specified font family
            text_obj = Text(
                text_content,
                font=font_family,
                font_size=font_size,
                color=color,
                weight=BOLD
            )
        
        # Add white stroke outline for maximum contrast (especially on whiteboard)
        if add_stroke and (self.format_type == "whiteboard" or style.get_theme_type() == "whiteboard"):
            stroke_width = max(font_size / 16, 3)  # Scale stroke with font size
            text_obj.set_stroke(WHITE, width=stroke_width, opacity=0.9, background=True)
            text_obj.set_stroke(color, width=stroke_width/2, opacity=1.0)
        
        return text_obj
        
    def show_title(self, text, position=UP*3, font_size=64, color=BLACK, duration=1):
        """Creates and animates main title with MAXIMUM visibility"""
        title = self._create_high_visibility_text(
            text, 
            font_size=font_size, 
            color=color,
            font_family=None  # FIXED: Use None for default font
        )
        title.move_to(position)
        
        self.scene.play(Write(title), duration=duration)
        return title
    
    def show_subtitle(self, text, position=UP*2, font_size=48, color=BLACK, duration=1):
        """Creates and animates subtitle with HIGH CONTRAST"""
        subtitle = self._create_high_visibility_text(
            text, 
            font_size=font_size, 
            color=color,
            font_family=None  # FIXED: Use None for default font
        )
        subtitle.move_to(position)
        
        self.scene.play(Write(subtitle), duration=duration)
        return subtitle
    
    def show_bullet_points(self, points, position=ORIGIN, font_size=36, duration=2):
        """Creates animated bullet point list with HIGH VISIBILITY"""
        bullet_group = VGroup()
        
        bullet_color = style.get_color("red")  # Dark red bullets
        text_color = BLACK
        
        for i, point in enumerate(points):
            # Create bullet with high visibility
            bullet = self._create_high_visibility_text("•", font_size=font_size, color=bullet_color)
            text = self._create_high_visibility_text(point, font_size=font_size-4, color=text_color)
            text.next_to(bullet, RIGHT, buff=0.3)
            
            bullet_line = VGroup(bullet, text)
            bullet_line.shift(DOWN * i * 1.0)  # More spacing between lines
            bullet_group.add(bullet_line)
        
        bullet_group.move_to(position)
        
        # Animate each bullet point
        for bullet_line in bullet_group:
            self.scene.play(FadeIn(bullet_line), duration=duration/len(points))
        
        return bullet_group
    
    def show_callout(self, text, target_obj, font_size=32, color=None, duration=1.5):
        """Creates callout text pointing to an object with HIGH CONTRAST"""
        if color is None:
            color = style.get_color("red")  # Dark red for callouts
        
        callout_text = self._create_high_visibility_text(text, font_size=font_size, color=color)
        
        # Position callout near target
        callout_text.next_to(target_obj, UP + RIGHT, buff=0.7)
        
        # Create thick arrow pointing to target
        arrow = Arrow(
            callout_text.get_center() + DOWN*0.4 + LEFT*0.4,
            target_obj.get_center(),
            color=color,
            buff=0.1,
            stroke_width=6  # Much thicker arrow
        )
        
        callout_group = VGroup(callout_text, arrow)
        
        self.scene.play(
            Write(callout_text),
            Create(arrow),
            duration=duration
        )
        
        return callout_group
    
    def show_equation(self, latex_text, position=ORIGIN, font_size=48, color=BLACK, duration=2):
        """Shows mathematical equation with LaTeX and HIGH VISIBILITY"""
        equation = MathTex(latex_text, font_size=font_size, color=color).move_to(position)
        
        # Add stroke for whiteboard visibility
        if self.format_type == "whiteboard" or style.get_theme_type() == "whiteboard":
            stroke_width = font_size / 16
            equation.set_stroke(WHITE, width=stroke_width, opacity=0.9, background=True)
            equation.set_stroke(color, width=stroke_width/2, opacity=1.0)
        
        self.scene.play(Write(equation), duration=duration)
        return equation
    
    def show_step_by_step(self, equations, position=ORIGIN, duration=3):
        """Shows mathematical steps transforming one to another with HIGH VISIBILITY"""
        if not equations:
            return
        
        current_eq = MathTex(equations[0], font_size=48, color=BLACK).move_to(position)
        
        # Add stroke for visibility
        if self.format_type == "whiteboard" or style.get_theme_type() == "whiteboard":
            current_eq.set_stroke(WHITE, width=3, opacity=0.9, background=True)
            current_eq.set_stroke(BLACK, width=1.5, opacity=1.0)
        
        self.scene.play(Write(current_eq), duration=duration/len(equations))
        
        for i in range(1, len(equations)):
            next_eq = MathTex(equations[i], font_size=48, color=BLACK).move_to(position)
            
            # Add stroke to new equation
            if self.format_type == "whiteboard" or style.get_theme_type() == "whiteboard":
                next_eq.set_stroke(WHITE, width=3, opacity=0.9, background=True)
                next_eq.set_stroke(BLACK, width=1.5, opacity=1.0)
            
            self.scene.play(
                Transform(current_eq, next_eq),
                duration=duration/len(equations)
            )
        
        return current_eq
    
    def show_definition_box(self, term, definition, position=ORIGIN, duration=2):
        """Creates a definition box with term and explanation - HIGH CONTRAST"""
        # Create box with thick, dark border
        box = Rectangle(
            width=10, 
            height=4, 
            color=BLACK, 
            stroke_width=6,  # Much thicker border
            fill_opacity=0.1,
            fill_color=style.get_color("background")
        )
        box.move_to(position)
        
        # Create term and definition with high visibility
        term_text = self._create_high_visibility_text(
            term, 
            font_size=44, 
            color=style.get_color("red"),
            font_family=None  # FIXED: Use None for default font
        )
        
        # Handle long definitions
        if len(definition) > 60:
            def_text = Paragraph(
                definition, 
                font_size=32, 
                color=BLACK,
                alignment="center",
                font="Arial"
            )
        else:
            def_text = self._create_high_visibility_text(definition, font_size=32, color=BLACK)
        
        # Arrange text with more spacing
        term_text.move_to(box.get_center() + UP*1.0)
        def_text.move_to(box.get_center() + DOWN*0.4)
        
        def_box = VGroup(box, term_text, def_text)
        
        self.scene.play(
            Create(box),
            Write(term_text),
            duration=duration/2
        )
        self.scene.play(Write(def_text), duration=duration/2)
        
        return def_box
    
    def show_code_block(self, code_text, language="python", position=ORIGIN, duration=2):
        """Shows syntax-highlighted code block with HIGH CONTRAST"""
        code = Code(
            code_text,
            language=language,
            font="Consolas",
            font_size=32,  # Larger font for visibility
            background="window",
            style="default",  # Higher contrast than monokai
            background_stroke_width=4,
            background_stroke_color=BLACK
        ).move_to(position)
        
        self.scene.play(Write(code), duration=duration)
        return code
    
    def show_question(self, question_text, position=UP*2, font_size=44, color=None, duration=1.5):
        """Shows a question with question mark - HIGH VISIBILITY"""
        if color is None:
            color = style.get_color("warning")  # Dark orange/yellow
        
        question_mark = self._create_high_visibility_text(
            "?", 
            font_size=64, 
            color=color, 
            font_family=None  # FIXED: Use None for default font
        )
        question = self._create_high_visibility_text(
            question_text, 
            font_size=font_size, 
            color=color,
            font_family=None  # FIXED: Use None for default font
        )
        
        question.next_to(question_mark, RIGHT, buff=0.5)
        question_group = VGroup(question_mark, question)
        question_group.move_to(position)
        
        self.scene.play(
            Write(question_mark),
            Write(question),
            duration=duration
        )
        
        return question_group
    
    def show_answer(self, answer_text, position=ORIGIN, font_size=40, color=None, duration=1.5):
        """Shows an answer with checkmark - HIGH VISIBILITY"""
        if color is None:
            color = style.get_color("green")  # Dark green
        
        checkmark = self._create_high_visibility_text(
            "✓", 
            font_size=48, 
            color=color, 
            font_family=None  # FIXED: Use None for default font
        )
        answer = self._create_high_visibility_text(
            answer_text, 
            font_size=font_size, 
            color=BLACK,
            font_family=None  # FIXED: Use None for default font
        )
        
        answer.next_to(checkmark, RIGHT, buff=0.5)
        answer_group = VGroup(checkmark, answer)
        answer_group.move_to(position)
        
        self.scene.play(
            Write(checkmark),
            Write(answer),
            duration=duration
        )
        
        return answer_group
    
    def show_emphasis_text(self, text, position=ORIGIN, font_size=48, duration=1.5):
        """Shows text with emphasis animation - HIGH CONTRAST"""
        text_obj = self._create_high_visibility_text(
            text, 
            font_size=font_size, 
            color=style.get_color("red"),  # Start with dark red
            font_family=None  # FIXED: Use None for default font
        )
        text_obj.move_to(position)
        
        # Create emphasis effect with high contrast colors
        self.scene.play(
            Write(text_obj),
            text_obj.animate.scale(1.3).set_color(style.get_color("warning")),  # Dark orange
            duration=duration/2
        )
        self.scene.play(
            text_obj.animate.scale(1/1.3).set_color(style.get_color("red")),  # Back to dark red
            duration=duration/2
        )
        
        return text_obj
    
    def show_typewriter_text(self, text, position=ORIGIN, font_size=36, duration=2):
        """Shows text appearing character by character with HIGH VISIBILITY"""
        text_obj = self._create_high_visibility_text(
            text, 
            font_size=font_size, 
            color=BLACK,
            font_family=None  # FIXED: Use None for default font
        )
        text_obj.move_to(position)
        
        # Create typewriter effect
        self.scene.play(
            ShowIncreasingSubsets(text_obj),
            duration=duration
        )
        
        return text_obj
    
    def fade_text(self, text_obj, duration=1):
        """Fades out text object"""
        self.scene.play(FadeOut(text_obj), duration=duration)
    
    # NEW METHODS FOR ENHANCED WHITEBOARD FUNCTIONALITY
    
    def show_handwritten_text(self, text, position=ORIGIN, font_size=40, color=BLACK, duration=2):
        """Shows text that appears to be handwritten on whiteboard"""
        text_obj = self._create_high_visibility_text(
            text,
            font_size=font_size,
            color=color,
            font_family=None  # FIXED: Use None for default font
        )
        text_obj.move_to(position)
        
        # Create handwriting effect
        self.scene.play(
            Create(text_obj),  # Draw like handwriting
            duration=duration
        )
        
        return text_obj
    
    def show_marker_text(self, text, position=ORIGIN, font_size=44, color=BLACK, duration=1.5):
        """Shows bold marker-style text for whiteboard"""
        text_obj = self._create_high_visibility_text(
            text,
            font_size=font_size,
            color=color,
            font_family="Impact"
        )
        text_obj.move_to(position)
        
        # Add extra thick stroke for marker effect
        if self.format_type == "whiteboard" or style.get_theme_type() == "whiteboard":
            text_obj.set_stroke(WHITE, width=6, opacity=0.9, background=True)
            text_obj.set_stroke(color, width=3, opacity=1.0)
        
        self.scene.play(Write(text_obj), duration=duration)
        return text_obj
    
    def show_highlighted_text(self, text, position=ORIGIN, font_size=36, text_color=BLACK, highlight_color=None, duration=1.5):
        """Shows text with highlighting effect"""
        if highlight_color is None:
            highlight_color = style.get_color("highlight")
        
        # Create background highlight
        text_obj = self._create_high_visibility_text(text, font_size=font_size, color=text_color)
        text_obj.move_to(position)
        
        # Create highlight background
        highlight_bg = Rectangle(
            width=text_obj.width + 0.4,
            height=text_obj.height + 0.2,
            fill_color=highlight_color,
            fill_opacity=0.3,
            stroke_width=0
        )
        highlight_bg.move_to(text_obj.get_center())
        
        highlight_group = VGroup(highlight_bg, text_obj)
        
        # Animate highlight then text
        self.scene.play(FadeIn(highlight_bg), duration=duration/2)
        self.scene.play(Write(text_obj), duration=duration/2)
        
        return highlight_group
    
    def show_countdown_text(self, start_number=3, position=ORIGIN, font_size=80, duration=3):
        """Shows countdown with large, visible numbers"""
        for i in range(start_number, 0, -1):
            number_text = self._create_high_visibility_text(
                str(i),
                font_size=font_size,
                color=style.get_color("red"),
                font_family="Arial Black"
            )
            number_text.move_to(position)
            
            self.scene.play(
                Write(number_text),
                number_text.animate.scale(1.2),
                duration=duration/start_number/2
            )
            self.scene.play(
                FadeOut(number_text),
                duration=duration/start_number/2
            )
        
        # Show "GO!" or similar
        go_text = self._create_high_visibility_text(
            "GO!",
            font_size=font_size,
            color=style.get_color("green"),
            font_family="Arial Black"
        )
        go_text.move_to(position)
        
        self.scene.play(
            Write(go_text),
            go_text.animate.scale(1.3),
            duration=0.5
        )
        
        return go_text
    
    def create_text_with_custom_stroke(self, text, font_size=36, text_color=BLACK, stroke_color=WHITE, stroke_width=3):
        """Create text with custom stroke for maximum control"""
        text_obj = Text(
            text,
            font="Arial Black",
            font_size=font_size,
            color=text_color,
            weight=BOLD
        )
        
        # Apply custom stroke
        text_obj.set_stroke(stroke_color, width=stroke_width, opacity=0.9, background=True)
        text_obj.set_stroke(text_color, width=stroke_width/2, opacity=1.0)
        
        return text_obj
    
    def debug_text_visibility(self, test_text="VISIBILITY TEST", position=ORIGIN):
        """Create a test to verify text visibility"""
        test_colors = [BLACK, style.get_color("red"), style.get_color("blue"), style.get_color("green")]
        test_group = VGroup()
        
        for i, color in enumerate(test_colors):
            text_obj = self._create_high_visibility_text(
                f"{test_text} - {['BLACK', 'RED', 'BLUE', 'GREEN'][i]}",
                font_size=32,
                color=color
            )
            text_obj.move_to(position + UP * (1.5 - i * 0.8))
            test_group.add(text_obj)
            
            # Animate each test text
            self.scene.play(Write(text_obj), duration=0.5)
        
        return test_group