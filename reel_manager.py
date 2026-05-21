from manim import *
import os
import subprocess
import json
import re
from style_config import style

class ReelManager:
    """Manages mobile reel creation, optimization, and social media formatting"""
    
    def __init__(self, output_dir="output", quality="medium_quality"):
        self.output_dir = output_dir
        self.quality = quality
        
        # Reel specifications
        self.reel_specs = {
            "aspect_ratio": 9/16,  # Vertical format
            "max_duration": 60,    # 60 seconds max
            "optimal_duration": 30, # 30 seconds optimal
            "frame_rates": [30, 60], # Supported frame rates
            "resolutions": {
                "low": {"width": 480, "height": 854},
                "medium": {"width": 720, "height": 1280},
                "high": {"width": 1080, "height": 1920}
            }
        }
        
        # Mobile safe areas (percentage from edges)
        self.safe_areas = {
            "top": 0.12,     # 12% from top (status bar, camera cutout)
            "bottom": 0.15,  # 15% from bottom (home indicator, UI)
            "sides": 0.05    # 5% from sides
        }
        
        # Content zones for optimal engagement
        self.content_zones = {
            "hook": {"start": 0.85, "end": 0.70},      # Top zone - grab attention
            "main": {"start": 0.65, "end": 0.25},      # Middle zone - main content
            "cta": {"start": 0.20, "end": 0.05}        # Bottom zone - call to action
        }
        
        # Engagement optimization settings
        self.engagement_settings = {
            "hook_duration": 3,        # First 3 seconds are critical
            "text_display_min": 2,     # Minimum text display time
            "transition_speed": 0.5,   # Fast transitions for mobile
            "emphasis_frequency": 5    # Emphasize every 5 seconds
        }
    
    def optimize_script_for_reel(self, ai_script, hook_text="", cta_text=""):
        """Optimize AI script for mobile reel format"""
        
        # Parse existing script
        script_elements = self._parse_script_elements(ai_script)
        
        # Analyze and optimize
        optimized_elements = []
        
        # Add hook if provided
        if hook_text:
            hook_element = self._create_hook_element(hook_text)
            optimized_elements.append(hook_element)
        
        # Process main content
        for element in script_elements:
            optimized_element = self._optimize_element_for_mobile(element)
            if optimized_element:
                optimized_elements.append(optimized_element)
        
        # Add CTA if provided
        if cta_text:
            cta_element = self._create_cta_element(cta_text)
            optimized_elements.append(cta_element)
        
        # Ensure timing fits reel constraints
        optimized_elements = self._adjust_timing_for_reel(optimized_elements)
        
        # Generate optimized script
        return self._generate_optimized_script(optimized_elements)
    
    def _parse_script_elements(self, ai_script):
        """Parse AI script into manageable elements"""
        
        # Extract tokens using regex
        pattern = r'<(\w+)([^>]*?)(?:/>|>(.*?)</\1>)'
        matches = re.findall(pattern, ai_script, re.DOTALL)
        
        elements = []
        for match in matches:
            token_name = match[0]
            attributes = match[1].strip()
            content = match[2] if len(match) > 2 else ""
            
            # Parse attributes
            params = self._parse_attributes(attributes)
            if content:
                params['content'] = content.strip()
            
            elements.append({
                'type': token_name,
                'params': params,
                'duration': params.get('duration', 1),
                'mobile_priority': self._get_mobile_priority(token_name)
            })
        
        return elements
    
    def _parse_attributes(self, attr_string):
        """Parse attribute string into dictionary"""
        params = {}
        if not attr_string:
            return params
        
        attr_pattern = r'(\w+)=(["\']?)([^"\'\s]+)\2'
        matches = re.findall(attr_pattern, attr_string)
        
        for match in matches:
            key, _, value = match
            
            # Type conversion
            try:
                if value.isdigit():
                    params[key] = int(value)
                elif '.' in value and value.replace('.', '').replace('-', '').isdigit():
                    params[key] = float(value)
                elif value.lower() in ['true', 'false']:
                    params[key] = value.lower() == 'true'
                else:
                    params[key] = value
            except:
                params[key] = value
        
        return params
    
    def _get_mobile_priority(self, token_type):
        """Determine mobile priority for different token types"""
        
        # High priority - essential for mobile
        high_priority = [
            'DRAW_TEXT', 'SHOW_TITLE', 'ANIMATE_NUMBER', 
            'SHOW_PERCENTAGE', 'HIGHLIGHT_CIRCLE'
        ]
        
        # Medium priority - good for mobile
        medium_priority = [
            'DRAW_SVG', 'SKETCH_SHAPE', 'CONNECT_ELEMENTS',
            'SHOW_BULLET_POINTS', 'TRANSITION'
        ]
        
        # Low priority - may need optimization
        low_priority = [
            'SHOW_GRAPH', 'SHOW_PIE_CHART', 'SHOW_EQUATION',
            'CREATE_LAYOUT', 'SHOW_TIMELINE'
        ]
        
        if token_type in high_priority:
            return 'high'
        elif token_type in medium_priority:
            return 'medium'
        else:
            return 'low'
    
    def _create_hook_element(self, hook_text):
        """Create compelling hook element for reel opening"""
        
        return {
            'type': 'HOOK',
            'params': {
                'content': hook_text,
                'position': 'hook',
                'style': 'marker',
                'size': 'large',
                'color': 'accent',
                'duration': self.engagement_settings['hook_duration'],
                'emphasis': True
            },
            'duration': self.engagement_settings['hook_duration'],
            'mobile_priority': 'critical'
        }
    
    def _create_cta_element(self, cta_text):
        """Create call-to-action element for reel ending"""
        
        return {
            'type': 'CTA',
            'params': {
                'content': cta_text,
                'position': 'cta',
                'style': 'marker',
                'size': 'medium',
                'color': 'primary',
                'duration': 2,
                'highlight': True
            },
            'duration': 2,
            'mobile_priority': 'high'
        }
    
    def _optimize_element_for_mobile(self, element):
        """Optimize individual element for mobile viewing"""
        
        element_type = element['type']
        params = element['params']
        priority = element['mobile_priority']
        
        # Skip or simplify low priority elements
        if priority == 'low':
            return self._simplify_for_mobile(element)
        
        # Optimize positioning for mobile safe areas
        if 'position' in params:
            params['position'] = self._optimize_position_for_mobile(params['position'])
        
        # Optimize text size for mobile
        if 'size' in params:
            params['size'] = self._optimize_size_for_mobile(params['size'])
        
        # Optimize duration for mobile attention span
        if 'duration' in params:
            params['duration'] = self._optimize_duration_for_mobile(params['duration'], element_type)
        
        # Add mobile-specific enhancements
        if element_type in ['DRAW_TEXT', 'SHOW_TITLE']:
            params = self._enhance_text_for_mobile(params)
        elif element_type == 'DRAW_SVG':
            params = self._enhance_svg_for_mobile(params)
        
        return element
    
    def _simplify_for_mobile(self, element):
        """Simplify complex elements for mobile format"""
        
        element_type = element['type']
        
        # Convert complex graphs to simple text or numbers
        if element_type in ['SHOW_GRAPH', 'SHOW_PIE_CHART']:
            return {
                'type': 'ANIMATE_NUMBER',
                'params': {
                    'start': 0,
                    'end': 100,
                    'position': 'main',
                    'duration': 2,
                    'size': 'large'
                },
                'duration': 2,
                'mobile_priority': 'high'
            }
        
        # Convert complex layouts to bullet points
        elif element_type in ['CREATE_LAYOUT', 'SHOW_TIMELINE']:
            return {
                'type': 'SHOW_BULLET_POINTS',
                'params': {
                    'content': 'Key Point 1\nKey Point 2\nKey Point 3',
                    'position': 'main',
                    'duration': 3,
                    'size': 'medium'
                },
                'duration': 3,
                'mobile_priority': 'medium'
            }
        
        # Keep other elements but optimize
        else:
            return element
    
    def _optimize_position_for_mobile(self, position):
        """Convert positions to mobile-optimized zones"""
        
        position_mapping = {
            'top': 'hook',
            'center': 'main',
            'bottom': 'cta',
            'left': 'main',
            'right': 'main',
            'top-left': 'hook',
            'top-right': 'hook',
            'bottom-left': 'cta',
            'bottom-right': 'cta'
        }
        
        return position_mapping.get(position, 'main')
    
    def _optimize_size_for_mobile(self, size):
        """Optimize size for mobile viewing"""
        
        size_mapping = {
            'small': 'medium',    # Bump up small text
            'medium': 'medium',   # Keep medium
            'large': 'large',     # Keep large
            'xlarge': 'large',    # Reduce very large
            'xxlarge': 'large'    # Reduce very large
        }
        
        if isinstance(size, (int, float)):
            # Increase numeric sizes by 20% for mobile
            return int(size * 1.2)
        
        return size_mapping.get(size, 'medium')
    
    def _optimize_duration_for_mobile(self, duration, element_type):
        """Optimize duration for mobile attention span"""
        
        # Speed up for mobile
        mobile_speed_factor = 0.8
        
        # Minimum durations for readability
        min_durations = {
            'DRAW_TEXT': 1.5,
            'SHOW_TITLE': 1.0,
            'ANIMATE_NUMBER': 1.0,
            'DRAW_SVG': 1.0
        }
        
        optimized_duration = duration * mobile_speed_factor
        min_duration = min_durations.get(element_type, 0.5)
        
        return max(optimized_duration, min_duration)
    
    def _enhance_text_for_mobile(self, params):
        """Add mobile-specific text enhancements"""
        
        # Use high-contrast colors
        if 'color' not in params:
            params['color'] = 'primary'
        
        # Add emphasis for important text
        if params.get('size', 'medium') in ['large', 'xlarge']:
            params['emphasis'] = True
        
        # Ensure minimum display time
        if params.get('duration', 0) < self.engagement_settings['text_display_min']:
            params['duration'] = self.engagement_settings['text_display_min']
        
        return params
    
    def _enhance_svg_for_mobile(self, params):
        """Add mobile-specific SVG enhancements"""
        
        # Use stroke animation for clarity
        if 'animate' not in params:
            params['animate'] = 'stroke'
        
        # Increase scale for mobile visibility
        if 'scale' not in params:
            params['scale'] = 1.3
        
        # Use high-contrast colors
        if 'color' not in params:
            params['color'] = 'primary'
        
        return params
    
    def _adjust_timing_for_reel(self, elements):
        """Adjust overall timing to fit reel duration constraints"""
        
        total_duration = sum(element['duration'] for element in elements)
        target_duration = self.reel_specs['optimal_duration']
        
        if total_duration > self.reel_specs['max_duration']:
            # Aggressive trimming needed
            scale_factor = self.reel_specs['max_duration'] / total_duration
            for element in elements:
                element['duration'] *= scale_factor
                element['params']['duration'] = element['duration']
        
        elif total_duration > target_duration:
            # Gentle optimization
            scale_factor = target_duration / total_duration
            for element in elements:
                element['duration'] *= scale_factor
                element['params']['duration'] = element['duration']
        
        return elements
    
    def _generate_optimized_script(self, elements):
        """Generate optimized AI script from elements"""
        
        script_parts = []
        
        for element in elements:
            element_type = element['type']
            params = element['params']
            
            # Handle special mobile elements
            if element_type == 'HOOK':
                script_parts.append(self._generate_hook_script(params))
            elif element_type == 'CTA':
                script_parts.append(self._generate_cta_script(params))
            else:
                script_parts.append(self._generate_element_script(element_type, params))
        
        # Add mobile-specific setup
        mobile_script = self._add_mobile_setup() + '\n'.join(script_parts)
        
        return mobile_script
    
    def _add_mobile_setup(self):
        """Add mobile-specific setup to script"""
        
        return '''
        <WHITEBOARD_CLEAR />
        <!-- Mobile Reel Optimized Content -->
        '''
    
    def _generate_hook_script(self, params):
        """Generate hook script element"""
        
        content = params.get('content', 'Amazing Tip!')
        
        return f'''
        <DRAW_TEXT style="marker" position="hook" size="large" color="accent" duration="{params.get('duration', 3)}" emphasis="true">{content}</DRAW_TEXT>
        <HIGHLIGHT_CIRCLE around="hook" color="YELLOW" duration="0.5" />
        '''
    
    def _generate_cta_script(self, params):
        """Generate CTA script element"""
        
        content = params.get('content', 'Follow for more!')
        
        return f'''
        <DRAW_TEXT style="marker" position="cta" size="medium" color="primary" duration="{params.get('duration', 2)}">{content}</DRAW_TEXT>
        <HIGHLIGHT_UNDERLINE target="cta" color="GREEN" duration="0.5" />
        '''
    
    def _generate_element_script(self, element_type, params):
        """Generate script for regular elements"""
        
        # Build attribute string
        attr_parts = []
        for key, value in params.items():
            if key != 'content':
                attr_parts.append(f'{key}="{value}"')
        
        attributes = ' '.join(attr_parts)
        content = params.get('content', '')
        
        if content:
            return f'<{element_type} {attributes}>{content}</{element_type}>'
        else:
            return f'<{element_type} {attributes} />'
    
    def add_reel_enhancements(self, video_file, title):
        """Add reel-specific enhancements to video"""
        
        if not os.path.exists(video_file):
            return video_file
        
        enhanced_file = os.path.join(self.output_dir, f"{title}_enhanced_reel.mp4")
        
        try:
            # Build ffmpeg command for reel enhancements
            cmd = [
                'ffmpeg',
                '-i', video_file,
                '-vf', self._build_video_filters(),
                '-c:v', 'libx264',
                '-preset', 'fast',
                '-crf', '23',  # Good quality for mobile
                '-movflags', '+faststart',  # Enable streaming
                '-y',
                enhanced_file
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            if os.path.exists(enhanced_file):
                return enhanced_file
            else:
                return video_file
                
        except subprocess.CalledProcessError as e:
            print(f"Enhancement failed: {e}")
            return video_file
        except FileNotFoundError:
            print("ffmpeg not found - returning original video")
            return video_file
    
    def _build_video_filters(self):
        """Build video filter chain for mobile optimization"""
        
        filters = []
        
        # Ensure correct aspect ratio
        filters.append(f"scale=720:1280:force_original_aspect_ratio=decrease")
        filters.append("pad=720:1280:(ow-iw)/2:(oh-ih)/2:black")
        
        # Enhance for mobile viewing (simplified - remove problematic vignette)
        filters.append("eq=contrast=1.1:brightness=0.05:saturation=1.1")
        
        return ','.join(filters)
    
    def optimize_for_mobile(self, video_file, title):
        """Complete mobile optimization pipeline"""
        
        if not os.path.exists(video_file):
            return video_file
        
        optimized_file = os.path.join(self.output_dir, f"{title}_mobile_optimized.mp4")
        
        try:
            cmd = [
                'ffmpeg',
                '-i', video_file,
                
                # Video optimization
                '-c:v', 'libx264',
                '-profile:v', 'high',
                '-level', '4.0',
                '-preset', 'fast',
                '-crf', '23',
                
                # Mobile-specific optimizations
                '-movflags', '+faststart',  # Progressive download
                '-fflags', '+genpts',       # Generate timestamps
                
                # Audio optimization
                '-c:a', 'aac',
                '-b:a', '128k',
                '-ar', '44100',
                
                # Format optimization
                '-f', 'mp4',
                '-y',
                optimized_file
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            if os.path.exists(optimized_file):
                return optimized_file
            else:
                return video_file
                
        except Exception as e:
            print(f"Mobile optimization failed: {e}")
            return video_file
    
    def generate_reel_metadata(self, video_file, title, description="", hashtags=None):
        """Generate metadata for social media posting"""
        
        if hashtags is None:
            hashtags = ["#education", "#learning", "#tips", "#knowledge"]
        
        # Get video info
        video_info = self._get_video_info(video_file)
        
        metadata = {
            "title": title,
            "description": description,
            "hashtags": hashtags,
            "duration": video_info.get("duration", 0),
            "aspect_ratio": "9:16",
            "format": "reel",
            "optimized_for": ["instagram", "tiktok", "youtube_shorts"],
            "recommended_posting_times": [
                "6:00-9:00 AM",
                "12:00-2:00 PM", 
                "7:00-9:00 PM"
            ],
            "engagement_tips": [
                "Post during peak hours for your audience",
                "Use trending hashtags relevant to your content",
                "Engage with comments in the first hour",
                "Cross-post to multiple platforms"
            ]
        }
        
        # Save metadata
        metadata_file = os.path.join(self.output_dir, f"{title}_metadata.json")
        with open(metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        return metadata
    
    def _get_video_info(self, video_file):
        """Get video information using ffprobe"""
        
        try:
            cmd = [
                'ffprobe',
                '-v', 'quiet',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                video_file
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return json.loads(result.stdout)
            
        except Exception:
            return {}
    
    def create_reel_series(self, concept_list, series_title="Tips Series"):
        """Create a series of connected reels"""
        
        reel_configs = []
        
        for i, concept in enumerate(concept_list):
            if isinstance(concept, str):
                # Simple concept string
                reel_config = {
                    'hook': f"Tip #{i+1}",
                    'content': concept,
                    'cta': f"Follow for tip #{i+2}!" if i < len(concept_list) - 1 else "Follow for more tips!"
                }
            else:
                # Detailed concept dict
                reel_config = concept
            
            # Generate script for this reel
            script = self._generate_series_reel_script(reel_config, i+1, len(concept_list))
            
            reel_configs.append({
                'script': script,
                'title': f"{series_title}_Part_{i+1}",
                'metadata': {
                    'series': series_title,
                    'part': i+1,
                    'total_parts': len(concept_list)
                }
            })
        
        return reel_configs
    
    def _generate_series_reel_script(self, reel_config, part_num, total_parts):
        """Generate script for a reel in a series"""
        
        hook = reel_config.get('hook', f'Tip #{part_num}')
        content = reel_config.get('content', 'Amazing tip!')
        cta = reel_config.get('cta', 'Follow for more!')
        
        return f'''
        <DRAW_TEXT style="marker" position="hook" size="large" color="accent" duration="2">💡 {hook}</DRAW_TEXT>
        <WAIT duration="0.5" />
        
        <SKETCH_SHAPE type="rectangle" position="main" size="6,3" style="rough" />
        <DRAW_TEXT style="handwriting" position="main" size="medium">{content}</DRAW_TEXT>
        <WAIT duration="3" />
        
        <HIGHLIGHT_CIRCLE around="main" color="YELLOW" duration="1" />
        <WAIT duration="1" />
        
        <DRAW_TEXT style="marker" position="cta" size="small" color="primary" duration="2">{cta}</DRAW_TEXT>
        <HIGHLIGHT_UNDERLINE target="cta" color="GREEN" duration="0.5" />
        
        <DRAW_TEXT style="handwriting" position="bottom" size="small" color="secondary" duration="1">Part {part_num}/{total_parts}</DRAW_TEXT>
        '''
    
    def analyze_reel_performance_potential(self, script):
        """Analyze script for reel performance potential"""
        
        analysis = {
            'engagement_score': 0,
            'mobile_readiness': 0,
            'virality_potential': 0,
            'recommendations': []
        }
        
        elements = self._parse_script_elements(script)
        
        # Calculate engagement score
        hook_present = any(e.get('params', {}).get('position') == 'hook' for e in elements)
        cta_present = any(e.get('params', {}).get('position') == 'cta' for e in elements)
        
        if hook_present:
            analysis['engagement_score'] += 30
        if cta_present:
            analysis['engagement_score'] += 20
        
        # Check mobile readiness
        mobile_optimized_elements = sum(1 for e in elements if e.get('mobile_priority') in ['high', 'critical'])
        total_elements = len(elements)
        
        if total_elements > 0:
            analysis['mobile_readiness'] = (mobile_optimized_elements / total_elements) * 100
        
        # Estimate virality potential
        interactive_elements = sum(1 for e in elements if e.get('type') in ['ANIMATE_NUMBER', 'HIGHLIGHT_CIRCLE'])
        analysis['virality_potential'] = min(interactive_elements * 20, 100)
        
        # Generate recommendations
        if not hook_present:
            analysis['recommendations'].append("Add compelling hook in first 3 seconds")
        if not cta_present:
            analysis['recommendations'].append("Include clear call-to-action")
        if analysis['mobile_readiness'] < 70:
            analysis['recommendations'].append("Optimize more elements for mobile viewing")
        
        return analysis
    
    def export_reel_guidelines(self):
        """Export reel creation guidelines"""
        
        guidelines = {
            "reel_specifications": self.reel_specs,
            "safe_areas": self.safe_areas,
            "content_zones": self.content_zones,
            "engagement_best_practices": [
                "Hook viewers in first 3 seconds",
                "Use large, readable text",
                "Keep animations fast and engaging", 
                "Include clear call-to-action",
                "Optimize for vertical viewing",
                "Use high-contrast colors",
                "Keep total duration under 30 seconds for optimal engagement"
            ],
            "common_mistakes": [
                "Text too small for mobile screens",
                "Important content in unsafe areas",
                "Too much information in single screen",
                "Slow pacing that loses attention",
                "Missing hook or call-to-action",
                "Horizontal orientation assumptions"
            ]
        }
        
        guidelines_file = os.path.join(self.output_dir, "reel_creation_guidelines.json")
        with open(guidelines_file, 'w') as f:
            json.dump(guidelines, f, indent=2)
        
        print(f"📱 Reel guidelines exported: {guidelines_file}")
        return guidelines_file