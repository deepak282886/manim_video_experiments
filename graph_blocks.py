from manim import *
import numpy as np

class GraphBlocks:
    """LEGO blocks for all graph and chart visualizations"""
    
    def __init__(self, scene):
        self.scene = scene
        
    def show_line_graph(self, data_points, title="", x_label="", y_label="", duration=3, color=BLUE):
        """Creates animated line graph from data points"""
        if not data_points or len(data_points) == 0:
            data_points = [1, 2, 3, 4, 5]
        
        # Ensure all data points are numeric
        try:
            data_points = [float(x) for x in data_points]
        except (ValueError, TypeError):
            data_points = [1, 2, 3, 4, 5]
        
        max_val = max(data_points)
        min_val = min(data_points)
        
        # Add some padding to y-range
        y_padding = (max_val - min_val) * 0.1 if max_val != min_val else 1
        y_min = max(0, min_val - y_padding)
        y_max = max_val + y_padding
        
        axes = Axes(
            x_range=[0, len(data_points) - 1, max(1, (len(data_points) - 1) // 5)],
            y_range=[y_min, y_max, max(0.1, (y_max - y_min) / 5)],
            x_length=10,
            y_length=6,
            axis_config={"color": WHITE}
        )
        
        # Create labels
        x_label_obj = axes.get_x_axis_label(x_label) if x_label else VMobject()
        y_label_obj = axes.get_y_axis_label(y_label) if y_label else VMobject()
        title_obj = Text(title, font_size=36).next_to(axes, UP) if title else VMobject()
        
        # Create graph line
        points = [axes.coords_to_point(i, data_points[i]) for i in range(len(data_points))]
        graph = VMobject()
        graph.set_points_as_corners(points)
        graph.set_color(color)
        graph.set_stroke(width=3)
        
        # Animate
        self.scene.play(Create(axes), duration=duration/3)
        if title:
            self.scene.play(Write(title_obj), duration=duration/6)
        if x_label or y_label:
            labels_to_show = [obj for obj in [x_label_obj, y_label_obj] if len(obj.submobjects) > 0]
            if labels_to_show:
                self.scene.play(*[Write(obj) for obj in labels_to_show], duration=duration/6)
        self.scene.play(Create(graph), duration=duration/3)
        
        return VGroup(axes, graph, title_obj, x_label_obj, y_label_obj)
    
    def show_bar_chart(self, values, labels, title="", duration=3, colors=None):
        """Creates animated bar chart"""
        if colors is None:
            colors = [BLUE, RED, GREEN, YELLOW, PURPLE, ORANGE]
        
        max_val = max(values)
        bars = VGroup()
        bar_labels = VGroup()
        
        for i, (val, label) in enumerate(zip(values, labels)):
            # Create bar
            bar = Rectangle(
                width=1.2,
                height=val/max_val * 5,
                fill_color=colors[i % len(colors)],
                fill_opacity=0.8,
                stroke_color=WHITE
            )
            bar.shift(RIGHT * (i - len(values)/2) * 1.5)
            bar.shift(UP * (bar.height/2))
            
            # Create label
            bar_label = Text(label, font_size=24).next_to(bar, DOWN)
            value_label = Text(str(val), font_size=20).next_to(bar, UP)
            
            bars.add(bar)
            bar_labels.add(VGroup(bar_label, value_label))
        
        title_obj = Text(title, font_size=36).shift(UP * 3.5)
        
        # Animate bars growing
        self.scene.play(Write(title_obj), duration=duration/4)
        for i, (bar, label) in enumerate(zip(bars, bar_labels)):
            self.scene.play(
                GrowFromCenter(bar),
                Write(label),
                duration=duration/len(values)
            )
        
        return VGroup(bars, bar_labels, title_obj)
    
    def show_pie_chart(self, values, labels, title="", duration=3, colors=None):
        """Creates animated pie chart"""
        if colors is None:
            colors = [BLUE, RED, GREEN, YELLOW, PURPLE, ORANGE]
        
        total = sum(values)
        angles = [val/total * TAU for val in values]
        
        sectors = VGroup()
        sector_labels = VGroup()
        
        start_angle = 0
        for i, (angle, label, val) in enumerate(zip(angles, labels, values)):
            # Create sector
            sector = Sector(
                outer_radius=2.5,
                start_angle=start_angle,
                angle=angle,
                fill_color=colors[i % len(colors)],
                fill_opacity=0.8,
                stroke_color=WHITE
            )
            
            # Create label at sector center
            label_angle = start_angle + angle/2
            label_pos = 3.2 * np.array([np.cos(label_angle), np.sin(label_angle), 0])
            sector_label = VGroup(
                Text(label, font_size=24),
                Text(f"{val/total*100:.1f}%", font_size=20)
            ).arrange(DOWN, buff=0.1).move_to(label_pos)
            
            sectors.add(sector)
            sector_labels.add(sector_label)
            start_angle += angle
        
        title_obj = Text(title, font_size=36).shift(UP * 3.5)
        
        # Animate
        self.scene.play(Write(title_obj), duration=duration/4)
        for sector, label in zip(sectors, sector_labels):
            self.scene.play(
                DrawBorderThenFill(sector),
                Write(label),
                duration=duration/len(values)
            )
        
        return VGroup(sectors, sector_labels, title_obj)
    
    def show_exponential_curve(self, base=2, x_range=[-3, 3], duration=3, color=BLUE):
        """Shows animated exponential growth curve"""
        # Ensure valid base and range
        if base <= 0:
            base = 2
        if len(x_range) < 2:
            x_range = [-3, 3]
        
        x_min, x_max = x_range[0], x_range[1]
        if x_min >= x_max:
            x_min, x_max = -3, 3
            
        # For compound interest (base close to 1), use different x range for better visualization
        if 1 < base < 1.2:
            x_min, x_max = 0, 20  # Show years 0-20 for compound interest
            x_range = [x_min, x_max]
        
        # Calculate reasonable y range
        if base > 1.2:
            y_max = max(base**x_max, base**abs(x_min)) if x_min < 0 else base**x_max
        else:
            # For compound interest, calculate final value
            y_max = base**x_max
        
        y_min = 0
        
        # Cap extremely large values
        if y_max > 1000:
            y_max = 1000
            x_max = min(10, x_max)
            x_range = [x_min, x_max]
        
        # Position axes lower to avoid title overlap
        axes = Axes(
            x_range=[x_min, x_max, max(1, (x_max - x_min) // 5)],
            y_range=[y_min, y_max, max(0.1, y_max // 5)],
            x_length=8,
            y_length=4,
            axis_config={"color": WHITE}
        )
        
        # Move axes down to avoid title overlap
        axes.shift(DOWN * 1)
        
        try:
            curve = axes.plot(lambda x: base**x, color=color, x_range=[x_min, x_max])
        except:
            # Fallback to simple curve if plotting fails
            curve = axes.plot(lambda x: 1.05**x, color=color, x_range=[0, 20])
        
        # Position title above the axes (not overlapping)
        title = Text(f"y = {base}^x", font_size=28).next_to(axes, UP, buff=0.3)
        
        # Add labels for compound interest context
        if 1 < base < 1.2:
            # Use simple text instead of LaTeX to avoid $ symbol issues
            x_label = Text("Years", font_size=20).next_to(axes.x_axis, DOWN, buff=0.3)
            y_label = Text("Value", font_size=20).next_to(axes.y_axis, LEFT, buff=0.3).rotate(PI/2)
            
            self.scene.play(Create(axes), duration=duration/3)
            self.scene.play(Write(title), Write(x_label), Write(y_label), duration=duration/3)
            self.scene.play(Create(curve), duration=duration/3)
            
            return VGroup(axes, curve, title, x_label, y_label)
        else:
            self.scene.play(Create(axes), duration=duration/2)
            self.scene.play(Write(title), duration=duration/4)
            self.scene.play(Create(curve), duration=duration/4)
            
            return VGroup(axes, curve, title)
    
    def animate_data_points(self, points, duration=2, color=RED):
        """Shows data points appearing one by one"""
        dots = VGroup()
        for x, y in points:
            dot = Dot([x, y, 0], color=color, radius=0.08)
            dots.add(dot)
        
        self.scene.play(
            AnimationGroup(
                *[GrowFromCenter(dot) for dot in dots],
                lag_ratio=0.3
            ),
            duration=duration
        )
        
        return dots
    
    def highlight_region(self, x_start, x_end, y_start, y_end, color=YELLOW, opacity=0.3, duration=1):
        """Highlights a rectangular region on the graph"""
        highlight = Rectangle(
            width=x_end - x_start,
            height=y_end - y_start,
            fill_color=color,
            fill_opacity=opacity,
            stroke_width=0
        ).move_to([(x_start + x_end)/2, (y_start + y_end)/2, 0])
        
        self.scene.play(FadeIn(highlight), duration=duration)
        return highlight