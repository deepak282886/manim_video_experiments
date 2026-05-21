import xml.etree.ElementTree as ET
import re
import math
import numpy as np
from typing import List, Dict, Any, Tuple, Optional

class SVGParser:
    """Parses SVG content and converts it to Manim-compatible format"""
    
    def __init__(self):
        self.viewbox = None
        self.svg_width = 100
        self.svg_height = 100
        self.scale_factor = 1.0
        self.parsed_elements = []
        
        # Supported SVG elements
        self.supported_elements = {
            'circle', 'rect', 'rectangle', 'line', 'path', 
            'polygon', 'polyline', 'ellipse', 'text', 'g'
        }
        
        # SVG namespace
        self.svg_namespace = {
            'svg': 'http://www.w3.org/2000/svg',
            'xlink': 'http://www.w3.org/1999/xlink'
        }
    
    def parse_svg(self, svg_content: str) -> List[Dict[str, Any]]:
        """Main function to parse SVG content and return drawable elements"""
        
        try:
            # Clean and validate SVG content
            cleaned_svg = self._clean_svg_content(svg_content)
            
            # Parse XML
            root = ET.fromstring(cleaned_svg)
            
            # Extract SVG dimensions and viewBox
            self._extract_svg_dimensions(root)
            
            # Parse all drawable elements
            self.parsed_elements = []
            self._parse_element(root)
            
            return self.parsed_elements
            
        except ET.ParseError as e:
            print(f"SVG Parse Error: {e}")
            return self._create_fallback_elements()
        except Exception as e:
            print(f"General SVG Error: {e}")
            return self._create_fallback_elements()
    
    def _clean_svg_content(self, svg_content: str) -> str:
        """Clean and prepare SVG content for parsing"""
        
        # Remove common problematic elements
        svg_content = re.sub(r'<!DOCTYPE[^>]*>', '', svg_content)
        svg_content = re.sub(r'<\?xml[^>]*\?>', '', svg_content)
        
        # Remove any content after closing </svg> tag
        svg_end_match = re.search(r'</svg>', svg_content)
        if svg_end_match:
            svg_content = svg_content[:svg_end_match.end()]
        
        # Ensure SVG has proper namespace
        if 'xmlns=' not in svg_content and '<svg' in svg_content:
            svg_content = svg_content.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"')
        
        # Handle missing closing tags for common elements
        if '</svg>' not in svg_content and '<svg' in svg_content:
            svg_content += '</svg>'
        
        return svg_content.strip()
    
    def _extract_svg_dimensions(self, root: ET.Element) -> None:
        """Extract SVG dimensions and viewBox information"""
        
        # Get width and height
        width_str = root.get('width', '100')
        height_str = root.get('height', '100')
        
        # Parse numeric values from width/height (remove units)
        self.svg_width = self._parse_dimension(width_str)
        self.svg_height = self._parse_dimension(height_str)
        
        # Get viewBox
        viewbox_str = root.get('viewBox', f'0 0 {self.svg_width} {self.svg_height}')
        viewbox_parts = viewbox_str.split()
        
        if len(viewbox_parts) == 4:
            self.viewbox = {
                'x': float(viewbox_parts[0]),
                'y': float(viewbox_parts[1]),
                'width': float(viewbox_parts[2]),
                'height': float(viewbox_parts[3])
            }
        else:
            self.viewbox = {
                'x': 0,
                'y': 0,
                'width': self.svg_width,
                'height': self.svg_height
            }
        
        # Calculate scale factor for Manim coordinate system
        self._calculate_scale_factor()
    
    def _parse_dimension(self, dim_str: str) -> float:
        """Parse dimension string and extract numeric value"""
        
        if not dim_str:
            return 100
        
        # Remove common units and extract number
        numeric_part = re.findall(r'[\d.]+', str(dim_str))
        
        if numeric_part:
            return float(numeric_part[0])
        
        return 100
    
    def _calculate_scale_factor(self) -> None:
        """Calculate appropriate scale factor for Manim coordinates"""
        
        # Manim coordinate system is typically -7 to 7 for width
        # Scale SVG to fit within reasonable bounds
        
        max_dimension = max(self.viewbox['width'], self.viewbox['height'])
        
        if max_dimension > 0:
            # Target size in Manim coordinates (fits within typical frame)
            target_size = 6.0
            self.scale_factor = target_size / max_dimension
        else:
            self.scale_factor = 0.01  # Default very small scale
    
    def _parse_element(self, element: ET.Element, parent_transform: str = "") -> None:
        """Recursively parse SVG elements"""
        
        tag_name = element.tag
        
        # Remove namespace prefix if present
        if '}' in tag_name:
            tag_name = tag_name.split('}')[1]
        
        # Get element transform
        element_transform = element.get('transform', '')
        combined_transform = self._combine_transforms(parent_transform, element_transform)
        
        # Parse based on element type
        if tag_name in self.supported_elements:
            parsed_element = self._parse_specific_element(tag_name, element, combined_transform)
            
            if parsed_element:
                self.parsed_elements.append(parsed_element)
        
        # Recursively parse child elements
        for child in element:
            self._parse_element(child, combined_transform)
    
    def _parse_specific_element(self, tag_name: str, element: ET.Element, transform: str) -> Optional[Dict[str, Any]]:
        """Parse specific SVG element types"""
        
        # Get all attributes
        attributes = dict(element.attrib)
        
        # Apply coordinate transformations
        attributes = self._apply_transforms(attributes, transform)
        
        # Parse based on type
        if tag_name == 'circle':
            return self._parse_circle(attributes, element)
        elif tag_name in ['rect', 'rectangle']:
            return self._parse_rectangle(attributes, element)
        elif tag_name == 'line':
            return self._parse_line(attributes, element)
        elif tag_name == 'path':
            return self._parse_path(attributes, element)
        elif tag_name == 'polygon':
            return self._parse_polygon(attributes, element)
        elif tag_name == 'polyline':
            return self._parse_polyline(attributes, element)
        elif tag_name == 'ellipse':
            return self._parse_ellipse(attributes, element)
        elif tag_name == 'text':
            return self._parse_text(attributes, element)
        elif tag_name == 'g':  # Group - handle child elements
            return None  # Groups are handled by recursion
        
        return None
    
    def _parse_circle(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG circle element"""
        
        cx = float(attributes.get('cx', '0'))
        cy = float(attributes.get('cy', '0'))
        r = float(attributes.get('r', '10'))
        
        # Convert to Manim coordinates
        manim_cx, manim_cy = self._svg_to_manim_coords(cx, cy)
        manim_r = r * self.scale_factor
        
        return {
            'type': 'circle',
            'attributes': {
                'cx': manim_cx,
                'cy': manim_cy,
                'r': manim_r,
                'stroke': attributes.get('stroke', 'black'),
                'stroke-width': attributes.get('stroke-width', '2'),
                'fill': attributes.get('fill', 'none')
            }
        }
    
    def _parse_rectangle(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG rectangle element"""
        
        x = float(attributes.get('x', '0'))
        y = float(attributes.get('y', '0'))
        width = float(attributes.get('width', '10'))
        height = float(attributes.get('height', '10'))
        
        # Convert to Manim coordinates
        manim_x, manim_y = self._svg_to_manim_coords(x, y)
        manim_width = width * self.scale_factor
        manim_height = height * self.scale_factor
        
        return {
            'type': 'rect',
            'attributes': {
                'x': manim_x,
                'y': manim_y,
                'width': manim_width,
                'height': manim_height,
                'stroke': attributes.get('stroke', 'black'),
                'stroke-width': attributes.get('stroke-width', '2'),
                'fill': attributes.get('fill', 'none')
            }
        }
    
    def _parse_line(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG line element"""
        
        x1 = float(attributes.get('x1', '0'))
        y1 = float(attributes.get('y1', '0'))
        x2 = float(attributes.get('x2', '0'))
        y2 = float(attributes.get('y2', '0'))
        
        # Convert to Manim coordinates
        manim_x1, manim_y1 = self._svg_to_manim_coords(x1, y1)
        manim_x2, manim_y2 = self._svg_to_manim_coords(x2, y2)
        
        return {
            'type': 'line',
            'attributes': {
                'x1': manim_x1,
                'y1': manim_y1,
                'x2': manim_x2,
                'y2': manim_y2,
                'stroke': attributes.get('stroke', 'black'),
                'stroke-width': attributes.get('stroke-width', '2')
            }
        }
    
    def _parse_path(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG path element"""
        
        path_data = attributes.get('d', '')
        
        # Convert path data to Manim-compatible format
        manim_path_data = self._convert_path_data(path_data)
        
        return {
            'type': 'path',
            'attributes': {
                'd': manim_path_data,
                'original_d': path_data,
                'stroke': attributes.get('stroke', 'black'),
                'stroke-width': attributes.get('stroke-width', '2'),
                'fill': attributes.get('fill', 'none')
            }
        }
    
    def _parse_polygon(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG polygon element"""
        
        points_str = attributes.get('points', '')
        manim_points = self._convert_points_string(points_str)
        
        return {
            'type': 'polygon',
            'attributes': {
                'points': manim_points,
                'original_points': points_str,
                'stroke': attributes.get('stroke', 'black'),
                'stroke-width': attributes.get('stroke-width', '2'),
                'fill': attributes.get('fill', 'none')
            }
        }
    
    def _parse_polyline(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG polyline element"""
        
        points_str = attributes.get('points', '')
        manim_points = self._convert_points_string(points_str)
        
        return {
            'type': 'polyline',
            'attributes': {
                'points': manim_points,
                'original_points': points_str,
                'stroke': attributes.get('stroke', 'black'),
                'stroke-width': attributes.get('stroke-width', '2')
            }
        }
    
    def _parse_ellipse(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG ellipse element"""
        
        cx = float(attributes.get('cx', '0'))
        cy = float(attributes.get('cy', '0'))
        rx = float(attributes.get('rx', '10'))
        ry = float(attributes.get('ry', '10'))
        
        # Convert to Manim coordinates
        manim_cx, manim_cy = self._svg_to_manim_coords(cx, cy)
        manim_rx = rx * self.scale_factor
        manim_ry = ry * self.scale_factor
        
        return {
            'type': 'ellipse',
            'attributes': {
                'cx': manim_cx,
                'cy': manim_cy,
                'rx': manim_rx,
                'ry': manim_ry,
                'stroke': attributes.get('stroke', 'black'),
                'stroke-width': attributes.get('stroke-width', '2'),
                'fill': attributes.get('fill', 'none')
            }
        }
    
    def _parse_text(self, attributes: Dict[str, str], element: ET.Element) -> Dict[str, Any]:
        """Parse SVG text element"""
        
        x = float(attributes.get('x', '0'))
        y = float(attributes.get('y', '0'))
        
        # Convert to Manim coordinates
        manim_x, manim_y = self._svg_to_manim_coords(x, y)
        
        # Get text content
        text_content = element.text or ""
        
        # Handle child text elements (tspan, etc.)
        for child in element:
            if child.text:
                text_content += child.text
            if child.tail:
                text_content += child.tail
        
        return {
            'type': 'text',
            'attributes': {
                'x': manim_x,
                'y': manim_y,
                'text': text_content.strip(),
                'font-size': attributes.get('font-size', '16'),
                'font-family': attributes.get('font-family', 'Arial'),
                'fill': attributes.get('fill', 'black'),
                'stroke': attributes.get('stroke', 'none')
            }
        }
    
    def _svg_to_manim_coords(self, svg_x: float, svg_y: float) -> Tuple[float, float]:
        """Convert SVG coordinates to Manim coordinate system"""
        
        if not self.viewbox:
            return svg_x * self.scale_factor, -svg_y * self.scale_factor
        
        # Normalize to viewbox
        norm_x = (svg_x - self.viewbox['x']) / self.viewbox['width']
        norm_y = (svg_y - self.viewbox['y']) / self.viewbox['height']
        
        # Convert to Manim coordinates
        # Center the content and flip Y axis (SVG Y increases down, Manim Y increases up)
        manim_x = (norm_x - 0.5) * self.viewbox['width'] * self.scale_factor
        manim_y = -(norm_y - 0.5) * self.viewbox['height'] * self.scale_factor
        
        return manim_x, manim_y
    
    def _convert_path_data(self, path_data: str) -> str:
        """Convert SVG path data to Manim-compatible coordinates"""
        
        if not path_data:
            return ""
        
        # This is a simplified path converter
        # For full SVG path support, you'd need a more comprehensive parser
        
        commands = re.findall(r'[MmLlHhVvCcSsQqTtAaZz][^MmLlHhVvCcSsQqTtAaZz]*', path_data)
        converted_commands = []
        
        for command in commands:
            cmd_letter = command[0]
            coords_str = command[1:].strip()
            
            if coords_str:
                # Extract coordinates
                coords = re.findall(r'-?\d+\.?\d*', coords_str)
                coords = [float(c) for c in coords]
                
                # Convert coordinate pairs
                converted_coords = []
                for i in range(0, len(coords), 2):
                    if i + 1 < len(coords):
                        svg_x, svg_y = coords[i], coords[i + 1]
                        manim_x, manim_y = self._svg_to_manim_coords(svg_x, svg_y)
                        converted_coords.extend([manim_x, manim_y])
                
                # Rebuild command
                converted_cmd = cmd_letter + ' ' + ' '.join(map(str, converted_coords))
                converted_commands.append(converted_cmd)
            else:
                converted_commands.append(command)
        
        return ' '.join(converted_commands)
    
    def _convert_points_string(self, points_str: str) -> str:
        """Convert SVG points string to Manim coordinates"""
        
        if not points_str:
            return ""
        
        # Extract coordinate pairs
        coords = re.findall(r'-?\d+\.?\d*', points_str)
        
        if len(coords) < 2:
            return ""
        
        converted_points = []
        
        for i in range(0, len(coords), 2):
            if i + 1 < len(coords):
                svg_x, svg_y = float(coords[i]), float(coords[i + 1])
                manim_x, manim_y = self._svg_to_manim_coords(svg_x, svg_y)
                converted_points.append(f"{manim_x},{manim_y}")
        
        return " ".join(converted_points)
    
    def _apply_transforms(self, attributes: Dict[str, str], transform: str) -> Dict[str, str]:
        """Apply SVG transforms to element attributes"""
        
        if not transform:
            return attributes
        
        # This is a simplified transform parser
        # For full transform support, you'd need matrix transformations
        
        # Handle translate transform
        translate_match = re.search(r'translate\s*\(\s*([^)]+)\)', transform)
        if translate_match:
            translate_params = translate_match.group(1).split(',')
            if len(translate_params) >= 2:
                tx = float(translate_params[0].strip())
                ty = float(translate_params[1].strip())
                
                # Apply translation to position attributes
                for attr in ['x', 'y', 'cx', 'cy', 'x1', 'y1', 'x2', 'y2']:
                    if attr in attributes:
                        if attr in ['x', 'cx', 'x1', 'x2']:
                            attributes[attr] = str(float(attributes[attr]) + tx)
                        elif attr in ['y', 'cy', 'y1', 'y2']:
                            attributes[attr] = str(float(attributes[attr]) + ty)
        
        # Handle scale transform
        scale_match = re.search(r'scale\s*\(\s*([^)]+)\)', transform)
        if scale_match:
            scale_params = scale_match.group(1).split(',')
            scale_x = float(scale_params[0].strip())
            scale_y = float(scale_params[1].strip()) if len(scale_params) > 1 else scale_x
            
            # Apply scaling to size attributes
            for attr in ['width', 'height', 'r', 'rx', 'ry']:
                if attr in attributes:
                    if attr in ['width', 'rx']:
                        attributes[attr] = str(float(attributes[attr]) * scale_x)
                    elif attr in ['height', 'ry']:
                        attributes[attr] = str(float(attributes[attr]) * scale_y)
                    elif attr == 'r':
                        attributes[attr] = str(float(attributes[attr]) * max(scale_x, scale_y))
        
        return attributes
    
    def _combine_transforms(self, parent_transform: str, element_transform: str) -> str:
        """Combine parent and element transforms"""
        
        if not parent_transform:
            return element_transform
        if not element_transform:
            return parent_transform
        
        # Simple concatenation - for full support, you'd need matrix multiplication
        return f"{parent_transform} {element_transform}"
    
    def _create_fallback_elements(self) -> List[Dict[str, Any]]:
        """Create fallback elements when parsing fails"""
        
        return [{
            'type': 'rect',
            'attributes': {
                'x': -1,
                'y': -0.5,
                'width': 2,
                'height': 1,
                'stroke': 'gray',
                'stroke-width': '2',
                'fill': 'none'
            }
        }]
    
    def get_svg_bounds(self) -> Dict[str, float]:
        """Get bounding box of parsed SVG"""
        
        if not self.viewbox:
            return {'x': 0, 'y': 0, 'width': 0, 'height': 0}
        
        # Convert viewbox to Manim coordinates
        min_x, min_y = self._svg_to_manim_coords(self.viewbox['x'], self.viewbox['y'])
        max_x, max_y = self._svg_to_manim_coords(
            self.viewbox['x'] + self.viewbox['width'],
            self.viewbox['y'] + self.viewbox['height']
        )
        
        return {
            'x': min_x,
            'y': max_y,  # Flipped due to coordinate system
            'width': max_x - min_x,
            'height': min_y - max_y  # Flipped due to coordinate system
        }
    
    def validate_svg_structure(self, svg_content: str) -> Tuple[bool, str]:
        """Validate SVG structure and return validation result"""
        
        if not svg_content.strip():
            return False, "Empty SVG content"
        
        if not svg_content.strip().startswith('<svg'):
            return False, "Content must start with <svg> tag"
        
        if not svg_content.strip().endswith('</svg>'):
            return False, "Content must end with </svg> tag"
        
        # Check for basic XML validity
        try:
            ET.fromstring(self._clean_svg_content(svg_content))
            return True, "Valid SVG structure"
        except ET.ParseError as e:
            return False, f"XML parse error: {e}"
    
    def extract_svg_metadata(self, svg_content: str) -> Dict[str, Any]:
        """Extract metadata from SVG content"""
        
        metadata = {
            'has_viewbox': False,
            'element_count': 0,
            'element_types': set(),
            'has_text': False,
            'has_paths': False,
            'complexity_score': 0
        }
        
        try:
            root = ET.fromstring(self._clean_svg_content(svg_content))
            
            # Check for viewBox
            if root.get('viewBox'):
                metadata['has_viewbox'] = True
            
            # Count elements and types
            for elem in root.iter():
                tag_name = elem.tag
                if '}' in tag_name:
                    tag_name = tag_name.split('}')[1]
                
                if tag_name in self.supported_elements:
                    metadata['element_count'] += 1
                    metadata['element_types'].add(tag_name)
                    
                    if tag_name == 'text':
                        metadata['has_text'] = True
                    elif tag_name == 'path':
                        metadata['has_paths'] = True
            
            # Calculate complexity score
            metadata['complexity_score'] = (
                metadata['element_count'] * 2 +
                len(metadata['element_types']) * 5 +
                (10 if metadata['has_paths'] else 0) +
                (5 if metadata['has_text'] else 0)
            )
            
            # Convert set to list for JSON serialization
            metadata['element_types'] = list(metadata['element_types'])
            
        except Exception as e:
            print(f"Error extracting metadata: {e}")
        
        return metadata