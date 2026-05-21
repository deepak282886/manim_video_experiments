from manim import *
import colorsys
import numpy as np

class StyleConfig:
    """Manages colors, fonts, and consistent styling across all blocks with whiteboard and reel support - FINAL FIXED VERSION"""
    
    def __init__(self):
        self.current_theme = "whiteboard_clean"
        self.themes = self._initialize_themes()
        self.fonts = self._initialize_fonts()
        self.animation_defaults = self._initialize_animation_defaults()
        self.stroke_styles = self._initialize_stroke_styles()
        self.reel_styles = self._initialize_reel_styles()
        
    def _initialize_themes(self):
        """Define color themes for different video styles including whiteboard and reel themes"""
        return {
            # Original themes
            "modern_blue": {
                "primary": "#2563EB",
                "secondary": "#3B82F6",
                "accent": "#60A5FA",
                "success": "#10B981",
                "warning": "#F59E0B",
                "error": "#EF4444",
                "background": "#F8FAFC",
                "text_primary": "#1E293B",
                "text_secondary": "#64748B",
                "border": "#E2E8F0"
            },
            
            "vibrant_gradient": {
                "primary": "#8B5CF6",
                "secondary": "#A78BFA",
                "accent": "#F59E0B",
                "success": "#06D6A0",
                "warning": "#FFD60A",
                "error": "#FF006E",
                "background": "#0F0F23",
                "text_primary": "#FFFFFF",
                "text_secondary": "#A1A1AA",
                "border": "#374151"
            },
            
            "minimalist_gray": {
                "primary": "#111827",
                "secondary": "#374151",
                "accent": "#6B7280",
                "success": "#059669",
                "warning": "#D97706",
                "error": "#DC2626",
                "background": "#FFFFFF",
                "text_primary": "#111827",
                "text_secondary": "#6B7280",
                "border": "#D1D5DB"
            },
            
            # FIXED WHITEBOARD THEMES - MAXIMUM CONTRAST WITH WINDOWS-SAFE FONTS
            "whiteboard_clean": {
                "primary": "#000000",        # Pure black for main content - BOLD
                "secondary": "#1A1A1A",      # Very dark gray for secondary - BOLD
                "accent": "#003399",         # Dark blue for highlights - BOLD
                "success": "#006600",        # Dark green for success/correct - BOLD
                "warning": "#CC6600",        # Dark orange for attention - BOLD
                "error": "#CC0000",          # Dark red for errors/important - BOLD
                "background": "#FFFFFF",     # Pure white background
                "text_primary": "#000000",   # Pure black text - MAXIMUM CONTRAST
                "text_secondary": "#333333", # Dark gray text - HIGH CONTRAST
                "border": "#666666",         # Medium gray borders - VISIBLE
                "highlight": "#FFCC00",      # Dark yellow highlights - BOLD
                "eraser": "#FFFFFF",         # White for erasing
                "blue": "#000080",           # Dark blue instead of light blue
                "green": "#006600",          # Dark green instead of light green
                "red": "#CC0000",            # Dark red for visibility
                "black": "#000000"           # Pure black
            },
            
            "whiteboard_colored": {
                "primary": "#1A1A2E",        # Very dark blue-gray - BOLD
                "secondary": "#16213E",      # Dark blue - BOLD
                "accent": "#0F3460",         # Dark blue accent - BOLD
                "success": "#0D5016",        # Dark green - BOLD
                "warning": "#8B4513",        # Dark brown/orange - BOLD
                "error": "#8B0000",          # Dark red - BOLD
                "background": "#F5F5F5",     # Light gray background
                "text_primary": "#000000",   # Pure black text - MAXIMUM CONTRAST
                "text_secondary": "#2C2C2C", # Very dark gray - HIGH CONTRAST
                "border": "#666666",         # Dark border - VISIBLE
                "highlight": "#B8860B",      # Dark gold highlight - BOLD
                "eraser": "#F5F5F5",         # Background color for erasing
                "blue": "#000080",           # Dark blue
                "green": "#006600",          # Dark green
                "red": "#CC0000",            # Dark red
                "black": "#000000"           # Pure black
            },
            
            "whiteboard_sketch": {
                "primary": "#000000",        # Pure black - MAXIMUM CONTRAST
                "secondary": "#2F2F2F",      # Very dark gray - BOLD
                "accent": "#CC4400",         # Dark orange accent - BOLD
                "success": "#228B22",        # Forest green - BOLD
                "warning": "#DAA520",        # Dark yellow - BOLD
                "error": "#B22222",          # Fire brick red - BOLD
                "background": "#FAFAFA",     # Very light gray
                "text_primary": "#000000",   # Pure black - MAXIMUM CONTRAST
                "text_secondary": "#404040", # Dark gray - HIGH CONTRAST
                "border": "#808080",         # Medium gray border - VISIBLE
                "highlight": "#FFD700",      # Gold highlight - BOLD
                "eraser": "#FAFAFA",         # Background for erasing
                "blue": "#000080",           # Dark blue
                "green": "#006600",          # Dark green
                "red": "#CC0000",            # Dark red
                "black": "#000000"           # Pure black
            },
            
            # NEW REEL THEMES (mobile-optimized)
            "reel_vibrant": {
                "primary": "#FF0050",        # Instagram pink
                "secondary": "#FF6B00",      # Orange
                "accent": "#00D4FF",         # Cyan
                "success": "#00FF88",        # Neon green
                "warning": "#FFD700",        # Gold
                "error": "#FF1744",          # Red
                "background": "#000000",     # Black background
                "text_primary": "#FFFFFF",   # White text
                "text_secondary": "#CCCCCC", # Light gray
                "border": "#333333",         # Dark border
                "highlight": "#FFFF00",      # Bright yellow
                "gradient_start": "#FF0050", # For gradients
                "gradient_end": "#00D4FF"
            },
            
            "reel_pastel": {
                "primary": "#FF9AA2",        # Pastel pink
                "secondary": "#FFB7B2",      # Pastel coral
                "accent": "#FFDAC1",         # Pastel peach
                "success": "#E2F0CB",        # Pastel green
                "warning": "#B5EAD7",        # Pastel mint
                "error": "#C7CEEA",          # Pastel purple
                "background": "#FFFFFF",     # White background
                "text_primary": "#2C3E50",   # Dark blue-gray
                "text_secondary": "#7F8C8D", # Medium gray
                "border": "#ECF0F1",         # Very light gray
                "highlight": "#F39C12",      # Orange highlight
                "gradient_start": "#FF9AA2",
                "gradient_end": "#C7CEEA"
            },
            
            "reel_neon": {
                "primary": "#00FFFF",        # Cyan
                "secondary": "#FF00FF",      # Magenta
                "accent": "#FFFF00",         # Yellow
                "success": "#00FF00",        # Lime
                "warning": "#FF8000",        # Orange
                "error": "#FF0080",          # Hot pink
                "background": "#000011",     # Very dark blue
                "text_primary": "#FFFFFF",   # White
                "text_secondary": "#AAAAAA", # Light gray
                "border": "#333366",         # Dark blue-gray
                "highlight": "#FFFF00",      # Yellow
                "glow": "#00FFFF",           # Cyan glow
                "gradient_start": "#00FFFF",
                "gradient_end": "#FF00FF"
            },
            
            # Legacy themes
            "warm_sunset": {
                "primary": "#DC2626",
                "secondary": "#EA580C",
                "accent": "#F59E0B",
                "success": "#16A34A",
                "warning": "#CA8A04",
                "error": "#BE123C",
                "background": "#FEF3C7",
                "text_primary": "#92400E",
                "text_secondary": "#D97706",
                "border": "#FDE68A"
            },
            
            "tech_neon": {
                "primary": "#00F5FF",
                "secondary": "#FF1493",
                "accent": "#00FF00",
                "success": "#32CD32",
                "warning": "#FFD700",
                "error": "#FF4500",
                "background": "#000000",
                "text_primary": "#FFFFFF",
                "text_secondary": "#B0B0B0",
                "border": "#333333"
            }
        }
    
    def _initialize_fonts(self):
        """Define font configurations using MANIM DEFAULTS only - no custom fonts to avoid warnings"""
        return {
            "title": {
                "family": None,             # USE MANIM DEFAULT - no font specification
                "weight": "BOLD",
                "size_large": 72,           # INCREASED: Even larger for titles
                "size_medium": 64,          # INCREASED
                "size_small": 56,           # INCREASED
                "reel_size_large": 60,
                "reel_size_medium": 52,
                "reel_size_small": 44,
                "stroke_width": 5           # INCREASED: Thicker stroke
            },
            "subtitle": {
                "family": None,             # USE MANIM DEFAULT - no font specification
                "weight": "BOLD",           
                "size_large": 56,           # INCREASED
                "size_medium": 48,          # INCREASED
                "size_small": 42,           # INCREASED
                "reel_size_large": 44,
                "reel_size_medium": 38,
                "reel_size_small": 32,
                "stroke_width": 4           # INCREASED: Thicker stroke
            },
            "body": {
                "family": None,             # USE MANIM DEFAULT - no font specification
                "weight": "BOLD",           # FORCED BOLD for visibility
                "size_large": 44,           # INCREASED
                "size_medium": 38,          # INCREASED
                "size_small": 32,           # INCREASED
                "reel_size_large": 32,
                "reel_size_medium": 28,
                "reel_size_small": 24,
                "stroke_width": 3           # INCREASED
            },
            "caption": {
                "family": None,             # USE MANIM DEFAULT - no font specification
                "weight": "BOLD",           # FORCED BOLD
                "size_large": 32,           # INCREASED
                "size_medium": 28,          # INCREASED
                "size_small": 24,           # INCREASED
                "reel_size_large": 26,
                "reel_size_medium": 22,
                "reel_size_small": 18,
                "stroke_width": 2           # INCREASED
            },
            "handwriting": {
                "family": None,             # USE MANIM DEFAULT - no custom handwriting font
                "weight": "BOLD",           # FORCED BOLD
                "size_large": 52,           # INCREASED
                "size_medium": 44,          # INCREASED
                "size_small": 36,           # INCREASED
                "reel_size_large": 40,
                "reel_size_medium": 34,
                "reel_size_small": 28,
                "stroke_width": 4           # THICK stroke for handwriting effect
            },
            "marker": {
                "family": None,             # USE MANIM DEFAULT - no custom marker font
                "weight": "BOLD",           
                "size_large": 60,           # INCREASED: Much larger
                "size_medium": 52,          # INCREASED
                "size_small": 44,           # INCREASED
                "reel_size_large": 48,
                "reel_size_medium": 40,
                "reel_size_small": 34,
                "stroke_width": 6           # VERY thick stroke like marker
            },
            "chalk": {
                "family": None,             # USE MANIM DEFAULT - no custom chalk font
                "weight": "BOLD",           # FORCED BOLD
                "size_large": 54,           # INCREASED
                "size_medium": 46,          # INCREASED
                "size_small": 38,           # INCREASED
                "reel_size_large": 42,
                "reel_size_medium": 36,
                "reel_size_small": 30,
                "stroke_width": 4           # THICK stroke for chalk effect
            },
            "code": {
                "family": None,             # USE MANIM DEFAULT - no custom code font
                "weight": "BOLD",           # FORCED BOLD
                "size_large": 36,           # INCREASED
                "size_medium": 32,          # INCREASED
                "size_small": 28,           # INCREASED
                "reel_size_large": 28,
                "reel_size_medium": 24,
                "reel_size_small": 20,
                "stroke_width": 2           # Light stroke for code
            }
        }
    
    def _initialize_animation_defaults(self):
        """Define default animation timings and easings with format-specific options"""
        return {
            "standard": {
                "fast": 0.5,
                "normal": 1.0,
                "slow": 2.0,
                "very_slow": 3.0
            },
            "whiteboard": {
                "fast": 0.8,    # Slightly slower for drawing effect
                "normal": 1.5,
                "slow": 2.5,
                "very_slow": 4.0
            },
            "reel": {
                "fast": 0.3,    # Much faster for mobile attention
                "normal": 0.8,
                "slow": 1.5,
                "very_slow": 2.0
            },
            "easing": {
                "smooth": rate_functions.smooth,
                "ease_in": rate_functions.ease_in_sine,
                "ease_out": rate_functions.ease_out_sine,
                "bounce": rate_functions.ease_out_bounce,
                "elastic": rate_functions.ease_out_elastic,
                "drawing": rate_functions.ease_out_quart,  # Good for drawing animations
                "writing": lambda t: np.clip(t * 1.2, 0, 1)  # Custom for writing
            }
        }
    
    def _initialize_stroke_styles(self):
        """Define stroke styles for whiteboard animations with MAXIMUM THICKNESS"""
        return {
            "smooth": {
                "stroke_width": 6,        # INCREASED: Was 5, now 6
                "roughness": 0,
                "hand_drawn": False
            },
            "sketchy": {
                "stroke_width": 5,        # INCREASED: Was 4, now 5
                "roughness": 0.3,
                "hand_drawn": True,
                "variation": 0.1
            },
            "rough": {
                "stroke_width": 7,        # INCREASED: Was 6, now 7
                "roughness": 0.5,
                "hand_drawn": True,
                "variation": 0.2
            },
            "marker": {
                "stroke_width": 10,       # INCREASED: Was 8, now 10 (extra thick marker)
                "roughness": 0.1,
                "hand_drawn": False,
                "opacity": 0.95           # INCREASED: Was 0.9, now 0.95
            },
            "chalk": {
                "stroke_width": 8,        # INCREASED: Was 7, now 8
                "roughness": 0.4,
                "hand_drawn": True,
                "opacity": 0.98,          # INCREASED: Was 0.95, now 0.98
                "texture": True
            },
            "pen": {
                "stroke_width": 4,        # INCREASED: Was 3, now 4
                "roughness": 0,
                "hand_drawn": False,
                "precision": True
            }
        }
    
    def _initialize_reel_styles(self):
        """Define styles optimized for mobile reels"""
        return {
            "layout": {
                "safe_area_top": 0.15,     # 15% from top for UI elements
                "safe_area_bottom": 0.20,  # 20% from bottom for UI
                "content_width": 0.85,     # 85% of screen width
                "title_position": 0.75,    # 75% from bottom
                "content_position": 0.45,  # 45% from bottom
                "cta_position": 0.15       # 15% from bottom
            },
            "text": {
                "max_lines": 3,            # Maximum lines per text block
                "line_spacing": 1.2,       # Line spacing ratio
                "bold_keywords": True,     # Auto-bold important words
                "emoji_support": True      # Enhanced emoji support
            },
            "animations": {
                "entrance_delay": 0.2,     # Delay between element entrances
                "attention_pulse": True,   # Pulse important elements
                "swipe_transitions": True, # Mobile-style transitions
                "zoom_emphasis": True      # Zoom for emphasis
            },
            "colors": {
                "high_contrast": True,     # High contrast for mobile
                "vibrant_accents": True,   # Vibrant accent colors
                "gradient_backgrounds": True # Gradient support
            }
        }
    
    def set_theme(self, theme_name):
        """Change the current color theme"""
        if theme_name in self.themes:
            self.current_theme = theme_name
        else:
            raise ValueError(f"Theme '{theme_name}' not found. Available themes: {list(self.themes.keys())}")
    
    def get_theme_type(self):
        """Get the type of current theme"""
        if "whiteboard" in self.current_theme:
            return "whiteboard"
        elif "reel" in self.current_theme:
            return "reel"
        else:
            return "standard"
    
    def get_color(self, color_role, opacity=1.0, format_type=None):
        """Get color by role from current theme with format-specific adjustments"""
        theme = self.themes[self.current_theme]
        
        # ENHANCED: Handle common color names for scripts
        color_mapping = {
            "BLACK": "black",
            "WHITE": "background",  # White background
            "RED": "red", 
            "GREEN": "green",
            "BLUE": "blue",
            "YELLOW": "warning",
            "ORANGE": "warning"
        }
        
        # Check if it's a direct color name
        if color_role.upper() in color_mapping:
            color_role = color_mapping[color_role.upper()]
        
        if color_role not in theme:
            # Fallback to primary color
            color_role = "primary"
        
        hex_color = theme[color_role]
        
        # Convert hex to RGB
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        # Convert to Manim color format (0-1 range)
        manim_rgb = [c/255.0 for c in rgb]
        
        # Create Manim color
        color = rgb_to_color(manim_rgb)
        
        # Apply format-specific adjustments
        if format_type == "reel" and self.reel_styles["colors"]["high_contrast"]:
            # Increase contrast for mobile viewing
            if color_role in ["text_primary", "primary"]:
                # Make darker colors darker
                color = interpolate_color(color, BLACK, 0.2)
            elif color_role in ["accent", "warning"]:
                # Make accent colors more vibrant
                color = interpolate_color(color, WHITE, -0.1)
        
        if opacity != 1.0:
            color = color.copy()
            color = color.set_opacity(opacity)
        
        return color
    
    def get_stroke_style(self, style_name="smooth"):
        """Get stroke style configuration for whiteboard animations"""
        if style_name in self.stroke_styles:
            return self.stroke_styles[style_name].copy()
        return self.stroke_styles["smooth"].copy()
    
    def get_reel_layout(self):
        """Get reel layout configuration"""
        return self.reel_styles["layout"].copy()
    
    def get_font_config(self, font_type="body", size="medium", format_type=None):
        """Get font configuration with format-specific sizing"""
        if font_type not in self.fonts:
            font_type = "body"
        
        font_config = self.fonts[font_type].copy()
        
        # Determine size key based on format
        if format_type == "reel":
            size_key = f"reel_size_{size}"
        else:
            size_key = f"size_{size}"
        
        if size_key in font_config:
            font_config["size"] = font_config[size_key]
        else:
            # Fallback to standard size
            font_config["size"] = font_config.get(f"size_{size}", font_config["size_medium"])
        
        return font_config
    
    def create_styled_text(self, text, style="body", size="medium", color_role="text_primary", format_type=None):
        """Create text with MAXIMUM visibility using MANIM DEFAULT fonts only - FIXED VERSION"""
        font_config = self.get_font_config(style, size, format_type)
        color = self.get_color(color_role, format_type=format_type)
        
        # Apply reel-specific text enhancements
        if format_type == "reel" and self.reel_styles["text"]["bold_keywords"]:
            # Bold common keywords for emphasis
            keywords = ["important", "key", "tip", "secret", "amazing", "incredible"]
            for keyword in keywords:
                if keyword.lower() in text.lower():
                    font_config["weight"] = "BOLD"
                    break
        
        # FIXED: Handle None font family properly
        if font_config["family"] is None:
            # Use Manim default font - NO font parameter
            text_obj = Text(
                text,
                font_size=font_config["size"],
                color=color,
                weight=font_config.get("weight", NORMAL)
            )
        else:
            # Use specified font family
            text_obj = Text(
                text,
                font=font_config["family"],
                font_size=font_config["size"],
                color=color,
                weight=font_config.get("weight", NORMAL)
            )
        
        # ENHANCED: Add stroke outline for better visibility on whiteboard
        if format_type == "whiteboard" or self.get_theme_type() == "whiteboard":
            stroke_width = font_config.get("stroke_width", 3)
            text_obj.set_stroke(WHITE, width=stroke_width * 2, opacity=0.9, background=True)
            text_obj.set_stroke(color, width=stroke_width, opacity=1.0)
        
        return text_obj
    
    def create_whiteboard_text(self, text, style="handwriting", size="medium", color_role="text_primary"):
        """Create text optimized for whiteboard animations with MAXIMUM visibility"""
        if style not in ["handwriting", "marker", "chalk"]:
            style = "handwriting"
        
        return self.create_styled_text(text, style, size, color_role, format_type="whiteboard")
    
    def create_reel_text(self, text, style="body", size="medium", color_role="text_primary", emphasis=False):
        """Create text optimized for mobile reels"""
        if emphasis:
            size = "large"
            color_role = "accent"
        
        return self.create_styled_text(text, style, size, color_role, format_type="reel")
    
    def create_styled_svg_stroke(self, svg_element, style="smooth", color_role="primary"):
        """Apply styled stroke to SVG elements with increased thickness"""
        stroke_config = self.get_stroke_style(style)
        color = self.get_color(color_role)
        
        # Apply stroke properties with increased width
        svg_element.set_stroke(color=color, width=stroke_config["stroke_width"])
        
        if stroke_config.get("opacity"):
            svg_element.set_stroke(opacity=stroke_config["opacity"])
        
        return svg_element
    
    def create_drawing_animation(self, mobject, style="smooth", duration=1.0, format_type=None):
        """Create drawing animation with style-appropriate timing"""
        
        # Get timing based on format
        timing_config = self.animation_defaults.get(format_type, self.animation_defaults["standard"])
        adjusted_duration = duration * timing_config.get("normal", 1.0)
        
        # Get easing based on style
        if style in ["sketchy", "rough"]:
            easing = self.animation_defaults["easing"]["drawing"]
        elif style == "handwriting":
            easing = self.animation_defaults["easing"]["writing"]
        else:
            easing = self.animation_defaults["easing"]["smooth"]
        
        return Create(mobject, rate_func=easing, run_time=adjusted_duration)
    
    def create_reel_gradient_background(self):
        """Create gradient background for reels"""
        if "gradient_start" in self.themes[self.current_theme]:
            start_color = self.get_color("gradient_start")
            end_color = self.get_color("gradient_end")
            
            # Create gradient rectangle
            gradient = Rectangle(
                width=config.frame_width,
                height=config.frame_height,
                fill_opacity=1
            )
            
            # Apply gradient (simplified - Manim doesn't have built-in gradients)
            gradient.set_fill(color=[start_color, end_color])
            
            return gradient
        
        return None
    
    def position_for_reel(self, element, position_type="content"):
        """Position elements according to reel safe areas"""
        layout = self.get_reel_layout()
        
        frame_height = config.frame_height
        
        position_map = {
            "title": UP * (frame_height * layout["title_position"] - frame_height/2),
            "content": UP * (frame_height * layout["content_position"] - frame_height/2),
            "cta": UP * (frame_height * layout["cta_position"] - frame_height/2),
            "center": ORIGIN
        }
        
        return position_map.get(position_type, ORIGIN)
    
    def get_complementary_colors(self, base_color_role, count=3):
        """Generate complementary colors based on base color"""
        base_color = self.get_color(base_color_role)
        
        # Convert to HSV for easier manipulation
        rgb = color_to_rgb(base_color)
        hsv = colorsys.rgb_to_hsv(*rgb)
        
        colors = [base_color]
        
        for i in range(1, count):
            # Shift hue by equal amounts around color wheel
            new_hue = (hsv[0] + (i * (1.0 / count))) % 1.0
            new_rgb = colorsys.hsv_to_rgb(new_hue, hsv[1], hsv[2])
            new_color = rgb_to_color(new_rgb)
            colors.append(new_color)
        
        return colors
    
    def get_chart_colors(self, count=5, format_type=None):
        """Get distinct colors for charts and graphs with format optimization"""
        
        # Base colors - ALL HIGH CONTRAST for whiteboard
        base_colors = [
            self.get_color("primary", format_type=format_type),      # Black
            self.get_color("red", format_type=format_type),          # Dark red
            self.get_color("blue", format_type=format_type),         # Dark blue
            self.get_color("green", format_type=format_type),        # Dark green
            self.get_color("warning", format_type=format_type)       # Dark orange
        ]
        
        if count <= len(base_colors):
            return base_colors[:count]
        
        # Generate additional colors
        additional_colors = self.get_complementary_colors("primary", count - len(base_colors))
        return base_colors + additional_colors[1:]  # Skip first (duplicate of primary)
    
    def create_hand_drawn_effect(self, path, roughness=0.3):
        """Create hand-drawn effect by adding controlled randomness to path"""
        if roughness <= 0:
            return path
        
        # Add slight variations to path points
        points = path.get_all_points()
        
        for i, point in enumerate(points):
            if i % 3 == 0:  # Only modify control points
                variation = np.random.normal(0, roughness * 0.1, 3)
                variation[2] = 0  # Keep z-coordinate unchanged
                points[i] += variation
        
        new_path = VMobject()
        new_path.set_points(points)
        new_path.match_style(path)
        
        return new_path
    
    def apply_reel_emphasis(self, mobject):
        """Apply reel-style emphasis effects"""
        if not self.reel_styles["animations"]["attention_pulse"]:
            return mobject
        
        # Add pulsing effect
        emphasis = mobject.copy()
        emphasis.scale(1.1)
        emphasis.set_stroke(width=6)
        emphasis.set_fill(opacity=0.3)
        
        return VGroup(mobject, emphasis)
    
    def get_whiteboard_eraser_color(self):
        """Get the eraser color for whiteboard animations"""
        return self.get_color("eraser")
    
    def create_theme_preview(self, format_type=None):
        """Create a scene showing all colors in current theme"""
        preview_objects = VGroup()
        
        theme = self.themes[self.current_theme]
        roles = list(theme.keys())
        
        # Create color swatches
        for i, role in enumerate(roles):
            color = self.get_color(role, format_type=format_type)
            
            # Color swatch
            swatch = Rectangle(width=1.5, height=0.8, fill_color=color, fill_opacity=1)
            
            # Label
            label_color = WHITE if role == "background" else self.get_color("text_primary")
            label = Text(role.replace('_', ' ').title(), font_size=16, color=label_color)
            label.next_to(swatch, DOWN, buff=0.1)
            
            color_item = VGroup(swatch, label)
            
            # Arrange in grid
            cols = 4 if format_type == "reel" else 3
            row = i // cols
            col = i % cols
            color_item.move_to(RIGHT * (col - cols/2 + 0.5) * 2.0 + UP * (2 - row) * 1.2)
            
            preview_objects.add(color_item)
        
        # Add theme title
        title_text = f"Theme: {self.current_theme.replace('_', ' ').title()}"
        if format_type:
            title_text += f" ({format_type.title()})"
        
        theme_title = Text(title_text, font_size=32, color=self.get_color("text_primary"))
        theme_title.move_to(UP * 3.5)
        
        preview_objects.add(theme_title)
        
        return preview_objects
    
    def get_animation_duration(self, speed="normal", format_type=None):
        """Get animation duration by speed and format"""
        timing_config = self.animation_defaults.get(format_type, self.animation_defaults["standard"])
        return timing_config.get(speed, 1.0)
    
    def optimize_for_format(self, mobject, format_type):
        """Apply format-specific optimizations to mobject with ENHANCED visibility"""
        if format_type == "reel":
            # Scale for mobile viewing
            if hasattr(mobject, 'font_size'):
                mobject.scale(1.2)  # Slightly larger for mobile
            
            # Increase stroke width for visibility
            if hasattr(mobject, 'set_stroke'):
                current_width = getattr(mobject, 'stroke_width', 2)
                mobject.set_stroke(width=max(current_width * 1.5, 3))
        
        elif format_type == "whiteboard":
            # Apply hand-drawn style if enabled
            theme_type = self.get_theme_type()
            if "sketch" in theme_type:
                mobject = self.create_hand_drawn_effect(mobject, 0.2)
            
            # ENHANCED: Force high visibility for whiteboard
            if hasattr(mobject, 'set_stroke'):
                # Add thick white outline for contrast
                current_width = getattr(mobject, 'stroke_width', 2)
                mobject.set_stroke(WHITE, width=max(current_width * 2, 4), opacity=0.8, background=True)
                mobject.set_stroke(BLACK, width=current_width, opacity=1.0)
        
        return mobject
    
    def export_theme(self, theme_name, filepath):
        """Export theme to JSON file"""
        if theme_name not in self.themes:
            raise ValueError(f"Theme '{theme_name}' not found")
        
        import json
        
        theme_data = {
            "name": theme_name,
            "colors": self.themes[theme_name],
            "theme_type": "whiteboard" if "whiteboard" in theme_name else "reel" if "reel" in theme_name else "standard"
        }
        
        with open(filepath, 'w') as f:
            json.dump(theme_data, f, indent=2)
        
        print(f"Theme exported to {filepath}")
    
    def import_theme(self, filepath):
        """Import theme from JSON file"""
        import json
        
        with open(filepath, 'r') as f:
            theme_data = json.load(f)
        
        theme_name = theme_data["name"]
        self.themes[theme_name] = theme_data["colors"]
        
        print(f"Theme '{theme_name}' imported successfully")
        return theme_name
    
    # ENHANCED METHODS FOR MAXIMUM WHITEBOARD VISIBILITY
    
    def create_high_contrast_text(self, text, style="marker", size="large", color="BLACK"):
        """Create maximum visibility text for whiteboard using MANIM DEFAULT fonts only - FIXED VERSION"""
        font_config = self.get_font_config(style, size, "whiteboard")
        text_color = self.get_color(color)
        
        # FIXED: Handle None font family properly
        if font_config["family"] is None:
            # Use Manim default font - NO font parameter
            text_obj = Text(
                text,
                font_size=font_config["size"],
                color=text_color,
                weight="BOLD"  # Always bold for whiteboard
            )
        else:
            # Use specified font family
            text_obj = Text(
                text,
                font=font_config["family"],
                font_size=font_config["size"],
                color=text_color,
                weight="BOLD"  # Always bold for whiteboard
            )
        
        # Add EXTRA thick white stroke outline for maximum contrast
        stroke_width = font_config.get("stroke_width", 4)
        text_obj.set_stroke(WHITE, width=stroke_width * 3, opacity=0.95, background=True)
        text_obj.set_stroke(text_color, width=stroke_width, opacity=1.0)
        
        return text_obj
    
    def get_high_contrast_color(self, color_name):
        """Get high contrast version of any color for whiteboard"""
        # ENHANCED: More comprehensive color mapping
        contrast_mapping = {
            # Light colors to dark equivalents
            "lightblue": "blue",
            "lightgreen": "green", 
            "lightred": "red",
            "lightyellow": "warning",
            "lightgray": "secondary",
            "lightgrey": "secondary",
            
            # Standard colors to high contrast versions
            "gray": "secondary",
            "grey": "secondary",
            "blue": "blue",
            "green": "green",
            "red": "red",
            "yellow": "warning",
            "orange": "warning",
            "black": "black",
            "white": "background",
            
            # Additional mappings
            "purple": "secondary",
            "pink": "error",
            "brown": "warning",
            "cyan": "accent",
            "magenta": "error"
        }
        
        mapped_color = contrast_mapping.get(color_name.lower(), "primary")
        return self.get_color(mapped_color)
    
    def create_thick_stroke_shape(self, shape_type, position, size, color="BLACK", style="marker"):
        """Create shapes with MAXIMUM thickness for whiteboard visibility"""
        stroke_config = self.get_stroke_style(style)
        shape_color = self.get_color(color)
        
        # MAXIMUM stroke width for visibility
        thick_width = max(stroke_config["stroke_width"] * 2, 8)
        
        if shape_type == "rectangle":
            width, height = size if isinstance(size, (list, tuple)) else (size, size)
            shape = Rectangle(width=width, height=height)
        elif shape_type == "circle":
            radius = size if isinstance(size, (int, float)) else size[0]
            shape = Circle(radius=radius)
        elif shape_type == "square":
            side = size if isinstance(size, (int, float)) else size[0]
            shape = Square(side_length=side)
        else:
            # Default to rectangle
            shape = Rectangle(width=2, height=1)
        
        # Apply MAXIMUM thickness stroke and position
        shape.set_stroke(shape_color, width=thick_width, opacity=0.98)
        shape.set_fill(opacity=0)  # No fill, just stroke
        shape.move_to(np.array(position) if isinstance(position, (list, tuple)) else position)
        
        return shape
    
    def apply_whiteboard_enhancements(self, mobject):
        """Apply ALL whiteboard visibility enhancements to any mobject"""
        if hasattr(mobject, 'set_stroke'):
            # Get current stroke or set default
            current_color = getattr(mobject, 'stroke_color', BLACK)
            current_width = getattr(mobject, 'stroke_width', 4)
            
            # Apply EXTRA thick white background stroke for contrast
            mobject.set_stroke(WHITE, width=current_width * 3, opacity=0.9, background=True)
            mobject.set_stroke(current_color, width=current_width * 2, opacity=1.0)
        
        if hasattr(mobject, 'set_fill'):
            # Reduce fill opacity to emphasize stroke
            current_opacity = getattr(mobject, 'fill_opacity', 0.3)
            mobject.set_fill(opacity=min(current_opacity, 0.2))
        
        return mobject
    
    def create_visibility_test_scene(self):
        """Create a comprehensive test scene to verify text and shape visibility"""
        test_objects = VGroup()
        
        # Test different text styles with Windows-safe fonts
        styles = [
            ("marker", "Arial Black"),
            ("handwriting", "Comic Sans MS"), 
            ("chalk", "Courier New"),
            ("body", "Arial")
        ]
        colors = ["BLACK", "red", "blue", "green"]
        
        for i, (style, expected_font) in enumerate(styles):
            for j, color in enumerate(colors):
                test_text = self.create_high_contrast_text(
                    f"{style.title()} ({expected_font})", 
                    style=style, 
                    size="medium", 
                    color=color
                )
                test_text.move_to(RIGHT * (j - 1.5) * 3 + UP * (2 - i) * 1.2)
                test_objects.add(test_text)
        
        # Test shapes with maximum thickness
        shape_tests = [
            ("rectangle", [-4, -2.5, 0], [2, 1], "BLACK"),
            ("circle", [0, -2.5, 0], 0.8, "red"),
            ("square", [4, -2.5, 0], 1.5, "blue")
        ]
        
        for shape_type, pos, size, color in shape_tests:
            shape = self.create_thick_stroke_shape(shape_type, pos, size, color)
            test_objects.add(shape)
        
        # Add title with maximum visibility
        title = self.create_high_contrast_text(
            "WINDOWS-SAFE FONT VISIBILITY TEST - ALL SHOULD BE CRYSTAL CLEAR",
            style="marker",
            size="large",
            color="BLACK"
        )
        title.move_to(UP * 3.5)
        test_objects.add(title)
        
        return test_objects
    
    def debug_font_info(self):
        """Print detailed font configuration for debugging with Windows font check"""
        print("\n" + "="*60)
        print("WINDOWS-SAFE FONT CONFIGURATION DEBUG INFO")
        print("="*60)
        
        windows_safe_fonts = {
            "Arial": "✅ Always available on Windows",
            "Arial Black": "✅ Always available on Windows", 
            "Comic Sans MS": "✅ Always available on Windows",
            "Courier New": "✅ Always available on Windows",
            "Consolas": "✅ Available on Windows Vista+",
            "Impact": "⚠️  May not be available (causes fallback)",
            "Brush Script MT": "⚠️  May not be available (causes fallback)"
        }
        
        for font_type, config in self.fonts.items():
            font_family = config['family']
            status = windows_safe_fonts.get(font_family, "❌ Unknown compatibility")
            
            print(f"\n{font_type.upper()}:")
            print(f"  Family: {font_family} - {status}")
            print(f"  Weight: {config['weight']}")
            print(f"  Large Size: {config['size_large']}")
            print(f"  Medium Size: {config['size_medium']}")
            print(f"  Small Size: {config['size_small']}")
            if 'stroke_width' in config:
                print(f"  Stroke Width: {config['stroke_width']}")
        
        print(f"\nCURRENT THEME: {self.current_theme}")
        print(f"THEME TYPE: {self.get_theme_type()}")
        
        # Show color values
        theme = self.themes[self.current_theme]
        print(f"\nHIGH CONTRAST COLOR VALUES:")
        important_colors = ['primary', 'text_primary', 'black', 'red', 'green', 'blue']
        for role in important_colors:
            if role in theme:
                print(f"  {role}: {theme[role]}")
        
        print("\n⚠️  FONT WARNINGS TO EXPECT:")
        print("  - Impact: May fallback to Arial Black (no functionality loss)")
        print("  - Brush Script MT: May fallback to Comic Sans MS (no functionality loss)")
        print("="*60)
    
    def get_windows_safe_font_alternatives(self):
        """Get Windows-safe alternatives for problematic fonts"""
        return {
            "Impact": "Arial Black",
            "Brush Script MT": "Comic Sans MS",
            "Times New Roman": "Arial",
            "Helvetica": "Arial",
            "Georgia": "Arial"
        }
    
    def verify_font_availability(self):
        """Verify which fonts are actually being used"""
        print("\n" + "="*50)
        print("FONT AVAILABILITY VERIFICATION")
        print("="*50)
        
        for font_type, config in self.fonts.items():
            font_family = config['family']
            
            # Create a test text to see if font loads
            try:
                test_text = Text("Test", font=font_family, font_size=12)
                actual_font = getattr(test_text, 'font', 'Unknown')
                print(f"{font_type:12}: {font_family:15} -> {actual_font}")
            except Exception as e:
                print(f"{font_type:12}: {font_family:15} -> ERROR: {e}")
        
        print("="*50)

# Global style instance
style = StyleConfig()