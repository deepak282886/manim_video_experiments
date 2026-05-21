from manim import *
import numpy as np
import random
from style_config import style

class WhiteboardBlocks:
    """LEGO blocks for whiteboard-style animations and effects - FIXED VERSION"""
    
    def __init__(self, scene):
        self.scene = scene
        self.whiteboard_elements = {}
        self.element_counter = 0
        
    def write_text_animated(self, text, position=ORIGIN, style="handwriting", 
                           font_size=28, color=BLACK, duration=1.5):
        """Create handwriting-style text animation with HIGH VISIBILITY - FIXED VERSION"""
        
        # Import style config properly
        from style_config import style as style_config
        
        # Get appropriate font for style with increased size for visibility
        font_config = style_config.get_font_config(style, "medium")
        
        # Ensure minimum font size for visibility
        final_font_size = max(font_size, 32)
        
        # FIXED: Handle None font family properly
        if font_config["family"] is None:
            # Use Manim default font - NO font parameter
            text_obj = Text(
                text,
                font_size=final_font_size,
                color=color,
                weight=BOLD  # Force bold for visibility
            ).move_to(position)
        else:
            # Use specified font family
            text_obj = Text(
                text,
                font=font_config["family"],
                font_size=final_font_size,
                color=color,
                weight=BOLD  # Force bold for visibility
            ).move_to(position)
        
        # Add white stroke outline for maximum contrast
        stroke_width = max(final_font_size / 16, 3)
        text_obj.set_stroke(WHITE, width=stroke_width, opacity=0.9, background=True)
        text_obj.set_stroke(color, width=stroke_width/2, opacity=1.0)
        
        # Apply handwriting animation based on style
        if style == "handwriting":
            self._animate_handwriting(text_obj, duration)
        elif style == "marker":
            self._animate_marker_writing(text_obj, duration)
        elif style == "chalk":
            self._animate_chalk_writing(text_obj, duration)
        else:
            # Default to progressive reveal
            self.scene.play(Write(text_obj), duration=duration)
        
        return text_obj
    
    def _animate_handwriting(self, text_obj, duration):
        """Animate text as if written by hand with better error handling"""
        
        # Ensure minimum duration to avoid division by zero
        duration = max(duration, 0.1)
        
        # Add slight irregularity to make it feel hand-drawn
        if hasattr(text_obj, 'submobjects') and len(text_obj.submobjects) > 0:
            # For multi-character text, animate each character
            char_count = max(len(text_obj.submobjects), 1)  # Prevent division by zero
            char_duration = max(duration / char_count, 0.05)  # Minimum 0.05 seconds per char
            
            animations = []
            for i, char in enumerate(text_obj.submobjects):
                # Add slight delay and variation
                delay = i * char_duration * 0.7
                
                # Ensure character animation has minimum duration
                char_anim_duration = max(char_duration, 0.1)
                
                char_anim = AnimationGroup(
                    Wait(delay),
                    Write(char, rate_func=rate_functions.ease_in_out_cubic, run_time=char_anim_duration),
                    lag_ratio=0
                )
                animations.append(char_anim)
            
            if animations:
                try:
                    self.scene.play(
                        AnimationGroup(*animations, lag_ratio=0.3),
                        duration=duration
                    )
                except Exception as e:
                    # Fallback to simple write if animation group fails
                    print(f"Handwriting animation failed, using simple write: {e}")
                    self.scene.play(Write(text_obj), duration=duration)
            else:
                # Fallback to simple write
                self.scene.play(Write(text_obj), duration=duration)
        else:
            # Single character or word
            self.scene.play(
                Write(text_obj, rate_func=rate_functions.ease_in_out_cubic),
                duration=duration
            )
    
    def _animate_marker_writing(self, text_obj, duration):
        """Animate text with marker-style bold strokes"""
        
        # Make text even bolder for marker effect
        current_stroke = getattr(text_obj, 'stroke_width', 3)
        text_obj.set_stroke(width=max(current_stroke, 4))
        
        self.scene.play(
            Write(text_obj, rate_func=rate_functions.ease_out_quart),
            duration=duration
        )
    
    def _animate_chalk_writing(self, text_obj, duration):
        """Animate text with chalk-style dusty effect"""
        
        # Add chalk texture effect
        current_stroke = getattr(text_obj, 'stroke_width', 4)
        text_obj.set_stroke(width=max(current_stroke, 5), opacity=0.95)
        
        # Create chalk dust particles
        particles = self._create_chalk_particles(text_obj.get_center())
        
        self.scene.play(
            Write(text_obj, rate_func=rate_functions.ease_in_out_sine),
            FadeIn(particles),
            duration=duration
        )
        
        # Fade out particles
        self.scene.play(FadeOut(particles), duration=0.5)
    
    def _create_chalk_particles(self, position):
        """Create small particle effects for chalk writing"""
        
        particles = VGroup()
        
        for _ in range(8):
            # Create small dots around the writing position
            offset_x = random.uniform(-0.5, 0.5)
            offset_y = random.uniform(-0.3, 0.3)
            
            particle = Dot(
                radius=0.02,
                color=WHITE,
                fill_opacity=0.6
            ).move_to(position + RIGHT * offset_x + UP * offset_y)
            
            particles.add(particle)
        
        return particles
    
    def connect_objects(self, start_obj, end_obj, style="arrow", color=BLACK, duration=1):
        """Draw connecting line or arrow between two objects"""
        
        start_point = start_obj.get_center()
        end_point = end_obj.get_center()
        
        return self.draw_connecting_line(start_point, end_point, style, color, duration)
    
    def draw_connecting_line(self, start_pos, end_pos, style="arrow", color=BLACK, duration=1):
        """Draw connecting line between two positions with thick, visible strokes"""
        
        if style == "arrow":
            connector = self._create_sketchy_arrow(start_pos, end_pos, color)
        elif style == "line":
            connector = self._create_sketchy_line(start_pos, end_pos, color)
        elif style == "curved":
            connector = self._create_curved_line(start_pos, end_pos, color)
        else:
            # Default straight line with thick stroke
            connector = Line(start_pos, end_pos, color=color, stroke_width=5)
        
        # Animate drawing
        self.scene.play(
            Create(connector, rate_func=rate_functions.ease_out_quart),
            duration=duration
        )
        
        return connector
    
    def _create_sketchy_arrow(self, start_pos, end_pos, color):
        """Create hand-drawn style arrow with thick stroke"""
        
        # Convert positions to numpy arrays
        start_pos = np.array(start_pos)
        end_pos = np.array(end_pos)
        
        # Main arrow line with slight curve
        mid_point = (start_pos + end_pos) / 2
        # Add slight curve by offsetting mid point
        curve_offset = np.random.uniform(-0.1, 0.1)
        control_point = mid_point + UP * curve_offset
        
        # Create curved arrow path with thick stroke
        arrow_path = CurvedArrow(
            start_pos, 
            end_pos,
            color=color,
            stroke_width=5,  # Thicker for visibility
            tip_length=0.25
        )
        
        # Add hand-drawn irregularity
        return self._add_hand_drawn_effect(arrow_path)
    
    def _create_sketchy_line(self, start_pos, end_pos, color):
        """Create hand-drawn style line with thick stroke"""
        
        line = Line(start_pos, end_pos, color=color, stroke_width=5)  # Thicker
        return self._add_hand_drawn_effect(line)
    
    def _create_curved_line(self, start_pos, end_pos, color):
        """Create curved connecting line with thick stroke"""
        
        # Convert to numpy arrays
        start_pos = np.array(start_pos)
        end_pos = np.array(end_pos)
        
        # Calculate control point for nice curve
        mid_point = (start_pos + end_pos) / 2
        direction = end_pos - start_pos
        perpendicular = np.array([-direction[1], direction[0], 0])
        
        # Normalize perpendicular vector safely
        perp_norm = np.linalg.norm(perpendicular)
        if perp_norm > 0:
            perpendicular = perpendicular / perp_norm
        else:
            perpendicular = UP
        
        control_point = mid_point + perpendicular * 0.5
        
        # Create quadratic bezier curve
        curve = VMobject()
        curve.set_points_as_corners([start_pos, control_point, end_pos])
        curve.make_smooth()
        curve.set_stroke(color=color, width=5)  # Thicker stroke
        
        return curve
    
    def _add_hand_drawn_effect(self, mobject, roughness=0.05):
        """Add slight irregularity to make shapes look hand-drawn"""
        
        if not hasattr(mobject, 'get_all_points'):
            return mobject
        
        try:
            points = mobject.get_all_points()
            
            # Add small random variations to points
            for i, point in enumerate(points):
                if i % 3 == 0:  # Only modify anchor points, not control points
                    variation = np.random.normal(0, roughness, 3)
                    variation[2] = 0  # Keep z-coordinate unchanged
                    points[i] += variation
            
            # Create new mobject with modified points
            new_mobject = mobject.copy()
            new_mobject.set_points(points)
            
            return new_mobject
        except Exception as e:
            # Return original if hand-drawn effect fails
            print(f"Hand-drawn effect failed: {e}")
            return mobject
    
    def draw_highlight_circle(self, target_obj, color=RED, duration=1, thickness=6):
        """Draw circle highlight around object with thick, visible stroke"""
        
        # Get bounding box of target object
        if hasattr(target_obj, 'get_center'):
            center = target_obj.get_center()
            
            # Calculate appropriate radius
            width = getattr(target_obj, 'width', 1)
            height = getattr(target_obj, 'height', 1)
            radius = max(width, height) * 0.7
        else:
            center = ORIGIN
            radius = 1
        
        return self.draw_circle_at_position(center, radius, color, duration, thickness)
    
    def draw_circle_at_position(self, position, radius, color=RED, duration=1, thickness=6):
        """Draw circle at specific position with thick stroke"""
        
        circle = Circle(radius=radius, color=color, stroke_width=thickness)
        circle.move_to(position)
        
        # Add hand-drawn effect
        circle = self._add_hand_drawn_effect(circle, roughness=0.03)
        
        # Animate drawing
        self.scene.play(
            Create(circle, rate_func=rate_functions.ease_out_cubic),
            duration=duration
        )
        
        return circle
    
    def draw_underline(self, target_obj, color=RED, duration=1, thickness=4):
        """Draw underline beneath object with thick stroke"""
        
        if hasattr(target_obj, 'get_bottom'):
            start_point = target_obj.get_bottom() + DOWN * 0.1
            width = getattr(target_obj, 'width', 2)
        else:
            start_point = ORIGIN + DOWN * 0.5
            width = 2
        
        end_point = start_point + RIGHT * width
        
        return self.draw_line_at_position(start_point, end_point, color, duration, thickness)
    
    def draw_line_at_position(self, start_pos, end_pos=None, color=RED, duration=1, thickness=4, width=None):
        """Draw line at specific position with thick stroke"""
        
        if end_pos is None and width is not None:
            # Draw horizontal line of specified width
            end_pos = start_pos + RIGHT * width
        elif end_pos is None:
            end_pos = start_pos + RIGHT * 2
        
        line = Line(start_pos, end_pos, color=color, stroke_width=thickness)
        
        # Add hand-drawn effect
        line = self._add_hand_drawn_effect(line, roughness=0.02)
        
        # Animate drawing
        self.scene.play(
            Create(line, rate_func=rate_functions.ease_out_quart),
            duration=duration
        )
        
        return line
    
    def sketch_shape(self, shape_type, position=ORIGIN, size=[2, 1], color=BLACK, 
                    style="rough", duration=1.5):
        """Sketch basic shapes with hand-drawn style and thick strokes"""
        
        if shape_type == "rectangle":
            shape = self._sketch_rectangle(position, size, color, style)
        elif shape_type == "circle":
            radius = size[0] if isinstance(size, list) else size
            shape = self._sketch_circle(position, radius, color, style)
        elif shape_type == "triangle":
            shape = self._sketch_triangle(position, size, color, style)
        elif shape_type == "diamond":
            shape = self._sketch_diamond(position, size, color, style)
        else:
            # Default to rectangle
            shape = self._sketch_rectangle(position, size, color, style)
        
        # Animate sketching
        self.scene.play(
            Create(shape, rate_func=rate_functions.ease_in_out_cubic),
            duration=duration
        )
        
        return shape
    
    def _sketch_rectangle(self, position, size, color, style):
        """Create sketchy rectangle with thick stroke"""
        
        # Handle size parameter properly
        if isinstance(size, list) and len(size) >= 2:
            width, height = float(size[0]), float(size[1])
        elif isinstance(size, (int, float)):
            width = height = float(size)
        else:
            width, height = 2.0, 1.0  # Default values
        
        rect = Rectangle(width=width, height=height, color=color, stroke_width=5)  # Thicker
        rect.move_to(position)
        
        if style == "rough":
            rect = self._add_hand_drawn_effect(rect, roughness=0.08)
        elif style == "sketchy":
            rect = self._add_sketchy_lines(rect)
        
        return rect
    
    def _sketch_circle(self, position, radius, color, style):
        """Create sketchy circle with thick stroke"""
        
        circle = Circle(radius=radius, color=color, stroke_width=5)  # Thicker
        circle.move_to(position)
        
        if style == "rough":
            circle = self._add_hand_drawn_effect(circle, roughness=0.06)
        elif style == "sketchy":
            # Create multiple overlapping circles for sketchy effect
            sketchy_circles = VGroup()
            for i in range(3):
                offset = np.random.uniform(-0.05, 0.05, 3)
                offset[2] = 0
                sketchy_circle = circle.copy().shift(offset)
                sketchy_circle.set_stroke(opacity=0.4)
                sketchy_circles.add(sketchy_circle)
            sketchy_circles.add(circle)
            return sketchy_circles
        
        return circle
    
    def _sketch_triangle(self, position, size, color, style):
        """Create sketchy triangle with thick stroke"""
        
        height = size[1] if isinstance(size, list) else size
        width = size[0] if isinstance(size, list) else size
        
        points = [
            position + UP * height/2,
            position + DOWN * height/2 + LEFT * width/2,
            position + DOWN * height/2 + RIGHT * width/2
        ]
        
        triangle = Polygon(*points, color=color, stroke_width=5)  # Thicker
        
        if style == "rough":
            triangle = self._add_hand_drawn_effect(triangle, roughness=0.08)
        
        return triangle
    
    def _sketch_diamond(self, position, size, color, style):
        """Create sketchy diamond with thick stroke"""
        
        width, height = size if isinstance(size, list) else [size, size]
        
        points = [
            position + UP * height/2,
            position + RIGHT * width/2,
            position + DOWN * height/2,
            position + LEFT * width/2
        ]
        
        diamond = Polygon(*points, color=color, stroke_width=5)  # Thicker
        
        if style == "rough":
            diamond = self._add_hand_drawn_effect(diamond, roughness=0.08)
        
        return diamond
    
    def _add_sketchy_lines(self, shape):
        """Add multiple overlapping lines for sketchy effect"""
        
        if not hasattr(shape, 'get_all_points'):
            return shape
        
        sketchy_group = VGroup()
        
        # Add original shape
        sketchy_group.add(shape)
        
        # Add 2-3 slightly offset copies with lower opacity
        for i in range(2):
            offset = np.random.uniform(-0.03, 0.03, 3)
            offset[2] = 0
            sketchy_copy = shape.copy().shift(offset)
            sketchy_copy.set_stroke(opacity=0.3)
            sketchy_group.add(sketchy_copy)
        
        return sketchy_group
    
    def draw_arrow_path(self, points, style="smooth", color=BLACK, duration=2):
        """Draw arrow following a path of points with thick stroke"""
        
        if len(points) < 2:
            return None
        
        # Convert points to Manim coordinates if needed
        manim_points = []
        for point in points:
            if isinstance(point, (list, tuple)):
                manim_points.append([point[0], point[1], 0])
            else:
                manim_points.append(point)
        
        # Create path
        if style == "smooth":
            path = VMobject()
            path.set_points_as_corners(manim_points)
            path.make_smooth()
        elif style == "sketchy":
            path = VMobject()
            path.set_points_as_corners(manim_points)
            path = self._add_hand_drawn_effect(path, roughness=0.05)
        else:
            # Straight lines between points
            path = VMobject()
            path.set_points_as_corners(manim_points)
        
        path.set_stroke(color=color, width=5)  # Thicker stroke
        
        # Add arrow tip at the end
        if len(manim_points) >= 2:
            direction = np.array(manim_points[-1]) - np.array(manim_points[-2])
            direction_norm = np.linalg.norm(direction)
            
            if direction_norm > 0:
                direction = direction / direction_norm
            else:
                direction = RIGHT
            
            arrow_tip = Triangle(color=color, fill_opacity=1)
            arrow_tip.scale(0.15)  # Slightly larger tip
            arrow_tip.rotate(np.arctan2(direction[1], direction[0]))
            arrow_tip.move_to(manim_points[-1])
            
            arrow_group = VGroup(path, arrow_tip)
        else:
            arrow_group = path
        
        # Animate drawing
        self.scene.play(
            Create(arrow_group, rate_func=rate_functions.ease_out_cubic),
            duration=duration
        )
        
        return arrow_group
    
    def erase_element(self, target_obj, style="fade", duration=1):
        """Erase element with specified style"""
        
        if style == "fade":
            self.scene.play(FadeOut(target_obj), duration=duration)
        
        elif style == "wipe":
            # Create wiping effect
            eraser_color = self.get_whiteboard_eraser_color()
            
            # Get object dimensions safely
            obj_width = getattr(target_obj, 'width', 2)
            eraser = Rectangle(
                width=obj_width * 1.2,
                height=0.4,  # Slightly thicker eraser
                color=eraser_color,
                fill_opacity=1
            )
            
            # Get positions safely
            if hasattr(target_obj, 'get_left') and hasattr(target_obj, 'get_right'):
                start_pos = target_obj.get_left() + LEFT * 0.5
                end_pos = target_obj.get_right() + RIGHT * 0.5
            else:
                start_pos = LEFT * 2
                end_pos = RIGHT * 2
            
            eraser.move_to(start_pos)
            
            self.scene.play(
                eraser.animate.move_to(end_pos),
                FadeOut(target_obj),
                duration=duration
            )
            self.scene.remove(eraser)
        
        elif style == "dissolve":
            # Create dissolving effect with particles
            particles = self._create_dissolve_particles(target_obj)
            
            self.scene.play(
                FadeOut(target_obj),
                FadeIn(particles),
                duration=duration/2
            )
            self.scene.play(
                FadeOut(particles),
                duration=duration/2
            )
        
        else:
            # Default fade
            self.scene.play(FadeOut(target_obj), duration=duration)
    
    def _create_dissolve_particles(self, target_obj):
        """Create particle effect for dissolving"""
        
        particles = VGroup()
        center = getattr(target_obj, 'get_center', lambda: ORIGIN)()
        
        for _ in range(15):
            offset_x = random.uniform(-1, 1)
            offset_y = random.uniform(-1, 1)
            
            particle = Dot(
                radius=0.03,
                color=GRAY,
                fill_opacity=0.5
            ).move_to(center + RIGHT * offset_x + UP * offset_y)
            
            particles.add(particle)
        
        return particles
    
    def get_whiteboard_eraser_color(self):
        """Get the eraser color for whiteboard animations"""
        from style_config import style as style_config
        return style_config.get_color("eraser")
    
    def clear_whiteboard(self, style="instant", duration=0.5):
        """Clear entire whiteboard - FIXED VERSION"""
        
        if style == "instant":
            self.scene.clear()
        
        elif style == "wipe":
            # Create large eraser that wipes across screen
            eraser_color = self.get_whiteboard_eraser_color()
            eraser = Rectangle(
                width=config.frame_width * 2,
                height=config.frame_height,
                color=eraser_color,
                fill_opacity=1
            )
            eraser.move_to(LEFT * config.frame_width)
            
            self.scene.play(
                eraser.animate.move_to(RIGHT * config.frame_width),
                duration=duration
            )
            self.scene.clear()
            self.scene.remove(eraser)
        
        elif style == "fade":
            # FIXED: Use Group instead of VGroup to handle mixed object types
            try:
                if len(self.scene.mobjects) > 0:
                    # Filter for VMobjects only for VGroup
                    vmobjects = [obj for obj in self.scene.mobjects if isinstance(obj, VMobject)]
                    mobjects = [obj for obj in self.scene.mobjects if isinstance(obj, Mobject) and not isinstance(obj, VMobject)]
                    
                    animations = []
                    
                    # Fade VMobjects
                    if vmobjects:
                        vgroup = VGroup(*vmobjects)
                        animations.append(FadeOut(vgroup))
                    
                    # Fade regular Mobjects
                    if mobjects:
                        for mob in mobjects:
                            animations.append(FadeOut(mob))
                    
                    # Play all fade animations together
                    if animations:
                        self.scene.play(*animations, duration=duration)
                
                self.scene.clear()
                
            except Exception as e:
                print(f"Fade clear failed, using instant clear: {e}")
                self.scene.clear()
        
        # Clear tracking dictionary
        self.whiteboard_elements.clear()
    
    def create_whiteboard_grid(self, rows=10, cols=10, opacity=0.1, color=LIGHT_GRAY):
        """Create subtle grid lines on whiteboard"""
        
        grid_lines = VGroup()
        
        # Vertical lines
        for i in range(cols + 1):
            x = -config.frame_width/2 + i * config.frame_width/cols
            line = Line(
                [x, -config.frame_height/2, 0],
                [x, config.frame_height/2, 0],
                color=color,
                stroke_width=1,
                stroke_opacity=opacity
            )
            grid_lines.add(line)
        
        # Horizontal lines
        for i in range(rows + 1):
            y = -config.frame_height/2 + i * config.frame_height/rows
            line = Line(
                [-config.frame_width/2, y, 0],
                [config.frame_width/2, y, 0],
                color=color,
                stroke_width=1,
                stroke_opacity=opacity
            )
            grid_lines.add(line)
        
        self.scene.add(grid_lines)
        return grid_lines
    
    def add_whiteboard_margin(self, margin_size=0.5, color=LIGHT_GRAY):
        """Add margin indicators to whiteboard"""
        
        margin_lines = VGroup()
        
        # Left margin
        left_margin = Line(
            [-config.frame_width/2 + margin_size, -config.frame_height/2, 0],
            [-config.frame_width/2 + margin_size, config.frame_height/2, 0],
            color=color,
            stroke_width=2,
            stroke_opacity=0.3
        )
        margin_lines.add(left_margin)
        
        # Right margin
        right_margin = Line(
            [config.frame_width/2 - margin_size, -config.frame_height/2, 0],
            [config.frame_width/2 - margin_size, config.frame_height/2, 0],
            color=color,
            stroke_width=2,
            stroke_opacity=0.3
        )
        margin_lines.add(right_margin)
        
        self.scene.add(margin_lines)
        return margin_lines
    
    # NEW METHODS FOR ENHANCED WHITEBOARD FUNCTIONALITY
    
    def create_whiteboard_title(self, title_text, position=UP*3, style="marker"):
        """Create a whiteboard-style title with maximum visibility"""
        return self.write_text_animated(
            text=title_text,
            position=position,
            style=style,
            font_size=56,  # Large for titles
            color=BLACK,
            duration=2
        )
    
    def create_bullet_list(self, items, start_position=ORIGIN, spacing=0.8):
        """Create a bullet list with hand-drawn bullets"""
        bullet_group = VGroup()
        
        for i, item in enumerate(items):
            # Create bullet point
            bullet_pos = start_position + DOWN * (i * spacing)
            bullet = self.draw_circle_at_position(
                position=bullet_pos + LEFT * 2,
                radius=0.05,
                color=BLACK,
                duration=0.3,
                thickness=3
            )
            
            # Create text
            text = self.write_text_animated(
                text=item,
                position=bullet_pos + LEFT * 1.5,
                style="handwriting",
                font_size=32,
                color=BLACK,
                duration=1
            )
            
            bullet_group.add(bullet, text)
        
        return bullet_group
    
    def draw_whiteboard_frame(self, thickness=8, color=BLACK, margin=0.5):
        """Draw a frame around the whiteboard"""
        frame = Rectangle(
            width=config.frame_width - margin,
            height=config.frame_height - margin,
            color=color,
            stroke_width=thickness
        )
        
        self.scene.play(Create(frame), duration=2)
        return frame
    
    def create_step_numbers(self, positions, start_number=1, style="circle"):
        """Create numbered steps on whiteboard"""
        numbers = VGroup()
        
        for i, pos in enumerate(positions):
            number = start_number + i
            
            if style == "circle":
                circle = Circle(radius=0.3, color=BLACK, stroke_width=4)
                circle.move_to(pos)
                
                num_text = Text(str(number), font_size=32, color=BLACK, weight=BOLD)
                num_text.move_to(pos)
                
                step_group = VGroup(circle, num_text)
                
            elif style == "box":
                box = Square(side_length=0.6, color=BLACK, stroke_width=4)
                box.move_to(pos)
                
                num_text = Text(str(number), font_size=32, color=BLACK, weight=BOLD)
                num_text.move_to(pos)
                
                step_group = VGroup(box, num_text)
            
            else:
                # Just number
                step_group = Text(str(number), font_size=40, color=BLACK, weight=BOLD)
                step_group.move_to(pos)
            
            self.scene.play(Create(step_group), duration=0.8)
            numbers.add(step_group)
        
        return numbers
    
    def debug_whiteboard_objects(self):
        """Debug method to show all objects on whiteboard"""
        print("\n" + "="*50)
        print("WHITEBOARD DEBUG - CURRENT OBJECTS")
        print("="*50)
        
        for i, obj in enumerate(self.scene.mobjects):
            obj_type = type(obj).__name__
            obj_class = "VMobject" if isinstance(obj, VMobject) else "Mobject"
            print(f"  {i:2d}: {obj_type:15} ({obj_class})")
        
        print(f"\nTotal objects: {len(self.scene.mobjects)}")
        print(f"Whiteboard elements tracked: {len(self.whiteboard_elements)}")
        print("="*50)
    
    def safe_clear_all(self):
        """Safe method to clear all objects regardless of type"""
        try:
            # Method 1: Try individual removal
            while self.scene.mobjects:
                obj = self.scene.mobjects[0]
                self.scene.remove(obj)
            
            # Method 2: Force clear
            self.scene.mobjects.clear()
            
            # Clear tracking
            self.whiteboard_elements.clear()
            
            print("✅ Whiteboard cleared successfully")
            
        except Exception as e:
            print(f"⚠️ Error during clear: {e}")
            # Force clear as last resort
            self.scene.mobjects = []
            self.whiteboard_elements.clear()
    
    def create_drawing_effect(self, path_points, color=BLACK, thickness=4, duration=2):
        """Create continuous drawing effect along a path"""
        if len(path_points) < 2:
            return None
        
        # Convert points to numpy arrays
        points = [np.array(p) if not isinstance(p, np.ndarray) else p for p in path_points]
        
        # Create path
        path = VMobject()
        path.set_points_as_corners(points)
        path.set_stroke(color=color, width=thickness)
        
        # Add slight hand-drawn effect
        path = self._add_hand_drawn_effect(path, roughness=0.03)
        
        # Animate drawing
        self.scene.play(
            Create(path, rate_func=rate_functions.ease_in_out_cubic),
            duration=duration
        )
        
        return path
    
    def add_whiteboard_shadow(self, mobject, offset=[0.1, -0.1, 0], opacity=0.3):
        """Add subtle shadow effect to whiteboard elements"""
        if not hasattr(mobject, 'copy'):
            return mobject
        
        try:
            shadow = mobject.copy()
            shadow.shift(offset)
            shadow.set_fill(opacity=opacity, color=GRAY)
            shadow.set_stroke(opacity=opacity, color=GRAY)
            
            # Create group with shadow behind original
            shadow_group = VGroup(shadow, mobject)
            return shadow_group
            
        except Exception as e:
            print(f"Shadow effect failed: {e}")
            return mobject
    
    def create_whiteboard_pointer(self, position, style="arrow", color=RED, duration=1):
        """Create a pointer to highlight something on whiteboard"""
        if style == "arrow":
            pointer = Triangle(color=color, fill_opacity=0.8)
            pointer.scale(0.2)
            pointer.rotate(PI/2)  # Point down
            pointer.move_to(position + UP * 0.5)
            
            # Animate pointing
            self.scene.play(
                FadeIn(pointer),
                pointer.animate.move_to(position + UP * 0.2),
                duration=duration
            )
            
        elif style == "circle":
            pointer = self.draw_circle_at_position(
                position=position,
                radius=0.8,
                color=color,
                duration=duration,
                thickness=5
            )
            
        elif style == "hand":
            # Simple hand pointer using text
            pointer = Text("👆", font_size=40)
            pointer.move_to(position + UP * 0.8 + RIGHT * 0.3)
            
            self.scene.play(FadeIn(pointer), duration=duration)
        
        return pointer
    
    def animate_whiteboard_reveal(self, mobject, style="draw", duration=1.5):
        """Animate revealing elements on whiteboard"""
        if style == "draw":
            return self.scene.play(Create(mobject), duration=duration)
        elif style == "write":
            return self.scene.play(Write(mobject), duration=duration)
        elif style == "fade":
            return self.scene.play(FadeIn(mobject), duration=duration)
        elif style == "grow":
            return self.scene.play(GrowFromCenter(mobject), duration=duration)
        elif style == "slide":
            # Slide in from left
            mobject.shift(LEFT * config.frame_width)
            return self.scene.play(
                mobject.animate.shift(RIGHT * config.frame_width),
                duration=duration
            )
        else:
            return self.scene.play(Create(mobject), duration=duration)
    
    def create_whiteboard_background(self, color=WHITE, grid=False, margin_lines=False):
        """Set up whiteboard background with optional grid and margins"""
        # Set background color
        background = FullScreenRectangle(color=color, fill_opacity=1)
        self.scene.add(background)
        
        elements = VGroup(background)
        
        # Add grid if requested
        if grid:
            grid_lines = self.create_whiteboard_grid()
            elements.add(grid_lines)
        
        # Add margin lines if requested
        if margin_lines:
            margins = self.add_whiteboard_margin()
            elements.add(margins)
        
        return elements
    
    def save_whiteboard_element(self, element, name):
        """Save an element for later reference"""
        self.whiteboard_elements[name] = element
        return element
    
    def get_whiteboard_element(self, name):
        """Retrieve a saved element by name"""
        return self.whiteboard_elements.get(name, None)
    
    def remove_whiteboard_element(self, name, animate=True, duration=1):
        """Remove a saved element by name"""
        element = self.whiteboard_elements.get(name)
        if element:
            if animate:
                self.scene.play(FadeOut(element), duration=duration)
            else:
                self.scene.remove(element)
            del self.whiteboard_elements[name]
        return element
    
    def create_whiteboard_section_divider(self, position, width=8, style="line", color=GRAY):
        """Create section dividers on whiteboard"""
        if style == "line":
            divider = Line(
                start=position + LEFT * width/2,
                end=position + RIGHT * width/2,
                color=color,
                stroke_width=2
            )
        elif style == "dashed":
            # Create dashed line effect
            segments = []
            num_segments = 10
            segment_length = width / (num_segments * 2)
            
            for i in range(num_segments):
                start_x = -width/2 + i * 2 * segment_length
                end_x = start_x + segment_length
                
                segment = Line(
                    start=position + RIGHT * start_x,
                    end=position + RIGHT * end_x,
                    color=color,
                    stroke_width=2
                )
                segments.append(segment)
            
            divider = VGroup(*segments)
        
        self.scene.play(Create(divider), duration=1)
        return divider
    
    def highlight_whiteboard_area(self, center, width=3, height=2, color=YELLOW, opacity=0.2, duration=1):
        """Highlight a rectangular area on whiteboard"""
        highlight = Rectangle(
            width=width,
            height=height,
            color=color,
            fill_opacity=opacity,
            stroke_width=3,
            stroke_color=color
        )
        highlight.move_to(center)
        
        self.scene.play(FadeIn(highlight), duration=duration)
        return highlight
    
    def create_thought_bubble(self, text, position, tail_direction=DOWN+LEFT):
        """Create a thought bubble for whiteboard content"""
        # Main bubble
        bubble = Ellipse(width=4, height=2.5, color=BLACK, stroke_width=3)
        bubble.move_to(position)
        
        # Small bubbles for tail
        small_bubble1 = Circle(radius=0.15, color=BLACK, stroke_width=2)
        small_bubble2 = Circle(radius=0.1, color=BLACK, stroke_width=2)
        
        # Position small bubbles
        small_bubble1.move_to(position + tail_direction * 0.8)
        small_bubble2.move_to(position + tail_direction * 1.3)
        
        # Text inside bubble
        bubble_text = Text(text, font_size=24, color=BLACK)
        bubble_text.move_to(position)
        
        # Group everything
        thought_group = VGroup(bubble, small_bubble1, small_bubble2, bubble_text)
        
        # Animate appearance
        self.scene.play(Create(bubble), duration=1)
        self.scene.play(Create(small_bubble1), Create(small_bubble2), duration=0.5)
        self.scene.play(Write(bubble_text), duration=1)
        
        return thought_group
    
    def get_whiteboard_stats(self):
        """Get statistics about current whiteboard state"""
        stats = {
            'total_objects': len(self.scene.mobjects),
            'vmobjects': len([obj for obj in self.scene.mobjects if isinstance(obj, VMobject)]),
            'mobjects': len([obj for obj in self.scene.mobjects if isinstance(obj, Mobject) and not isinstance(obj, VMobject)]),
            'tracked_elements': len(self.whiteboard_elements),
            'object_types': {}
        }
        
        # Count object types
        for obj in self.scene.mobjects:
            obj_type = type(obj).__name__
            stats['object_types'][obj_type] = stats['object_types'].get(obj_type, 0) + 1
        
        return stats