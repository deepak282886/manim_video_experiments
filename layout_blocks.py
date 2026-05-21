from manim import *
import numpy as np

class LayoutBlocks:
    """LEGO blocks for positioning, alignment, and scene composition"""
    
    def __init__(self, scene):
        self.scene = scene
        
    def arrange_in_grid(self, objects, rows, cols, spacing=1, position=ORIGIN):
        """Arranges objects in a grid layout"""
        grid_group = VGroup()
        
        for i, obj in enumerate(objects[:rows*cols]):
            row = i // cols
            col = i % cols
            
            x_pos = (col - cols/2 + 0.5) * spacing
            y_pos = (rows/2 - row - 0.5) * spacing
            
            obj.move_to([x_pos, y_pos, 0])
            grid_group.add(obj)
        
        grid_group.move_to(position)
        return grid_group
    
    def arrange_in_circle(self, objects, radius=3, position=ORIGIN):
        """Arranges objects in a circle"""
        circle_group = VGroup()
        n_objects = len(objects)
        
        for i, obj in enumerate(objects):
            angle = i * TAU / n_objects
            x_pos = radius * np.cos(angle)
            y_pos = radius * np.sin(angle)
            
            obj.move_to([x_pos, y_pos, 0])
            circle_group.add(obj)
        
        circle_group.move_to(position)
        return circle_group
    
    def create_title_layout(self, title, subtitle="", duration=2):
        """Creates standard title layout at top of screen"""
        title_obj = Text(title, font_size=48, color=BLUE, weight=BOLD)
        title_obj.move_to(UP * 3)
        
        layout_group = VGroup(title_obj)
        
        self.scene.play(Write(title_obj), duration=duration/2)
        
        if subtitle:
            subtitle_obj = Text(subtitle, font_size=32, color=LIGHT_GRAY)
            subtitle_obj.next_to(title_obj, DOWN, buff=0.3)
            layout_group.add(subtitle_obj)
            self.scene.play(Write(subtitle_obj), duration=duration/2)
        
        return layout_group
    
    def create_two_column_layout(self, left_content, right_content, position=ORIGIN, duration=2):
        """Creates two-column layout"""
        # Create invisible divider
        divider = Line(UP*3, DOWN*3, color=GRAY, stroke_width=1, stroke_opacity=0.3)
        
        # Position content
        left_group = VGroup(*left_content) if isinstance(left_content, list) else left_content
        right_group = VGroup(*right_content) if isinstance(right_content, list) else right_content
        
        left_group.move_to(LEFT*3)
        right_group.move_to(RIGHT*3)
        
        layout = VGroup(left_group, divider, right_group)
        layout.move_to(position)
        
        self.scene.play(
            FadeIn(left_group),
            Create(divider),
            FadeIn(right_group),
            duration=duration
        )
        
        return layout
    
    def create_timeline_layout(self, events, position=ORIGIN, duration=3):
        """Creates horizontal timeline with events"""
        # Main timeline line
        timeline = Line(LEFT*5, RIGHT*5, color=BLUE, stroke_width=4)
        timeline.move_to(position)
        
        timeline_group = VGroup(timeline)
        
        # Add events
        n_events = len(events)
        for i, event in enumerate(events):
            # Event marker
            marker_x = -5 + (10 * i / (n_events - 1)) if n_events > 1 else 0
            marker = Circle(radius=0.1, color=BLUE, fill_opacity=1)
            marker.move_to([marker_x, position[1], 0])
            
            # Event text
            event_text = Text(event, font_size=20)
            event_text.next_to(marker, UP, buff=0.3)
            
            timeline_group.add(marker, event_text)
        
        # Animate timeline creation
        self.scene.play(Create(timeline), duration=duration/3)
        
        # Animate events appearing
        for i in range(1, len(timeline_group), 2):  # Skip timeline, get marker and text pairs
            marker = timeline_group[i]
            text = timeline_group[i+1]
            self.scene.play(
                GrowFromCenter(marker),
                Write(text),
                duration=duration/(2*n_events)
            )
        
        return timeline_group
    
    def create_step_layout(self, steps, position=ORIGIN, duration=3):
        """Creates step-by-step vertical layout"""
        step_group = VGroup()
        
        for i, step in enumerate(steps):
            # Step number circle
            step_circle = Circle(radius=0.3, color=BLUE, fill_opacity=1)
            step_number = Text(str(i+1), font_size=24, color=WHITE)
            step_marker = VGroup(step_circle, step_number)
            
            # Step text
            step_text = Text(step, font_size=24)
            step_text.next_to(step_marker, RIGHT, buff=0.5)
            
            # Step line
            step_line = VGroup(step_marker, step_text)
            step_line.shift(DOWN * i * 1.2)
            
            step_group.add(step_line)
        
        step_group.move_to(position)
        
        # Animate steps appearing
        for step_line in step_group:
            self.scene.play(FadeIn(step_line), duration=duration/len(steps))
        
        return step_group
    
    def create_center_focus_layout(self, center_object, surrounding_objects, radius=2.5, duration=2):
        """Creates layout with center object and surrounding elements"""
        # Position center object
        center_object.move_to(ORIGIN)
        
        # Arrange surrounding objects in circle
        n_objects = len(surrounding_objects)
        for i, obj in enumerate(surrounding_objects):
            angle = i * TAU / n_objects
            x_pos = radius * np.cos(angle)
            y_pos = radius * np.sin(angle)
            obj.move_to([x_pos, y_pos, 0])
        
        layout_group = VGroup(center_object, *surrounding_objects)
        
        # Animate center first, then surrounding
        self.scene.play(FadeIn(center_object), duration=duration/3)
        self.scene.play(
            AnimationGroup(
                *[FadeIn(obj) for obj in surrounding_objects],
                lag_ratio=0.2
            ),
            duration=duration*2/3
        )
        
        return layout_group
    
    def create_hierarchy_tree(self, root_text, children_texts, position=ORIGIN, duration=3):
        """Creates tree hierarchy layout"""
        # Root node
        root_box = Rectangle(width=2, height=0.8, color=BLUE, fill_opacity=0.3)
        root_label = Text(root_text, font_size=20)
        root_node = VGroup(root_box, root_label)
        root_node.move_to(position + UP*2)
        
        tree_group = VGroup(root_node)
        
        # Child nodes
        n_children = len(children_texts)
        for i, child_text in enumerate(children_texts):
            child_box = Rectangle(width=1.8, height=0.6, color=GREEN, fill_opacity=0.3)
            child_label = Text(child_text, font_size=16)
            child_node = VGroup(child_box, child_label)
            
            # Position child
            x_offset = (i - n_children/2 + 0.5) * 2.5
            child_node.move_to(position + DOWN*1 + RIGHT*x_offset)
            
            # Connect to parent
            connector = Line(
                root_node.get_center() + DOWN*0.4,
                child_node.get_center() + UP*0.3,
                color=GRAY
            )
            
            tree_group.add(connector, child_node)
        
        # Animate tree creation
        self.scene.play(FadeIn(root_node), duration=duration/4)
        
        # Animate connections and children
        for i in range(1, len(tree_group), 2):  # Skip root, get connector and child pairs
            connector = tree_group[i]
            child = tree_group[i+1]
            self.scene.play(
                Create(connector),
                FadeIn(child),
                duration=duration/(2*n_children)
            )
        
        return tree_group
    
    def create_before_after_layout(self, before_content, after_content, position=ORIGIN, duration=3):
        """Creates before/after comparison layout"""
        # Labels
        before_label = Text("BEFORE", font_size=32, color=RED, weight=BOLD)
        after_label = Text("AFTER", font_size=32, color=GREEN, weight=BOLD)
        
        # Content positioning
        before_group = VGroup(before_label)
        after_group = VGroup(after_label)
        
        if isinstance(before_content, list):
            before_group.add(*before_content)
        else:
            before_group.add(before_content)
            
        if isinstance(after_content, list):
            after_group.add(*after_content)
        else:
            after_group.add(after_content)
        
        before_group.arrange(DOWN, buff=0.5)
        after_group.arrange(DOWN, buff=0.5)
        
        before_group.move_to(LEFT*3)
        after_group.move_to(RIGHT*3)
        
        # Arrow between them
        arrow = Arrow(LEFT*1.5, RIGHT*1.5, color=YELLOW, stroke_width=6)
        
        layout = VGroup(before_group, arrow, after_group)
        layout.move_to(position)
        
        # Animate
        self.scene.play(FadeIn(before_group), duration=duration/3)
        self.scene.play(Create(arrow), duration=duration/3)
        self.scene.play(FadeIn(after_group), duration=duration/3)
        
        return layout
    
    def align_objects(self, objects, direction="horizontal", spacing=1, position=ORIGIN):
        """Aligns objects horizontally or vertically"""
        aligned_group = VGroup(*objects)
        
        if direction == "horizontal":
            aligned_group.arrange(RIGHT, buff=spacing)
        else:
            aligned_group.arrange(DOWN, buff=spacing)
        
        aligned_group.move_to(position)
        return aligned_group
    
    def create_margin_layout(self, content, margin=1):
        """Creates content with margins"""
        # Create invisible bounding box for margins
        content_group = VGroup(*content) if isinstance(content, list) else content
        
        # Add margin space
        bounded_content = VGroup(content_group)
        bounded_content.add_background_rectangle(buff=margin, opacity=0)
        
        return bounded_content
    
    def stack_objects(self, objects, direction=UP, spacing=0.5, position=ORIGIN):
        """Stacks objects vertically or horizontally"""
        stacked_group = VGroup()
        
        for i, obj in enumerate(objects):
            obj.shift(direction * i * spacing)
            stacked_group.add(obj)
        
        stacked_group.move_to(position)
        return stacked_group