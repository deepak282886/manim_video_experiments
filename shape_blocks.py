from manim import *
import numpy as np

class ShapeBlocks:
    """LEGO blocks for arrows, boxes, icons, and geometric elements"""
    
    def __init__(self, scene):
        self.scene = scene
        
    def show_arrow(self, start_pos, end_pos, color=BLUE, duration=1, label=""):
        """Creates animated arrow between two points"""
        arrow = Arrow(start_pos, end_pos, color=color, buff=0.1)
        
        arrow_group = VGroup(arrow)
        
        if label:
            label_text = Text(label, font_size=20, color=color)
            label_text.next_to(arrow, UP, buff=0.1)
            arrow_group.add(label_text)
        
        self.scene.play(Create(arrow_group), duration=duration)
        return arrow_group
    
    def show_curved_arrow(self, start_obj, end_obj, color=BLUE, duration=1, label=""):
        """Creates curved arrow between two objects"""
        start_pos = start_obj.get_center()
        end_pos = end_obj.get_center()
        
        # Calculate control point for curve
        mid_point = (start_pos + end_pos) / 2
        control_point = mid_point + UP * 1.5
        
        # Create curved path
        curve = CurvedArrow(start_pos, end_pos, color=color)
        
        curve_group = VGroup(curve)
        
        if label:
            label_text = Text(label, font_size=20, color=color)
            label_text.move_to(control_point + UP*0.3)
            curve_group.add(label_text)
        
        self.scene.play(Create(curve_group), duration=duration)
        return curve_group
    
    def show_box(self, width=2, height=1, position=ORIGIN, color=BLUE, fill=False, duration=1, label=""):
        """Creates animated box/rectangle"""
        box = Rectangle(
            width=width,
            height=height,
            color=color,
            fill_opacity=0.3 if fill else 0,
            stroke_width=3
        ).move_to(position)
        
        box_group = VGroup(box)
        
        if label:
            label_text = Text(label, font_size=24).move_to(box.get_center())
            box_group.add(label_text)
        
        if fill:
            self.scene.play(DrawBorderThenFill(box_group), duration=duration)
        else:
            self.scene.play(Create(box_group), duration=duration)
        
        return box_group
    
    def show_circle(self, radius=1, position=ORIGIN, color=GREEN, fill=False, duration=1, label=""):
        """Creates animated circle"""
        circle = Circle(
            radius=radius,
            color=color,
            fill_opacity=0.3 if fill else 0,
            stroke_width=3
        ).move_to(position)
        
        circle_group = VGroup(circle)
        
        if label:
            label_text = Text(label, font_size=24).move_to(circle.get_center())
            circle_group.add(label_text)
        
        if fill:
            self.scene.play(DrawBorderThenFill(circle_group), duration=duration)
        else:
            self.scene.play(Create(circle_group), duration=duration)
        
        return circle_group
    
    def show_flowchart_box(self, text, position=ORIGIN, box_type="process", color=BLUE, duration=1):
        """Creates flowchart box with different shapes"""
        if box_type == "process":
            shape = Rectangle(width=3, height=1.5, color=color, stroke_width=3)
        elif box_type == "decision":
            # Diamond shape
            diamond_points = [UP, RIGHT, DOWN, LEFT]
            shape = Polygon(*diamond_points, color=color, stroke_width=3).scale(1.5)
        elif box_type == "start_end":
            # Rounded rectangle (using ellipse + rectangles)
            shape = RoundedRectangle(width=3, height=1.5, corner_radius=0.3, color=color, stroke_width=3)
        elif box_type == "data":
            # Parallelogram shape
            points = [LEFT*1.5 + DOWN*0.75, RIGHT*1.2 + DOWN*0.75, RIGHT*1.5 + UP*0.75, LEFT*1.2 + UP*0.75]
            shape = Polygon(*points, color=color, stroke_width=3)
        else:
            shape = Rectangle(width=3, height=1.5, color=color, stroke_width=3)
        
        shape.move_to(position)
        
        # Add text inside shape
        text_obj = Text(text, font_size=20)
        text_obj.move_to(shape.get_center())
        
        # Ensure text fits in shape
        if text_obj.width > shape.width * 0.8:
            text_obj.scale(shape.width * 0.8 / text_obj.width)
        
        flowchart_group = VGroup(shape, text_obj)
        
        self.scene.play(Create(shape), duration=duration/2)
        self.scene.play(Write(text_obj), duration=duration/2)
        
        return flowchart_group
    
    def show_connector_line(self, obj1, obj2, color=GRAY, duration=1):
        """Creates connecting line between two objects"""
        start_point = obj1.get_edge_center(RIGHT)
        end_point = obj2.get_edge_center(LEFT)
        
        line = Line(start_point, end_point, color=color, stroke_width=2)
        
        self.scene.play(Create(line), duration=duration)
        return line
    
    def show_icon_person(self, position=ORIGIN, scale=1, color=BLUE, duration=1):
        """Creates simple person icon"""
        # Head
        head = Circle(radius=0.3*scale, color=color, stroke_width=3)
        
        # Body
        body = Line(ORIGIN, DOWN*1.2*scale, color=color, stroke_width=3)
        
        # Arms
        arms = Line(LEFT*0.6*scale, RIGHT*0.6*scale, color=color, stroke_width=3)
        arms.shift(DOWN*0.4*scale)
        
        # Legs
        left_leg = Line(ORIGIN, LEFT*0.4*scale + DOWN*0.8*scale, color=color, stroke_width=3)
        right_leg = Line(ORIGIN, RIGHT*0.4*scale + DOWN*0.8*scale, color=color, stroke_width=3)
        left_leg.shift(DOWN*1.2*scale)
        right_leg.shift(DOWN*1.2*scale)
        
        person = VGroup(head, body, arms, left_leg, right_leg)
        person.move_to(position)
        
        self.scene.play(Create(person), duration=duration)
        return person
    
    def show_icon_house(self, position=ORIGIN, scale=1, color=GREEN, duration=1):
        """Creates simple house icon"""
        # Base
        base = Rectangle(width=2*scale, height=1.5*scale, color=color, stroke_width=3)
        
        # Roof
        roof_points = [LEFT*scale, UP*0.8*scale, RIGHT*scale]
        roof = Polygon(*roof_points, color=color, stroke_width=3)
        roof.shift(UP*0.75*scale)
        
        # Door
        door = Rectangle(width=0.4*scale, height=0.8*scale, color=color, stroke_width=2)
        door.shift(DOWN*0.35*scale)
        
        house = VGroup(base, roof, door)
        house.move_to(position)
        
        self.scene.play(Create(house), duration=duration)
        return house
    
    def show_icon_money(self, position=ORIGIN, scale=1, color=GREEN, duration=1):
        """Creates money/dollar sign icon"""
        # Circle background
        circle = Circle(radius=0.8*scale, color=color, stroke_width=3)
        
        # Dollar sign
        dollar = Text("$", font_size=int(48*scale), color=color, weight=BOLD)
        
        money = VGroup(circle, dollar)
        money.move_to(position)
        
        self.scene.play(Create(circle), duration=duration/2)
        self.scene.play(Write(dollar), duration=duration/2)
        
        return money
    
    def show_icon_chart(self, position=ORIGIN, scale=1, color=BLUE, duration=1):
        """Creates simple bar chart icon"""
        bars = VGroup()
        
        heights = [0.5*scale, 1*scale, 0.8*scale, 1.2*scale]
        for i, height in enumerate(heights):
            bar = Rectangle(
                width=0.3*scale,
                height=height,
                color=color,
                fill_opacity=0.7,
                stroke_width=2
            )
            bar.shift(RIGHT*(i-1.5)*0.4*scale + UP*(height/2 - 0.6*scale))
            bars.add(bar)
        
        bars.move_to(position)
        
        self.scene.play(Create(bars), duration=duration)
        return bars
    
    def show_grid(self, rows=3, cols=3, cell_size=1, position=ORIGIN, color=GRAY, duration=2):
        """Creates animated grid layout"""
        grid = VGroup()
        
        for row in range(rows):
            for col in range(cols):
                cell = Square(side_length=cell_size, color=color, stroke_width=1)
                cell.shift(
                    RIGHT * (col - cols/2 + 0.5) * cell_size +
                    UP * (rows/2 - row - 0.5) * cell_size
                )
                grid.add(cell)
        
        grid.move_to(position)
        
        self.scene.play(Create(grid), duration=duration)
        return grid
    
    def show_bracket(self, objects, direction="horizontal", color=BLUE, duration=1, label=""):
        """Creates bracket around group of objects"""
        if direction == "horizontal":
            brace = Brace(VGroup(*objects), DOWN, color=color)
        else:
            brace = Brace(VGroup(*objects), RIGHT, color=color)
        
        brace_group = VGroup(brace)
        
        if label:
            label_text = Text(label, font_size=24, color=color)
            if direction == "horizontal":
                label_text.next_to(brace, DOWN)
            else:
                label_text.next_to(brace, RIGHT)
            brace_group.add(label_text)
        
        self.scene.play(Create(brace_group), duration=duration)
        return brace_group
    
    def show_comparison_boxes(self, item1, item2, position=ORIGIN, duration=2):
        """Creates side-by-side comparison boxes"""
        # Left box
        left_box = Rectangle(width=3, height=2, color=BLUE, stroke_width=3)
        left_text = Text(item1, font_size=24)
        left_group = VGroup(left_box, left_text)
        left_group.shift(LEFT*2)
        
        # Right box  
        right_box = Rectangle(width=3, height=2, color=RED, stroke_width=3)
        right_text = Text(item2, font_size=24)
        right_group = VGroup(right_box, right_text)
        right_group.shift(RIGHT*2)
        
        # VS text
        vs_text = Text("VS", font_size=36, color=YELLOW, weight=BOLD)
        
        comparison = VGroup(left_group, vs_text, right_group)
        comparison.move_to(position)
        
        self.scene.play(Create(left_box), duration=duration/4)
        self.scene.play(Write(left_text), duration=duration/4)
        self.scene.play(Write(vs_text), duration=duration/4)
        self.scene.play(Create(right_box), duration=duration/4)
        self.scene.play(Write(right_text), duration=duration/4)
        
        return comparison
    
    def show_thought_bubble(self, text, character_pos, duration=2):
        """Creates thought bubble with text"""
        # Main bubble
        main_bubble = Ellipse(width=4, height=2.5, color=WHITE, fill_opacity=0.9, stroke_color=GRAY)
        main_bubble.shift(UP*2 + RIGHT*2)
        
        # Small connecting bubbles
        small_bubble1 = Circle(radius=0.2, color=WHITE, fill_opacity=0.9, stroke_color=GRAY)
        small_bubble2 = Circle(radius=0.1, color=WHITE, fill_opacity=0.9, stroke_color=GRAY)
        
        small_bubble1.move_to(character_pos + UP*0.8 + RIGHT*0.5)
        small_bubble2.move_to(character_pos + UP*1.2 + RIGHT*1)
        
        # Text inside bubble
        bubble_text = Text(text, font_size=20)
        bubble_text.move_to(main_bubble.get_center())
        
        thought_group = VGroup(main_bubble, small_bubble1, small_bubble2, bubble_text)
        
        self.scene.play(
            FadeIn(small_bubble2),
            FadeIn(small_bubble1),
            FadeIn(main_bubble),
            duration=duration/2
        )
        self.scene.play(Write(bubble_text), duration=duration/2)
        
        return thought_group