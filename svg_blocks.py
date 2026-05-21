from manim import *
import xml.etree.ElementTree as ET
import re
import numpy as np
from svg_parser import SVGParser

class SVGBlocks:
    """LEGO blocks for handling SVG content with progressive drawing animations"""
    
    def __init__(self, scene):
        self.scene = scene
        self.svg_parser = SVGParser()
        self.drawn_elements = {}
        self.element_counter = 0
        
        # Define a special "none" indicator - we'll use None instead of a color
        self.NONE_COLOR = None
        
    def draw_svg_progressive(self, svg_content, position=ORIGIN, duration=2, 
                           animate_style="stroke", scale_factor=1.0, color_override=None):
        """Draw SVG content with progressive stroke animation"""
        
        try:
            # Parse SVG content
            svg_elements = self.svg_parser.parse_svg(svg_content)
            
            if not svg_elements:
                print("Warning: No drawable elements found in SVG")
                return None
            
            # Convert SVG elements to Manim objects
            manim_objects = []
            for element in svg_elements:
                manim_obj = self._svg_element_to_manim(element, color_override)
                if manim_obj:
                    manim_objects.append(manim_obj)
            
            if not manim_objects:
                print("Warning: No valid Manim objects created from SVG")
                return None
            
            # Group all objects
            svg_group = VGroup(*manim_objects)
            
            # Scale and position
            if scale_factor != 1.0:
                svg_group.scale(scale_factor)
            svg_group.move_to(position)
            
            # Animate based on style
            self._animate_svg_group(svg_group, animate_style, duration)
            
            return svg_group
            
        except Exception as e:
            print(f"Error processing SVG: {e}")
            # Create fallback placeholder
            return self._create_svg_placeholder(position, "SVG Error")
    
    def _svg_element_to_manim(self, svg_element, color_override=None):
        """Convert parsed SVG element to Manim object"""
        
        element_type = svg_element['type']
        attrs = svg_element['attributes']
        
        # Default styling with safe color parsing
        stroke_color = color_override or self._parse_color(attrs.get('stroke', 'black'))
        fill_color = self._parse_color(attrs.get('fill', 'none'))
        
        # Handle stroke_width safely
        try:
            stroke_width = float(attrs.get('stroke-width', '2'))
        except (ValueError, TypeError):
            stroke_width = 2.0
        
        # Skip elements with no visible colors (both stroke and fill are transparent)
        if self._is_none_color(stroke_color) and self._is_none_color(fill_color):
            return None
        
        try:
            if element_type == 'circle':
                return self._create_circle(attrs, stroke_color, fill_color, stroke_width)
            elif element_type == 'rect' or element_type == 'rectangle':
                return self._create_rectangle(attrs, stroke_color, fill_color, stroke_width)
            elif element_type == 'line':
                return self._create_line(attrs, stroke_color, stroke_width)
            elif element_type == 'path':
                return self._create_path(attrs, stroke_color, fill_color, stroke_width)
            elif element_type == 'polygon':
                return self._create_polygon(attrs, stroke_color, fill_color, stroke_width)
            elif element_type == 'polyline':
                return self._create_polyline(attrs, stroke_color, stroke_width)
            elif element_type == 'ellipse':
                return self._create_ellipse(attrs, stroke_color, fill_color, stroke_width)
            elif element_type == 'text':
                return self._create_text(attrs, stroke_color)
            else:
                print(f"Unsupported SVG element: {element_type}")
                return None
                
        except Exception as e:
            print(f"Error creating {element_type}: {e}")
            return None
    
    def _is_none_color(self, color):
        """Check if a color represents 'none' (transparent)"""
        return color is None
    
    def _create_circle(self, attrs, stroke_color, fill_color, stroke_width):
        """Create Manim Circle from SVG circle element"""
        try:
            cx = float(attrs.get('cx', '0'))
            cy = float(attrs.get('cy', '0'))
            r = float(attrs.get('r', '10'))
        except (ValueError, TypeError):
            cx, cy, r = 0, 0, 10
        
        circle = Circle(radius=r/50)  # Scale down for Manim coordinate system
        circle.move_to([cx/50, -cy/50, 0])  # Flip Y coordinate
        
        # Apply styling safely
        if not self._is_none_color(stroke_color):
            circle.set_stroke(color=stroke_color, width=stroke_width)
        
        if not self._is_none_color(fill_color):
            circle.set_fill(color=fill_color, opacity=0.7)
        
        return circle
    
    def _create_rectangle(self, attrs, stroke_color, fill_color, stroke_width):
        """Create Manim Rectangle from SVG rect element"""
        try:
            x = float(attrs.get('x', '0'))
            y = float(attrs.get('y', '0'))
            width = float(attrs.get('width', '10'))
            height = float(attrs.get('height', '10'))
        except (ValueError, TypeError):
            x, y, width, height = 0, 0, 10, 10
        
        rect = Rectangle(width=width/50, height=height/50)
        rect.move_to([x/50 + width/100, -y/50 - height/100, 0])
        
        # Apply styling safely
        if not self._is_none_color(stroke_color):
            rect.set_stroke(color=stroke_color, width=stroke_width)
        
        if not self._is_none_color(fill_color):
            rect.set_fill(color=fill_color, opacity=0.7)
        
        return rect
    
    def _create_line(self, attrs, stroke_color, stroke_width):
        """Create Manim Line from SVG line element"""
        try:
            x1 = float(attrs.get('x1', '0'))
            y1 = float(attrs.get('y1', '0'))
            x2 = float(attrs.get('x2', '0'))
            y2 = float(attrs.get('y2', '0'))
        except (ValueError, TypeError):
            x1, y1, x2, y2 = 0, 0, 10, 10
        
        start_point = [x1/50, -y1/50, 0]
        end_point = [x2/50, -y2/50, 0]
        
        line = Line(start_point, end_point)
        
        if not self._is_none_color(stroke_color):
            line.set_stroke(color=stroke_color, width=stroke_width)
        
        return line
    
    def _create_path(self, attrs, stroke_color, fill_color, stroke_width):
        """Create Manim VMobject from SVG path element"""
        path_data = attrs.get('d', '')
        
        if not path_data:
            return None
        
        # Parse path data and create VMobject
        try:
            points = self._parse_path_data(path_data)
            if not points:
                return None
            
            path = VMobject()
            path.set_points_as_corners(points)
            
            if not self._is_none_color(stroke_color):
                path.set_stroke(color=stroke_color, width=stroke_width)
            
            if not self._is_none_color(fill_color):
                path.set_fill(color=fill_color, opacity=0.7)
            
            return path
            
        except Exception as e:
            print(f"Error parsing path data: {e}")
            return None
    
    def _create_polygon(self, attrs, stroke_color, fill_color, stroke_width):
        """Create Manim Polygon from SVG polygon element"""
        points_str = attrs.get('points', '')
        
        if not points_str:
            return None
        
        try:
            # Parse points
            coords = [float(x) for x in re.findall(r'-?\d+\.?\d*', points_str)]
            points = []
            
            for i in range(0, len(coords), 2):
                if i + 1 < len(coords):
                    x, y = coords[i], coords[i + 1]
                    points.append([x/50, -y/50, 0])
            
            if len(points) < 3:
                return None
            
            polygon = Polygon(*points)
            
            if not self._is_none_color(stroke_color):
                polygon.set_stroke(color=stroke_color, width=stroke_width)
            
            if not self._is_none_color(fill_color):
                polygon.set_fill(color=fill_color, opacity=0.7)
            
            return polygon
            
        except Exception as e:
            print(f"Error creating polygon: {e}")
            return None
    
    def _create_polyline(self, attrs, stroke_color, stroke_width):
        """Create Manim VMobject from SVG polyline element"""
        points_str = attrs.get('points', '')
        
        if not points_str:
            return None
        
        try:
            # Parse points
            coords = [float(x) for x in re.findall(r'-?\d+\.?\d*', points_str)]
            points = []
            
            for i in range(0, len(coords), 2):
                if i + 1 < len(coords):
                    x, y = coords[i], coords[i + 1]
                    points.append([x/50, -y/50, 0])
            
            if len(points) < 2:
                return None
            
            polyline = VMobject()
            polyline.set_points_as_corners(points)
            
            if not self._is_none_color(stroke_color):
                polyline.set_stroke(color=stroke_color, width=stroke_width)
            
            return polyline
            
        except Exception as e:
            print(f"Error creating polyline: {e}")
            return None
    
    def _create_ellipse(self, attrs, stroke_color, fill_color, stroke_width):
        """Create Manim Ellipse from SVG ellipse element"""
        try:
            cx = float(attrs.get('cx', '0'))
            cy = float(attrs.get('cy', '0'))
            rx = float(attrs.get('rx', '10'))
            ry = float(attrs.get('ry', '10'))
        except (ValueError, TypeError):
            cx, cy, rx, ry = 0, 0, 10, 10
        
        ellipse = Ellipse(width=rx*2/50, height=ry*2/50)
        ellipse.move_to([cx/50, -cy/50, 0])
        
        # Apply styling safely
        if not self._is_none_color(stroke_color):
            ellipse.set_stroke(color=stroke_color, width=stroke_width)
        
        if not self._is_none_color(fill_color):
            ellipse.set_fill(color=fill_color, opacity=0.7)
        
        return ellipse
    
    def _create_text(self, attrs, stroke_color):
        """Create Manim Text from SVG text element"""
        try:
            x = float(attrs.get('x', '0'))
            y = float(attrs.get('y', '0'))
            font_size = float(attrs.get('font-size', '16'))
        except (ValueError, TypeError):
            x, y, font_size = 0, 0, 16
        
        text_content = attrs.get('text', '')
        
        if not text_content:
            return None
        
        # Use black as default if stroke color is none
        text_color = stroke_color if not self._is_none_color(stroke_color) else BLACK
        
        text_obj = Text(text_content, font_size=font_size, color=text_color)
        text_obj.move_to([x/50, -y/50, 0])
        
        return text_obj
    
    def _parse_path_data(self, path_data):
        """Parse SVG path data and return list of points"""
        points = []
        
        # Simple path parser - handles M, L, H, V, Z commands
        commands = re.findall(r'[MLHVZmlhvz][^MLHVZmlhvz]*', path_data)
        
        current_point = [0, 0, 0]
        start_point = [0, 0, 0]
        
        for command in commands:
            cmd = command[0]
            params = command[1:].strip()
            
            if not params and cmd.upper() != 'Z':
                continue
            
            try:
                if cmd.upper() == 'M':  # Move to
                    coords = [float(x) for x in re.findall(r'-?\d+\.?\d*', params)]
                    if len(coords) >= 2:
                        current_point = [coords[0]/50, -coords[1]/50, 0]
                        start_point = current_point.copy()
                        points.append(current_point.copy())
                
                elif cmd.upper() == 'L':  # Line to
                    coords = [float(x) for x in re.findall(r'-?\d+\.?\d*', params)]
                    for i in range(0, len(coords), 2):
                        if i + 1 < len(coords):
                            current_point = [coords[i]/50, -coords[i+1]/50, 0]
                            points.append(current_point.copy())
                
                elif cmd.upper() == 'H':  # Horizontal line
                    x_coords = [float(x) for x in re.findall(r'-?\d+\.?\d*', params)]
                    for x in x_coords:
                        current_point[0] = x/50
                        points.append(current_point.copy())
                
                elif cmd.upper() == 'V':  # Vertical line
                    y_coords = [float(x) for x in re.findall(r'-?\d+\.?\d*', params)]
                    for y in y_coords:
                        current_point[1] = -y/50
                        points.append(current_point.copy())
                
                elif cmd.upper() == 'Z':  # Close path
                    if start_point != current_point:
                        points.append(start_point.copy())
                        current_point = start_point.copy()
                
            except (ValueError, IndexError) as e:
                print(f"Error parsing path command '{command}': {e}")
                continue
        
        return points
    
    def _parse_color(self, color_str):
        """Parse SVG color string to Manim color - returns None for 'none' colors"""
        if not color_str or color_str == 'none' or color_str == 'None':
            return None
        
        # Handle hex colors
        if isinstance(color_str, str) and color_str.startswith('#'):
            try:
                if len(color_str) == 7:  # #RRGGBB
                    r = int(color_str[1:3], 16) / 255.0
                    g = int(color_str[3:5], 16) / 255.0
                    b = int(color_str[5:7], 16) / 255.0
                    return rgb_to_color([r, g, b])
                elif len(color_str) == 4:  # #RGB
                    r = int(color_str[1], 16) / 15.0
                    g = int(color_str[2], 16) / 15.0
                    b = int(color_str[3], 16) / 15.0
                    return rgb_to_color([r, g, b])
            except (ValueError, IndexError):
                return BLACK
        
        # Handle named colors
        color_map = {
            'red': RED,
            'green': GREEN,
            'blue': BLUE,
            'yellow': YELLOW,
            'orange': ORANGE,
            'purple': PURPLE,
            'pink': PINK,
            'brown': MAROON,
            'gray': GRAY,
            'grey': GRAY,
            'black': BLACK,
            'white': WHITE,
            'lightblue': BLUE,
            'lightgreen': GREEN,
            'lightcoral': PINK,
            'lightgray': GRAY,
            'lightgrey': GRAY,
            'darkblue': BLUE,
            'darkgreen': GREEN,
            'darkred': RED
        }
        
        # Convert string color name to Manim color
        if isinstance(color_str, str):
            return color_map.get(color_str.lower(), BLACK)
        
        # If it's already a color object, return it
        return color_str if color_str is not None else BLACK
    
    def _animate_svg_group(self, svg_group, animate_style, duration):
        """Animate SVG group based on specified style"""
        
        if animate_style == "stroke":
            # Progressive stroke animation
            self._animate_progressive_stroke(svg_group, duration)
        
        elif animate_style == "fill":
            # Stroke first, then fill
            self._animate_stroke_then_fill(svg_group, duration)
        
        elif animate_style == "fade":
            # Simple fade in
            self.scene.play(FadeIn(svg_group), duration=duration)
        
        elif animate_style == "scale":
            # Scale from center
            svg_group.scale(0.1)
            self.scene.play(
                svg_group.animate.scale(10),
                duration=duration
            )
        
        elif animate_style == "draw":
            # Drawing animation for each element
            self._animate_drawing_sequence(svg_group, duration)
        
        else:
            # Default to create animation
            self.scene.play(Create(svg_group), duration=duration)
    
    def _animate_progressive_stroke(self, svg_group, duration):
        """Animate each element with progressive stroke drawing"""
        
        elements = svg_group.submobjects if hasattr(svg_group, 'submobjects') else [svg_group]
        
        if not elements:
            self.scene.play(Create(svg_group), duration=duration)
            return
        
        # Calculate timing for each element
        element_duration = duration / len(elements)
        
        # Animate each element sequentially
        for i, element in enumerate(elements):
            # Slight overlap for smoother animation
            
            if hasattr(element, 'set_stroke'):
                # For stroke-based elements
                self.scene.play(
                    Create(element),
                    duration=element_duration,
                    rate_func=rate_functions.ease_out_quart
                )
            else:
                # For other elements
                self.scene.play(
                    FadeIn(element),
                    duration=element_duration * 0.5
                )
    
    def _animate_stroke_then_fill(self, svg_group, duration):
        """Animate stroke first, then fill"""
        
        stroke_duration = duration * 0.7
        fill_duration = duration * 0.3
        
        # First, animate the stroke
        self._animate_progressive_stroke(svg_group, stroke_duration)
        
        # Then animate fill if elements have fill
        elements = svg_group.submobjects if hasattr(svg_group, 'submobjects') else [svg_group]
        
        fill_animations = []
        for element in elements:
            if hasattr(element, 'fill_opacity') and element.fill_opacity > 0:
                original_opacity = element.fill_opacity
                element.set_fill(opacity=0)
                fill_animations.append(
                    element.animate.set_fill(opacity=original_opacity)
                )
        
        if fill_animations:
            self.scene.play(*fill_animations, duration=fill_duration)
    
    def _animate_drawing_sequence(self, svg_group, duration):
        """Animate as if being drawn by hand"""
        
        elements = svg_group.submobjects if hasattr(svg_group, 'submobjects') else [svg_group]
        
        # Add slight randomness to make it feel more hand-drawn
        element_duration = duration / len(elements) if elements else duration
        
        for element in elements:
            # Add slight pause between elements
            if elements.index(element) > 0:
                self.scene.wait(0.1)
            
            # Use DrawBorderThenFill for a more natural drawing effect
            if hasattr(element, 'fill_opacity') and element.fill_opacity > 0:
                self.scene.play(
                    DrawBorderThenFill(element),
                    duration=element_duration,
                    rate_func=rate_functions.ease_in_out_cubic
                )
            else:
                self.scene.play(
                    Create(element),
                    duration=element_duration,
                    rate_func=rate_functions.ease_in_out_cubic
                )
    
    def _create_svg_placeholder(self, position, message="SVG"):
        """Create placeholder when SVG parsing fails"""
        
        # Create simple placeholder rectangle with text
        placeholder_rect = Rectangle(width=2, height=1, color=GRAY)
        placeholder_text = Text(message, font_size=20, color=GRAY)
        
        placeholder = VGroup(placeholder_rect, placeholder_text)
        placeholder.move_to(position)
        
        self.scene.play(Create(placeholder), duration=0.5)
        
        return placeholder
    
    def morph_svg(self, from_svg, to_svg, duration=2):
        """Morph one SVG into another"""
        
        # This is a simplified morph - in practice, you'd need more sophisticated
        # point matching between the two SVGs
        self.scene.play(
            Transform(from_svg, to_svg),
            duration=duration,
            rate_func=rate_functions.ease_in_out_cubic
        )
        
        return from_svg  # Transform modifies the original object
    
    def highlight_svg_element(self, svg_group, element_index, color=YELLOW, duration=1):
        """Highlight a specific element within an SVG group"""
        
        if not hasattr(svg_group, 'submobjects') or element_index >= len(svg_group.submobjects):
            return
        
        element = svg_group.submobjects[element_index]
        
        # Create highlight effect
        highlight = element.copy()
        highlight.set_stroke(color=color, width=6)
        highlight.set_fill(opacity=0)
        
        self.scene.play(
            Create(highlight),
            duration=duration/2
        )
        self.scene.play(
            FadeOut(highlight),
            duration=duration/2
        )
    
    def animate_svg_path_trace(self, svg_path, duration=2, color=RED):
        """Animate a tracing line along an SVG path"""
        
        if not hasattr(svg_path, 'get_all_points'):
            return
        
        # Create a dot that follows the path
        tracer_dot = Dot(radius=0.05, color=color)
        tracer_dot.move_to(svg_path.get_start())
        
        # Create the tracing animation
        self.scene.play(
            MoveAlongPath(tracer_dot, svg_path),
            duration=duration,
            rate_func=rate_functions.linear
        )
        
        # Fade out the tracer
        self.scene.play(FadeOut(tracer_dot), duration=0.3)
        
        return tracer_dot
    
    def get_svg_bounds(self, svg_group):
        """Get bounding box of SVG group"""
        
        if hasattr(svg_group, 'get_bounding_box_point'):
            # Get corner points
            ul = svg_group.get_bounding_box_point(UP + LEFT)
            dr = svg_group.get_bounding_box_point(DOWN + RIGHT)
            
            return {
                'width': dr[0] - ul[0],
                'height': ul[1] - dr[1],
                'center': svg_group.get_center()
            }
        
        return {'width': 0, 'height': 0, 'center': ORIGIN}
    
    def create_svg_animation_sequence(self, svg_list, transition_duration=1, hold_duration=2):
        """Create sequence of SVG animations"""
        
        if not svg_list:
            return
        
        current_svg = None
        
        for i, svg_content in enumerate(svg_list):
            # Draw new SVG
            new_svg = self.draw_svg_progressive(
                svg_content, 
                duration=transition_duration,
                animate_style="stroke"
            )
            
            # Hold for specified duration
            if hold_duration > 0:
                self.scene.wait(hold_duration)
            
            # Transition to next (if not last)
            if i < len(svg_list) - 1:
                if current_svg:
                    # Fade out current
                    self.scene.play(FadeOut(current_svg), duration=transition_duration/2)
                current_svg = new_svg
        
        return current_svg