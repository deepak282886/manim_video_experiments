import re
import json
from manim import *
from graph_blocks import GraphBlocks
from text_blocks import TextBlocks
from animation_blocks import AnimationBlocks
from shape_blocks import ShapeBlocks
from layout_blocks import LayoutBlocks
from svg_blocks import SVGBlocks
from whiteboard_blocks import WhiteboardBlocks
from style_config import style

class AIInterpreter:
    """Converts AI tokens into Manim function calls with SVG and whiteboard animation support - HIGH CONTRAST VERSION"""
    
    def __init__(self, scene):
        self.scene = scene
        self.graph_blocks = GraphBlocks(scene)
        self.text_blocks = TextBlocks(scene)
        self.animation_blocks = AnimationBlocks(scene)
        self.shape_blocks = ShapeBlocks(scene)
        self.layout_blocks = LayoutBlocks(scene)
        self.svg_blocks = SVGBlocks(scene)
        self.whiteboard_blocks = WhiteboardBlocks(scene)
        
        # Store created objects for reference
        self.objects = {}
        self.object_counter = 0
        
        # Detect format type from scene
        self.format_type = getattr(scene, 'format_type', 'standard')
        
    def parse_ai_script(self, ai_script):
        """Main function to parse AI script and execute animations"""
        # Extract tokens using regex
        tokens = self._extract_tokens(ai_script)
        
        # Execute each token
        for token in tokens:
            self._execute_token(token)
            
    def _extract_tokens(self, script):
        """Extract AI tokens from script text"""
        # Enhanced pattern to handle SVG content and CDATA sections
        pattern = r'<(\w+)([^>]*?)(?:/>|>(.*?)</\1>)'
        matches = re.findall(pattern, script, re.DOTALL)
        
        tokens = []
        for match in matches:
            token_name = match[0]
            attributes = match[1].strip()
            content = match[2] if len(match) > 2 else ""
            
            # Parse attributes
            params = self._parse_attributes(attributes)
            if content:
                # Handle SVG content specially - preserve whitespace and structure
                if token_name == 'DRAW_SVG' or '<svg' in content.lower():
                    params['svg_content'] = content.strip()
                else:
                    params['content'] = content.strip()
                
            tokens.append({
                'name': token_name,
                'params': params
            })
            
        return tokens
    
    def _parse_attributes(self, attr_string):
        """Parse attribute string into dictionary"""
        params = {}
        if not attr_string:
            return params
            
        # Pattern to match key="value" or key=value
        attr_pattern = r'(\w+)=(["\']?)([^"\'\s]+)\2'
        matches = re.findall(attr_pattern, attr_string)
        
        for match in matches:
            key = match[0]
            value = match[2]
            
            # Try to convert to appropriate type
            try:
                # Try integer
                if value.isdigit():
                    params[key] = int(value)
                # Try float
                elif '.' in value and value.replace('.', '').replace('-', '').isdigit():
                    params[key] = float(value)
                # Try boolean
                elif value.lower() in ['true', 'false']:
                    params[key] = value.lower() == 'true'
                # Try list (comma-separated values)
                elif ',' in value:
                    # Handle numeric lists properly
                    items = [item.strip() for item in value.split(',')]
                    numeric_items = []
                    for item in items:
                        try:
                            if '.' in item:
                                numeric_items.append(float(item))
                            else:
                                numeric_items.append(int(item))
                        except ValueError:
                            numeric_items.append(item)  # Keep as string if not numeric
                    params[key] = numeric_items
                else:
                    params[key] = value
            except:
                params[key] = value
                
        return params
    
    def _execute_token(self, token):
        """Execute a single AI token"""
        token_name = token['name']
        params = token['params']
        
        try:
            # SVG and Whiteboard tokens (NEW)
            if token_name == 'DRAW_SVG':
                return self._handle_draw_svg(params)
            elif token_name == 'DRAW_TEXT':
                return self._handle_draw_text(params)
            elif token_name == 'CONNECT_ELEMENTS':
                return self._handle_connect_elements(params)
            elif token_name == 'HIGHLIGHT_CIRCLE':
                return self._handle_highlight_circle(params)
            elif token_name == 'HIGHLIGHT_UNDERLINE':
                return self._handle_highlight_underline(params)
            elif token_name == 'ERASE_ELEMENT':
                return self._handle_erase_element(params)
            elif token_name == 'WHITEBOARD_CLEAR':
                return self._handle_whiteboard_clear(params)
            elif token_name == 'DRAW_ARROW_PATH':
                return self._handle_draw_arrow_path(params)
            elif token_name == 'SKETCH_SHAPE':
                return self._handle_sketch_shape(params)
            
            # Graph tokens
            elif token_name == 'SHOW_GRAPH':
                return self._handle_show_graph(params)
            elif token_name == 'SHOW_BAR_CHART':
                return self._handle_show_bar_chart(params)
            elif token_name == 'SHOW_PIE_CHART':
                return self._handle_show_pie_chart(params)
            elif token_name == 'SHOW_EXPONENTIAL':
                return self._handle_show_exponential(params)
            
            # Text tokens
            elif token_name == 'SHOW_TITLE':
                return self._handle_show_title(params)
            elif token_name == 'SHOW_TEXT':
                return self._handle_show_text(params)
            elif token_name == 'SHOW_BULLET_POINTS':
                return self._handle_show_bullet_points(params)
            elif token_name == 'SHOW_EQUATION':
                return self._handle_show_equation(params)
            elif token_name == 'SHOW_CALLOUT':
                return self._handle_show_callout(params)
            
            # Animation tokens
            elif token_name == 'ANIMATE_NUMBER':
                return self._handle_animate_number(params)
            elif token_name == 'SHOW_PERCENTAGE':
                return self._handle_show_percentage(params)
            elif token_name == 'SHOW_TIMER':
                return self._handle_show_timer(params)
            elif token_name == 'SHOW_PROGRESS':
                return self._handle_show_progress(params)
            elif token_name == 'TRANSITION':
                return self._handle_transition(params)
            elif token_name == 'HIGHLIGHT':
                return self._handle_highlight(params)
            
            # Shape tokens
            elif token_name == 'SHOW_ARROW':
                return self._handle_show_arrow(params)
            elif token_name == 'SHOW_BOX':
                return self._handle_show_box(params)
            elif token_name == 'SHOW_CIRCLE':
                return self._handle_show_circle(params)
            elif token_name == 'SHOW_FLOWCHART':
                return self._handle_show_flowchart(params)
            elif token_name == 'SHOW_ICON':
                return self._handle_show_icon(params)
            
            # Layout tokens
            elif token_name == 'CREATE_LAYOUT':
                return self._handle_create_layout(params)
            elif token_name == 'ARRANGE_GRID':
                return self._handle_arrange_grid(params)
            elif token_name == 'SHOW_TIMELINE':
                return self._handle_show_timeline(params)
            elif token_name == 'SHOW_STEPS':
                return self._handle_show_steps(params)
            
            # Utility tokens
            elif token_name == 'WAIT':
                return self._handle_wait(params)
            elif token_name == 'CLEAR':
                return self._handle_clear(params)
            elif token_name == 'SAVE_OBJECT':
                return self._handle_save_object(params)
            
            else:
                print(f"Unknown token: {token_name}")
                
        except Exception as e:
            print(f"Error executing token {token_name}: {e}")
            import traceback
            traceback.print_exc()
    
    # NEW SVG and Whiteboard handlers
    def _handle_draw_svg(self, params):
        """Handle SVG drawing with whiteboard animation"""
        svg_content = params.get('svg_content', params.get('content', ''))
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 2)
        animate_style = params.get('animate', 'stroke')  # stroke, fill, fade, scale
        scale_factor = params.get('scale', 1.0)
        color_override = params.get('color', None)
        
        if not svg_content:
            print("Warning: No SVG content provided")
            return None
        
        obj = self.svg_blocks.draw_svg_progressive(
            svg_content=svg_content,
            position=position,
            duration=duration,
            animate_style=animate_style,
            scale_factor=scale_factor,
            color_override=self._get_color(color_override) if color_override else None
        )
        return self._save_if_needed(obj, params)
    
    def _handle_draw_text(self, params):
        """Handle handwriting-style text animation with HIGH CONTRAST"""
        text = params.get('content', params.get('text', 'Text'))
        position = self._get_position(params.get('position', 'center'))
        style_name = params.get('style', 'handwriting')  # handwriting, marker, chalk
        font_size = self._convert_font_size(params.get('size', 'medium'))
        duration = params.get('duration', 1.5)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.whiteboard_blocks.write_text_animated(
            text=text,
            position=position,
            style=style_name,
            font_size=font_size,
            color=color,
            duration=duration
        )
        return self._save_if_needed(obj, params)
    
    def _handle_connect_elements(self, params):
        """Handle connecting lines/arrows between elements with HIGH CONTRAST"""
        from_id = params.get('from')
        to_id = params.get('to')
        from_pos = self._get_position(params.get('from_pos', 'left'))
        to_pos = self._get_position(params.get('to_pos', 'right'))
        style_name = params.get('style', 'arrow')  # arrow, line, curved
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        # Use object IDs if provided, otherwise use positions
        start_obj = self.objects.get(from_id) if from_id else None
        end_obj = self.objects.get(to_id) if to_id else None
        
        if start_obj and end_obj:
            obj = self.whiteboard_blocks.connect_objects(
                start_obj=start_obj,
                end_obj=end_obj,
                style=style_name,
                color=color,
                duration=duration
            )
        else:
            obj = self.whiteboard_blocks.draw_connecting_line(
                start_pos=from_pos,
                end_pos=to_pos,
                style=style_name,
                color=color,
                duration=duration
            )
        
        return self._save_if_needed(obj, params)
    
    def _handle_highlight_circle(self, params):
        """Handle circular highlight around element with HIGH CONTRAST"""
        target_id = params.get('target')
        around_id = params.get('around')  # NEW: Support for 'around' parameter
        around_pos = self._get_position(params.get('around', 'center'))
        radius = params.get('radius', 1.0)
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'RED'))  # Red for visibility
        
        # Check if 'around' is an object ID
        if around_id and around_id in self.objects:
            target_obj = self.objects[around_id]
            obj = self.whiteboard_blocks.draw_highlight_circle(
                target_obj=target_obj,
                color=color,
                duration=duration
            )
        elif target_id and target_id in self.objects:
            target_obj = self.objects[target_id]
            obj = self.whiteboard_blocks.draw_highlight_circle(
                target_obj=target_obj,
                color=color,
                duration=duration
            )
        else:
            obj = self.whiteboard_blocks.draw_circle_at_position(
                position=around_pos,
                radius=radius,
                color=color,
                duration=duration
            )
        
        return self._save_if_needed(obj, params)
    
    def _handle_highlight_underline(self, params):
        """Handle underline highlight with HIGH CONTRAST"""
        target_id = params.get('target')
        under_pos = self._get_position(params.get('under', 'center'))
        width = params.get('width', 2.0)
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'RED'))  # Red for visibility
        
        if target_id and target_id in self.objects:
            target_obj = self.objects[target_id]
            obj = self.whiteboard_blocks.draw_underline(
                target_obj=target_obj,
                color=color,
                duration=duration
            )
        else:
            obj = self.whiteboard_blocks.draw_line_at_position(
                start_pos=under_pos,
                width=width,
                color=color,
                duration=duration
            )
        
        return self._save_if_needed(obj, params)
    
    def _handle_erase_element(self, params):
        """Handle eraser effect on element"""
        target_id = params.get('target')
        duration = params.get('duration', 1)
        erase_style = params.get('style', 'fade')  # fade, wipe, dissolve
        
        if target_id and target_id in self.objects:
            target_obj = self.objects[target_id]
            self.whiteboard_blocks.erase_element(
                target_obj=target_obj,
                style=erase_style,
                duration=duration
            )
            # Remove from objects dict
            del self.objects[target_id]
    
    def _handle_whiteboard_clear(self, params):
        """Clear whiteboard completely"""
        duration = params.get('duration', 0.5)
        clear_style = params.get('style', 'instant')  # instant, wipe, fade
        
        if clear_style == 'instant':
            self.scene.clear()
            self.objects.clear()
        else:
            self.whiteboard_blocks.clear_whiteboard(style=clear_style, duration=duration)
            self.objects.clear()
    
    def _handle_draw_arrow_path(self, params):
        """Handle curved arrow paths with HIGH CONTRAST"""
        points = params.get('points', [])
        if isinstance(points, str):
            # Parse string of coordinates
            coords = [float(x.strip()) for x in points.split(',')]
            points = [(coords[i], coords[i+1]) for i in range(0, len(coords), 2)]
        
        duration = params.get('duration', 2)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        arrow_style = params.get('style', 'smooth')  # smooth, sketchy, straight
        
        obj = self.whiteboard_blocks.draw_arrow_path(
            points=points,
            style=arrow_style,
            color=color,
            duration=duration
        )
        return self._save_if_needed(obj, params)
    
    def _handle_sketch_shape(self, params):
        """Handle sketchy shape drawing with HIGH CONTRAST"""
        shape_type = params.get('type', 'rectangle')  # rectangle, circle, triangle
        position = self._get_position(params.get('position', 'center'))
        size = params.get('size', [2, 1])
        duration = params.get('duration', 1.5)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        sketch_style = params.get('style', 'rough')  # rough, smooth
        
        obj = self.whiteboard_blocks.sketch_shape(
            shape_type=shape_type,
            position=position,
            size=size,
            color=color,
            style=sketch_style,
            duration=duration
        )
        return self._save_if_needed(obj, params)
    
    # Graph handlers with HIGH CONTRAST colors
    def _handle_show_graph(self, params):
        # Handle string data conversion
        data = params.get('data', [1, 2, 3, 4, 5])
        if isinstance(data, str):
            # Convert comma-separated string to list of floats
            try:
                data = [float(x.strip()) for x in data.split(',')]
            except ValueError:
                data = [1, 2, 3, 4, 5]  # fallback
        
        title = params.get('title', '')
        duration = params.get('duration', 3)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.graph_blocks.show_line_graph(data, title, duration=duration, color=color)
        return self._save_if_needed(obj, params)
    
    def _handle_show_bar_chart(self, params):
        # Handle string values conversion  
        values = params.get('values', [1, 2, 3])
        if isinstance(values, str):
            try:
                values = [float(x.strip()) for x in values.split(',')]
            except ValueError:
                values = [1, 2, 3]
        
        labels = params.get('labels', ['A', 'B', 'C'])
        if isinstance(labels, str):
            labels = [x.strip() for x in labels.split(',')]
        
        title = params.get('title', '')
        duration = params.get('duration', 3)
        
        obj = self.graph_blocks.show_bar_chart(values, labels, title, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_pie_chart(self, params):
        # Handle string values conversion
        values = params.get('values', [1, 2, 3])
        if isinstance(values, str):
            try:
                values = [float(x.strip()) for x in values.split(',')]
            except ValueError:
                values = [1, 2, 3]
        
        labels = params.get('labels', ['A', 'B', 'C'])  
        if isinstance(labels, str):
            labels = [x.strip() for x in labels.split(',')]
        
        title = params.get('title', '')
        duration = params.get('duration', 3)
        
        obj = self.graph_blocks.show_pie_chart(values, labels, title, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_exponential(self, params):
        base = params.get('base', 2)
        x_range = params.get('range', [-3, 3])
        duration = params.get('duration', 3)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.graph_blocks.show_exponential_curve(base, x_range, duration, color)
        return self._save_if_needed(obj, params)
    
    # Text handlers with HIGH CONTRAST
    def _handle_show_title(self, params):
        text = params.get('content', params.get('text', 'Title'))
        position = self._get_position(params.get('position', 'top'))
        font_size = self._convert_font_size(params.get('size', 'large'))
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.text_blocks.show_title(text, position, font_size, color, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_text(self, params):
        text = params.get('content', params.get('text', 'Text'))
        position = self._get_position(params.get('position', 'center'))
        font_size = self._convert_font_size(params.get('size', 'medium'))
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        if params.get('type') == 'subtitle':
            obj = self.text_blocks.show_subtitle(text, position, font_size, color, duration)
        else:
            # Use high-contrast text creation from text_blocks
            obj = self.text_blocks._create_high_visibility_text(text, font_size, color)
            obj.move_to(position)
            self.scene.play(Write(obj), duration=duration)
        
        return self._save_if_needed(obj, params)
    
    def _handle_show_bullet_points(self, params):
        points = params.get('points', params.get('content', '').split('\n'))
        if isinstance(points, str):
            points = points.split('\n')
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 2)
        
        obj = self.text_blocks.show_bullet_points(points, position, duration=duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_equation(self, params):
        equation = params.get('content', params.get('equation', 'E = mc^2'))
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 2)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.text_blocks.show_equation(equation, position, color=color, duration=duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_callout(self, params):
        text = params.get('content', params.get('text', 'Callout'))
        target_id = params.get('target')
        duration = params.get('duration', 1.5)
        color = self._get_color(params.get('color', 'RED'))  # Red for callouts
        
        if target_id and target_id in self.objects:
            target_obj = self.objects[target_id]
            obj = self.text_blocks.show_callout(text, target_obj, color=color, duration=duration)
            return self._save_if_needed(obj, params)
    
    # Animation handlers (unchanged but with better color defaults)
    def _handle_animate_number(self, params):
        start = params.get('start', 0)
        end = params.get('end', 100)
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 3)
        
        obj = self.animation_blocks.animate_number_change(start, end, position, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_percentage(self, params):
        percentage = params.get('value', params.get('percentage', 50))
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 2)
        
        obj = self.animation_blocks.show_percentage(percentage, position, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_transition(self, params):
        transition_type = params.get('type', 'fade')
        duration = params.get('duration', 1)
        
        if transition_type == 'slide':
            direction = params.get('direction', 'left')
            self.animation_blocks.slide_transition(direction, duration)
        elif transition_type == 'zoom':
            # Use simple fade instead of camera zoom to avoid API issues
            self.animation_blocks.fade_transition(duration)
        else:
            self.animation_blocks.fade_transition(duration)
    
    def _handle_highlight(self, params):
        target_id = params.get('target')
        duration = params.get('duration', 1)
        
        if target_id and target_id in self.objects:
            target_obj = self.objects[target_id]
            self.animation_blocks.highlight_pulse(target_obj, duration=duration)
    
    # Shape handlers with HIGH CONTRAST colors
    def _handle_show_arrow(self, params):
        start = self._get_position(params.get('start', 'left'))
        end = self._get_position(params.get('end', 'right'))
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.shape_blocks.show_arrow(start, end, color, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_box(self, params):
        width = params.get('width', 2)
        height = params.get('height', 1)
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 1)
        label = params.get('label', params.get('content', ''))
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.shape_blocks.show_box(width, height, position, color=color, duration=duration, label=label)
        return self._save_if_needed(obj, params)
    
    def _handle_show_circle(self, params):
        """Handle circle creation with HIGH CONTRAST"""
        radius = params.get('radius', 1.0)
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        obj = self.shape_blocks.show_circle(radius, position, color, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_icon(self, params):
        icon_type = params.get('type', 'person')
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 1)
        color = self._get_color(params.get('color', 'BLACK'))  # DEFAULT TO BLACK
        
        if icon_type == 'person':
            obj = self.shape_blocks.show_icon_person(position, color=color, duration=duration)
        elif icon_type == 'house':
            obj = self.shape_blocks.show_icon_house(position, color=color, duration=duration)
        elif icon_type == 'money':
            obj = self.shape_blocks.show_icon_money(position, color=color, duration=duration)
        elif icon_type == 'chart':
            obj = self.shape_blocks.show_icon_chart(position, color=color, duration=duration)
        
        return self._save_if_needed(obj, params)
    
    # Layout handlers (unchanged)
    def _handle_show_timeline(self, params):
        events = params.get('events', params.get('content', '').split(','))
        if isinstance(events, str):
            events = events.split(',')
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 3)
        
        obj = self.layout_blocks.create_timeline_layout(events, position, duration)
        return self._save_if_needed(obj, params)
    
    def _handle_show_steps(self, params):
        steps = params.get('steps', params.get('content', '').split('\n'))
        if isinstance(steps, str):
            steps = steps.split('\n')
        position = self._get_position(params.get('position', 'center'))
        duration = params.get('duration', 3)
        
        obj = self.layout_blocks.create_step_layout(steps, position, duration)
        return self._save_if_needed(obj, params)
    
    # Utility handlers (unchanged)
    def _handle_wait(self, params):
        duration = params.get('duration', params.get('time', 1))
        self.scene.wait(duration)
    
    def _handle_clear(self, params):
        target_id = params.get('target', 'all')
        
        if target_id == 'all':
            self.scene.clear()
            self.objects.clear()
        elif target_id in self.objects:
            obj = self.objects[target_id]
            self.scene.play(FadeOut(obj))
            del self.objects[target_id]
    
    def _handle_save_object(self, params):
        # This is handled automatically by _save_if_needed
        pass
    
    def _convert_font_size(self, size_param):
        """Convert font size parameter to numeric value with LARGER sizes"""
        if isinstance(size_param, (int, float)):
            return size_param
        
        if isinstance(size_param, str):
            # INCREASED: All sizes are now larger for better visibility
            size_map = {
                'tiny': 20,
                'small': 28,      # Was 20, now 28
                'medium': 36,     # Was 28, now 36  
                'large': 48,      # Was 36, now 48
                'xlarge': 64,     # Was 48, now 64
                'xxlarge': 80,    # Was 56, now 80
                'huge': 96        # NEW: Even larger option
            }
            return size_map.get(size_param.lower(), 36)  # Default increased to 36
        
        return 36  # Increased default from 28 to 36
    
    def _get_position(self, position_str):
        """Convert position string to Manim coordinates"""
        
        # Handle explicit coordinates like "x,y,z" or [x,y,z]
        if isinstance(position_str, list) and len(position_str) >= 2:
            return np.array([position_str[0], position_str[1], position_str[2] if len(position_str) > 2 else 0])
        
        if isinstance(position_str, str) and ',' in position_str:
            try:
                coords = [float(x.strip()) for x in position_str.split(',')]
                if len(coords) >= 2:
                    return np.array([coords[0], coords[1], coords[2] if len(coords) > 2 else 0])
            except ValueError:
                pass  # Fall through to named positions
        
        # Named position mapping with better spacing
        position_map = {
            'center': ORIGIN,
            'top': UP * 3.2,           # Higher to avoid overlap
            'bottom': DOWN * 3.2,      # Lower to avoid overlap
            'left': LEFT * 4,          # Further left
            'right': RIGHT * 4,        # Further right
            'top-left': UP * 3.2 + LEFT * 4,
            'top-right': UP * 3.2 + RIGHT * 4,
            'bottom-left': DOWN * 3.2 + LEFT * 4,
            'bottom-right': DOWN * 3.2 + RIGHT * 4,
            
            # Additional positioned areas with good spacing
            'upper-left': UP * 1.5 + LEFT * 4,
            'upper-right': UP * 1.5 + RIGHT * 4,
            'lower-left': DOWN * 1.5 + LEFT * 4,
            'lower-right': DOWN * 1.5 + RIGHT * 4,
            'mid-left': LEFT * 4,
            'mid-right': RIGHT * 4,
            'upper-center': UP * 1.5,
            'lower-center': DOWN * 1.5
        }
        
        return position_map.get(position_str, ORIGIN)
    
    def _get_color(self, color_str):
        """Convert color string to Manim color with HIGH CONTRAST mapping"""
        if not color_str:
            return style.get_color("primary")  # Default to black from style config
        
        # FIXED: High contrast color mapping
        color_map = {
            # PRIMARY COLORS - All high contrast
            'BLACK': style.get_color("black"),          # Pure black
            'WHITE': style.get_color("background"),     # Pure white
            'RED': style.get_color("red"),              # Dark red from style
            'GREEN': style.get_color("green"),          # Dark green from style  
            'BLUE': style.get_color("blue"),            # Dark blue from style
            'YELLOW': style.get_color("warning"),       # Dark yellow/orange
            'ORANGE': style.get_color("warning"),       # Dark orange
            'PURPLE': style.get_color("secondary"),     # Dark purple/gray
            
            # MANIM COLORS - Map to high contrast equivalents
            'GRAY': style.get_color("secondary"),       # Dark gray
            'LIGHT_GRAY': style.get_color("text_secondary"),  # Medium gray
            
            # ADDITIONAL NAMED COLORS - All high contrast
            'DARK_BLUE': style.get_color("blue"),
            'DARK_GREEN': style.get_color("green"), 
            'DARK_RED': style.get_color("red"),
            'DARK_GRAY': style.get_color("secondary"),
            
            # LIGHT COLORS - Convert to dark equivalents
            'LIGHT_BLUE': style.get_color("blue"),      # Convert to dark blue
            'LIGHT_GREEN': style.get_color("green"),    # Convert to dark green
            'LIGHT_RED': style.get_color("red"),        # Convert to dark red
            
            # FALLBACK MANIM COLORS - Use style equivalents
            'TEAL': style.get_color("accent"),
            'PINK': style.get_color("error"),
            'BROWN': style.get_color("warning"),
            'MAROON': style.get_color("red"),
            'GOLD': style.get_color("warning")
        }
        
        # Try to get from our high-contrast map first
        if color_str.upper() in color_map:
            return color_map[color_str.upper()]
        
        # Try to get from style config directly
        try:
            return style.get_color(color_str.lower())
        except:
            pass
        
        # FALLBACK: Try original Manim colors but warn about contrast
        manim_fallback = {
            'BLUE': BLUE,
            'RED': RED,
            'GREEN': GREEN,
            'YELLOW': YELLOW,
            'PURPLE': PURPLE,
            'ORANGE': ORANGE,
            'WHITE': WHITE,
            'BLACK': BLACK,
            'GRAY': GRAY,
            'LIGHT_GRAY': LIGHT_GRAY
        }
        
        if color_str.upper() in manim_fallback:
            color = manim_fallback[color_str.upper()]
            # Warn about potentially low contrast colors
            if color_str.upper() in ['WHITE', 'LIGHT_GRAY', 'YELLOW']:
                print(f"Warning: Using potentially low-contrast color '{color_str}' for whiteboard")
            return color
        
        # Final fallback - return black for maximum visibility
        print(f"Warning: Unknown color '{color_str}', using BLACK for visibility")
        return style.get_color("black")
    
    def _save_if_needed(self, obj, params):
        """Save object with ID if specified"""
        if 'id' in params:
            self.objects[params['id']] = obj
        else:
            # Auto-generate ID
            auto_id = f"obj_{self.object_counter}"
            self.objects[auto_id] = obj
            self.object_counter += 1
            
        return obj
    
    # NEW: Debug and utility methods
    def debug_color_mapping(self):
        """Print color mapping for debugging"""
        print("\n" + "="*50)
        print("AI INTERPRETER COLOR MAPPING DEBUG")
        print("="*50)
        
        test_colors = ['BLACK', 'WHITE', 'RED', 'GREEN', 'BLUE', 'YELLOW', 
                      'LIGHT_BLUE', 'LIGHT_GREEN', 'GRAY']
        
        for color_name in test_colors:
            try:
                color_obj = self._get_color(color_name)
                print(f"{color_name:12} -> {color_obj}")
            except Exception as e:
                print(f"{color_name:12} -> ERROR: {e}")
        
        print("="*50)
    
    def get_format_optimizations(self):
        """Get current format optimizations being applied"""
        return {
            'format_type': self.format_type,
            'theme_type': style.get_theme_type(),
            'current_theme': style.current_theme,
            'high_contrast_mode': style.get_theme_type() == "whiteboard",
            'default_text_color': 'BLACK',
            'default_stroke_color': 'BLACK',
            'font_size_multiplier': 1.3 if self.format_type == "whiteboard" else 1.0
        }
    
    def test_visibility_elements(self):
        """Create test elements to verify visibility"""
        test_group = VGroup()
        
        # Test text with different colors
        test_colors = ['BLACK', 'RED', 'BLUE', 'GREEN']
        for i, color in enumerate(test_colors):
            text_obj = self.text_blocks._create_high_visibility_text(
                f"Test {color}",
                font_size=36,
                color=self._get_color(color)
            )
            text_obj.move_to(UP * (2 - i * 0.8))
            test_group.add(text_obj)
            self.scene.play(Write(text_obj), duration=0.5)
        
        # Test shapes
        test_rect = Rectangle(width=2, height=1, stroke_color=self._get_color('BLACK'), stroke_width=4)
        test_rect.move_to(DOWN * 2)
        test_group.add(test_rect)
        self.scene.play(Create(test_rect), duration=1)
        
        return test_group
    
    def apply_format_optimizations(self, mobject):
        """Apply format-specific optimizations to any mobject"""
        if self.format_type == "whiteboard" or style.get_theme_type() == "whiteboard":
            # Apply whiteboard optimizations
            if hasattr(mobject, 'set_stroke'):
                # Ensure thick, visible strokes
                current_width = getattr(mobject, 'stroke_width', 2)
                mobject.set_stroke(width=max(current_width, 4))
                
                # Add white background stroke for contrast
                current_color = getattr(mobject, 'stroke_color', BLACK)
                mobject.set_stroke(WHITE, width=current_width * 2, opacity=0.8, background=True)
                mobject.set_stroke(current_color, width=current_width, opacity=1.0)
            
            if hasattr(mobject, 'font_size'):
                # Increase font size for whiteboard
                current_size = getattr(mobject, 'font_size', 36)
                mobject.font_size = max(current_size * 1.2, 36)
        
        return mobject