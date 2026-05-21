from manim import *
import os
import subprocess
import tempfile
from ai_interpreter import AIInterpreter
from reel_manager import ReelManager

class ExplainerScene(Scene):
    """Main scene class for AI-generated explainer videos with whiteboard support"""
    
    def construct(self):
        # This will be overridden by the scene manager
        pass

class WhiteboardScene(Scene):
    """Specialized scene for whiteboard-style animations"""
    
    def construct(self):
        # Set whiteboard background
        self.camera.background_color = WHITE
        # This will be overridden by the scene manager
        pass

class ReelScene(Scene):
    """Specialized scene for vertical reel format"""
    
    def construct(self):
        # Set vertical aspect ratio and whiteboard style
        self.camera.background_color = WHITE
        # This will be overridden by the scene manager
        pass

class SceneManager:
    """Orchestrates scenes, timing, rendering, and video generation with SVG and reel support"""
    
    def __init__(self, output_dir="output", quality="medium_quality", format_type="standard"):
        self.output_dir = output_dir
        self.quality = quality
        self.format_type = format_type  # "standard", "whiteboard", "reel"
        self.scenes = []
        self.current_scene_index = 0
        
        # Initialize reel manager for vertical video support
        self.reel_manager = ReelManager(output_dir, quality)
        
        # Video settings with reel support
        self.video_settings = {
            "low_quality": {
                "standard": {
                    "pixel_height": 480,
                    "pixel_width": 854,
                    "frame_rate": 15
                },
                "reel": {
                    "pixel_height": 854,
                    "pixel_width": 480,
                    "frame_rate": 30
                }
            },
            "medium_quality": {
                "standard": {
                    "pixel_height": 720,
                    "pixel_width": 1280,
                    "frame_rate": 30
                },
                "reel": {
                    "pixel_height": 1280,
                    "pixel_width": 720,
                    "frame_rate": 30
                }
            },
            "high_quality": {
                "standard": {
                    "pixel_height": 1080,
                    "pixel_width": 1920,
                    "frame_rate": 60
                },
                "reel": {
                    "pixel_height": 1920,
                    "pixel_width": 1080,
                    "frame_rate": 60
                }
            }
        }
        
        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)
    
    def create_video_from_script(self, ai_script, title="Explainer Video", audio_file=None, format_type=None):
        """Main function to create video from AI script with format detection"""
        
        # Override format if specified
        if format_type:
            self.format_type = format_type
        
        # Auto-detect format based on script content
        if not format_type:
            self.format_type = self._detect_format_from_script(ai_script)
        
        print(f"🎬 Creating {self.format_type} video: {title}")
        print("📝 Parsing AI script...")
        
        # Create appropriate scene class
        scene_class = self._create_scene_class(ai_script, self.format_type)
        
        # Configure Manim for the format
        self._configure_manim(self.format_type)
        
        # Render scene
        print("🎨 Rendering video...")
        video_file = self._render_scene(scene_class, title)
        
        # Add audio if provided
        if audio_file and os.path.exists(audio_file):
            print("🎵 Adding audio...")
            final_video = self._add_audio(video_file, audio_file, title)
        else:
            final_video = video_file
        
        # Apply reel-specific post-processing if needed
        if self.format_type == "reel":
            print("📱 Optimizing for mobile...")
            final_video = self.reel_manager.optimize_for_mobile(final_video, title)
        
        print(f"✅ Video created: {final_video}")
        return final_video
    
    def _detect_format_from_script(self, ai_script):
        """Auto-detect video format based on script content"""
        script_lower = ai_script.lower()
        
        # Check for SVG/whiteboard indicators
        whiteboard_indicators = [
            'draw_svg', 'draw_text', 'whiteboard_clear', 
            'highlight_circle', 'connect_elements', 'sketch_shape',
            '<svg', 'stroke', 'handwriting'
        ]
        
        # Check for reel indicators
        reel_indicators = [
            'reel', 'vertical', 'mobile', 'short', 'quick',
            'social', 'instagram', 'tiktok', 'shorts'
        ]
        
        whiteboard_score = sum(1 for indicator in whiteboard_indicators if indicator in script_lower)
        reel_score = sum(1 for indicator in reel_indicators if indicator in script_lower)
        
        # Determine format
        if reel_score > 0:
            return "reel"
        elif whiteboard_score > 0:
            return "whiteboard"
        else:
            return "standard"
    
    def _create_scene_class(self, ai_script, format_type):
        """Creates appropriate Manim scene class based on format"""
        
        if format_type == "reel":
            base_scene = ReelScene
        elif format_type == "whiteboard":
            base_scene = WhiteboardScene
        else:
            base_scene = ExplainerScene
        
        class GeneratedScene(base_scene):
            def construct(self):
                # Call parent construct for setup
                super().construct()
                
                # Create AI interpreter
                interpreter = AIInterpreter(self)
                
                # Parse and execute the AI script
                interpreter.parse_ai_script(ai_script)
        
        return GeneratedScene
    
    def _configure_manim(self, format_type):
        """Configure Manim settings based on format"""
        format_key = "reel" if format_type in ["reel", "whiteboard"] else "standard"
        settings = self.video_settings[self.quality][format_key]
        
        config.pixel_height = settings["pixel_height"]
        config.pixel_width = settings["pixel_width"]
        config.frame_rate = settings["frame_rate"]
        config.output_file = None  # Will be set during render
        
        # Set quality flags
        if self.quality == "low_quality":
            config.quality = "low_quality"
        elif self.quality == "medium_quality":
            config.quality = "medium_quality"
        else:
            config.quality = "high_quality"
        
        # Additional reel-specific settings
        if format_type == "reel":
            # Optimize for mobile viewing
            config.max_files_cached = 50  # Reduce memory usage
            config.write_to_movie = True
            config.save_last_frame = False
        
        # Whiteboard-specific settings
        if format_type == "whiteboard":
            config.background_color = WHITE
    
    def _render_scene(self, scene_class, title):
        """Render the Manim scene with enhanced error handling"""
        
        try:
            scene = scene_class()
            scene.render()
            
            # Enhanced path detection for different formats
            possible_dirs = [
                "media/videos/720p30",   # medium quality standard
                "media/videos/1080p60",  # high quality standard
                "media/videos/480p15",   # low quality standard
                "media/videos/1280p30",  # medium quality reel
                "media/videos/1920p60",  # high quality reel
                "media/videos/854p30",   # low quality reel
                f"media/videos/{config.quality}",  # current config
                "media/videos",  # fallback directory
            ]
            
            source_path = None
            
            # Find the most recent video file
            for check_dir in possible_dirs:
                if os.path.exists(check_dir):
                    video_files = [f for f in os.listdir(check_dir) if f.endswith('.mp4')]
                    if video_files:
                        # Look for specific scene names or get most recent
                        scene_names = ['GeneratedScene.mp4', 'WhiteboardScene.mp4', 'ReelScene.mp4']
                        found_scene = None
                        
                        for scene_name in scene_names:
                            if scene_name in video_files:
                                found_scene = scene_name
                                break
                        
                        if found_scene:
                            source_path = os.path.join(check_dir, found_scene)
                            break
                        else:
                            # Get most recent file
                            latest_file = max(video_files, key=lambda f: os.path.getmtime(os.path.join(check_dir, f)))
                            source_path = os.path.join(check_dir, latest_file)
                            break
            
            if source_path and os.path.exists(source_path):
                # Create output filename with format indicator
                format_suffix = f"_{self.format_type}" if self.format_type != "standard" else ""
                output_filename = f"{title.replace(' ', '_').replace('/', '_')}{format_suffix}.mp4"
                output_path = os.path.join(self.output_dir, output_filename)
                
                # Copy file to final destination
                import shutil
                shutil.copy2(source_path, output_path)
                
                print(f"📁 Video copied: {source_path} → {output_path}")
                return output_path
            else:
                print(f"⚠️ Could not find rendered video in any of: {possible_dirs}")
                # List what files actually exist for debugging
                for check_dir in possible_dirs:
                    if os.path.exists(check_dir):
                        files = os.listdir(check_dir)
                        print(f"   {check_dir}: {files}")
                return None
        
        except Exception as e:
            print(f"❌ Error rendering scene: {e}")
            import traceback
            traceback.print_exc()
            raise
    
    def _add_audio(self, video_file, audio_file, title):
        """Add audio track to video using ffmpeg with format-specific optimization"""
        
        format_suffix = f"_{self.format_type}" if self.format_type != "standard" else ""
        output_file = os.path.join(self.output_dir, f"{title.replace(' ', '_')}_with_audio{format_suffix}.mp4")
        
        try:
            # Build ffmpeg command with format-specific options
            cmd = [
                'ffmpeg',
                '-i', video_file,
                '-i', audio_file,
                '-c:v', 'copy',
                '-c:a', 'aac',
                '-shortest',  # Match shortest duration
                '-y',  # Overwrite output file
            ]
            
            # Add reel-specific audio optimization
            if self.format_type == "reel":
                cmd.extend([
                    '-af', 'dynaudnorm=f=75:g=25:p=0.95',  # Dynamic audio normalization for mobile
                    '-b:a', '128k'  # Optimized audio bitrate for mobile
                ])
            
            cmd.append(output_file)
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            if os.path.exists(output_file):
                return output_file
            else:
                print("⚠️ Audio merge failed, returning original video")
                return video_file
                
        except subprocess.CalledProcessError as e:
            print(f"⚠️ ffmpeg error: {e}")
            print("Returning video without audio")
            return video_file
        except FileNotFoundError:
            print("⚠️ ffmpeg not found. Install ffmpeg to add audio.")
            print("Returning video without audio")
            return video_file
    
    def create_reel_from_script(self, ai_script, title="Reel", hook_text="", cta_text=""):
        """Specialized method for creating social media reels"""
        
        print(f"📱 Creating reel: {title}")
        
        # Process script with reel manager
        optimized_script = self.reel_manager.optimize_script_for_reel(ai_script, hook_text, cta_text)
        
        # Create reel video
        video_file = self.create_video_from_script(
            optimized_script, 
            title, 
            format_type="reel"
        )
        
        # Add reel-specific enhancements
        if video_file:
            enhanced_video = self.reel_manager.add_reel_enhancements(video_file, title)
            return enhanced_video
        
        return video_file
    
    def create_whiteboard_video(self, ai_script, title="Whiteboard Video"):
        """Specialized method for creating whiteboard animation videos"""
        
        print(f"✏️ Creating whiteboard video: {title}")
        
        # Ensure whiteboard tokens are used
        if not any(token in ai_script.lower() for token in ['draw_svg', 'draw_text', 'whiteboard']):
            print("⚠️ Warning: Script doesn't contain whiteboard animation tokens")
        
        return self.create_video_from_script(ai_script, title, format_type="whiteboard")
    
    def create_multi_scene_video(self, scene_scripts, titles, audio_files=None, format_type=None):
        """Create video with multiple scenes, supporting different formats"""
        
        if format_type:
            self.format_type = format_type
        
        print(f"🎬 Creating multi-scene {self.format_type} video with {len(scene_scripts)} scenes")
        
        scene_videos = []
        
        # Render each scene
        for i, (script, title) in enumerate(zip(scene_scripts, titles)):
            audio_file = audio_files[i] if audio_files and i < len(audio_files) else None
            video_file = self.create_video_from_script(script, f"Scene_{i+1}_{title}", audio_file, format_type)
            scene_videos.append(video_file)
        
        # Concatenate scenes
        print("🔗 Concatenating scenes...")
        final_video = self._concatenate_videos(scene_videos, f"Complete_{self.format_type.title()}_Video")
        
        return final_video
    
    def _concatenate_videos(self, video_files, output_name):
        """Concatenate multiple video files using ffmpeg with format optimization"""
        
        if len(video_files) == 1:
            return video_files[0]
        
        # Filter out None values
        valid_videos = [v for v in video_files if v and os.path.exists(v)]
        if not valid_videos:
            print("❌ No valid video files to concatenate")
            return None
        
        format_suffix = f"_{self.format_type}" if self.format_type != "standard" else ""
        output_file = os.path.join(self.output_dir, f"{output_name}{format_suffix}.mp4")
        
        try:
            # Create file list for ffmpeg
            list_file = os.path.join(self.output_dir, "video_list.txt")
            with open(list_file, 'w') as f:
                for video_file in valid_videos:
                    f.write(f"file '{os.path.abspath(video_file)}'\n")
            
            cmd = [
                'ffmpeg',
                '-f', 'concat',
                '-safe', '0',
                '-i', list_file,
                '-c', 'copy',
                '-y',
                output_file
            ]
            
            subprocess.run(cmd, check=True)
            
            # Clean up list file
            os.remove(list_file)
            
            return output_file
            
        except Exception as e:
            print(f"❌ Error concatenating videos: {e}")
            return valid_videos[0] if valid_videos else None  # Return first video as fallback
    
    def create_template_video(self, template_name, data, format_type=None):
        """Create video from predefined template with format support"""
        
        if format_type:
            self.format_type = format_type
        
        templates = {
            "compound_interest": self._compound_interest_template,
            "exponential_growth": self._exponential_growth_template,
            "comparison": self._comparison_template,
            "process_explanation": self._process_explanation_template,
            "concept_explanation": self._concept_explanation_template,  # NEW
            "quick_tip": self._quick_tip_template,  # NEW for reels
            "whiteboard_lesson": self._whiteboard_lesson_template,  # NEW
        }
        
        if template_name not in templates:
            raise ValueError(f"Template '{template_name}' not found")
        
        script = templates[template_name](data)
        return self.create_video_from_script(script, data.get('title', template_name), format_type=self.format_type)
    
    def _concept_explanation_template(self, data):
        """Template for simple concept explanation with SVG"""
        concept = data.get('concept', 'Concept')
        explanation = data.get('explanation', 'This is how it works')
        svg_icon = data.get('svg_icon', '')
        
        return f'''
        <WHITEBOARD_CLEAR />
        <DRAW_TEXT style="handwriting" position="top">{concept}</DRAW_TEXT>
        <WAIT duration="1" />
        
        {f'<DRAW_SVG position="center" animate="stroke" duration="2">{svg_icon}</DRAW_SVG>' if svg_icon else ''}
        
        <DRAW_TEXT style="handwriting" position="bottom" size="small">{explanation}</DRAW_TEXT>
        <WAIT duration="2" />
        '''
    
    def _quick_tip_template(self, data):
        """Template for quick tip reels"""
        tip_title = data.get('tip_title', 'Quick Tip')
        tip_content = data.get('tip_content', 'Here\'s a useful tip')
        
        return f'''
        <DRAW_TEXT style="marker" position="top" size="large">💡 {tip_title}</DRAW_TEXT>
        <WAIT duration="1" />
        
        <SKETCH_SHAPE type="rectangle" position="center" size="6,3" style="rough" />
        <DRAW_TEXT style="handwriting" position="center">{tip_content}</DRAW_TEXT>
        
        <HIGHLIGHT_CIRCLE around="center" color="YELLOW" />
        <WAIT duration="2" />
        '''
    
    def _whiteboard_lesson_template(self, data):
        """Template for whiteboard-style lessons"""
        lesson_title = data.get('title', 'Lesson')
        steps = data.get('steps', ['Step 1', 'Step 2', 'Step 3'])
        
        step_content = '\n'.join(steps)
        
        return f'''
        <WHITEBOARD_CLEAR />
        <DRAW_TEXT style="marker" position="top">{lesson_title}</DRAW_TEXT>
        <WAIT duration="1" />
        
        <SHOW_STEPS position="center">{step_content}</SHOW_STEPS>
        <WAIT duration="3" />
        
        <HIGHLIGHT_UNDERLINE target="steps" color="GREEN" />
        '''
    
    def _compound_interest_template(self, data):
        """Template for compound interest explanation"""
        principal = data.get('principal', 1000)
        rate = data.get('rate', 5)
        years = data.get('years', 10)
        final_amount = principal * (1 + rate/100) ** years
        
        return f'''
        <SHOW_TITLE>Compound Interest Explained</SHOW_TITLE>
        <WAIT duration="1" />
        
        <SHOW_TEXT position="top">Starting with ${principal}</SHOW_TEXT>
        <ANIMATE_NUMBER start="{principal}" end="{final_amount}" duration="3" />
        
        <SHOW_TEXT position="bottom">At {rate}% interest over {years} years</SHOW_TEXT>
        <WAIT duration="1" />
        
        <SHOW_EXPONENTIAL base="1.05" duration="4" />
        <SHOW_CALLOUT target="graph">This is exponential growth!</SHOW_CALLOUT>
        '''
    
    def _exponential_growth_template(self, data):
        """Template for exponential growth explanation"""
        return f'''
        <SHOW_TITLE>{data.get('title', 'Exponential Growth')}</SHOW_TITLE>
        <SHOW_EXPONENTIAL base="{data.get('base', 2)}" />
        <SHOW_TEXT>Notice how growth accelerates over time</SHOW_TEXT>
        '''
    
    def _comparison_template(self, data):
        """Template for comparison videos"""
        item1 = data.get('item1', 'Option A')
        item2 = data.get('item2', 'Option B')
        
        return f'''
        <SHOW_TITLE>Comparing {item1} vs {item2}</SHOW_TITLE>
        <SHOW_BOX width="3" height="2" position="left" label="{item1}" />
        <SHOW_BOX width="3" height="2" position="right" label="{item2}" />
        <SHOW_ARROW start="left" end="right" />
        '''
    
    def _process_explanation_template(self, data):
        """Template for step-by-step process explanation"""
        steps = data.get('steps', ['Step 1', 'Step 2', 'Step 3'])
        
        steps_content = '\\n'.join(steps)
        
        return f'''
        <SHOW_TITLE>{data.get('title', 'Process Explanation')}</SHOW_TITLE>
        <SHOW_STEPS>{steps_content}</SHOW_STEPS>
        '''
    
    def get_video_info(self, video_file):
        """Get information about generated video with format detection"""
        
        if not os.path.exists(video_file):
            return None
        
        try:
            # Use ffprobe to get video info
            cmd = [
                'ffprobe',
                '-v', 'quiet',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                video_file
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            import json
            info = json.loads(result.stdout)
            
            # Extract relevant information
            video_stream = next(
                (stream for stream in info['streams'] if stream['codec_type'] == 'video'),
                None
            )
            
            if video_stream:
                width = int(video_stream['width'])
                height = int(video_stream['height'])
                
                # Detect format based on aspect ratio
                aspect_ratio = width / height
                detected_format = "reel" if aspect_ratio < 1 else "standard"
                
                return {
                    'duration': float(info['format']['duration']),
                    'size': int(info['format']['size']),
                    'width': width,
                    'height': height,
                    'aspect_ratio': aspect_ratio,
                    'format_type': detected_format,
                    'frame_rate': eval(video_stream['r_frame_rate']),
                    'codec': video_stream['codec_name'],
                    'file_path': video_file
                }
                
        except Exception as e:
            print(f"Error getting video info: {e}")
            
        return {
            'file_path': video_file,
            'size': os.path.getsize(video_file),
            'duration': 'unknown',
            'format_type': 'unknown'
        }
    
    def batch_create_videos(self, video_configs, format_type=None):
        """Create multiple videos from configuration list with format support"""
        
        if format_type:
            self.format_type = format_type
        
        results = []
        
        for i, config in enumerate(video_configs):
            print(f"\n🎬 Processing {self.format_type} video {i+1}/{len(video_configs)}")
            
            try:
                script = config['script']
                title = config.get('title', f'Video_{i+1}')
                audio_file = config.get('audio_file')
                video_format = config.get('format_type', self.format_type)
                
                video_file = self.create_video_from_script(script, title, audio_file, video_format)
                
                results.append({
                    'success': True,
                    'title': title,
                    'format_type': video_format,
                    'file_path': video_file,
                    'info': self.get_video_info(video_file)
                })
                
            except Exception as e:
                print(f"❌ Error creating video {i+1}: {e}")
                results.append({
                    'success': False,
                    'title': config.get('title', f'Video_{i+1}'),
                    'error': str(e)
                })
        
        return results
    
    def preview_script(self, ai_script):
        """Preview what the script will generate without rendering"""
        
        from ai_interpreter import AIInterpreter
        
        # Create dummy scene for parsing
        class PreviewScene:
            def play(self, *args, **kwargs):
                pass
            def wait(self, duration):
                pass
            def clear(self):
                pass
        
        preview_scene = PreviewScene()
        interpreter = AIInterpreter(preview_scene)
        
        # Extract tokens without executing
        tokens = interpreter._extract_tokens(ai_script)
        
        preview = {
            'total_tokens': len(tokens),
            'estimated_duration': 0,
            'format_hints': {
                'whiteboard': 0,
                'reel': 0,
                'standard': 0
            },
            'elements': []
        }
        
        for token in tokens:
            token_name = token['name']
            params = token['params']
            
            duration = params.get('duration', 1)
            preview['estimated_duration'] += duration
            
            # Count format hints
            if token_name in ['DRAW_SVG', 'DRAW_TEXT', 'WHITEBOARD_CLEAR']:
                preview['format_hints']['whiteboard'] += 1
            elif 'reel' in str(params).lower():
                preview['format_hints']['reel'] += 1
            else:
                preview['format_hints']['standard'] += 1
            
            preview['elements'].append({
                'type': token_name,
                'params': params,
                'duration': duration
            })
        
        # Recommend format
        hints = preview['format_hints']
        if hints['reel'] > 0:
            preview['recommended_format'] = 'reel'
        elif hints['whiteboard'] > hints['standard']:
            preview['recommended_format'] = 'whiteboard'
        else:
            preview['recommended_format'] = 'standard'
        
        return preview
    
    def optimize_script(self, ai_script, target_duration=180, format_type=None):
        """Optimize script to fit target duration with format-specific adjustments"""
        
        if format_type == "reel" and target_duration > 60:
            target_duration = 60  # Cap reels at 60 seconds
        
        preview = self.preview_script(ai_script)
        current_duration = preview['estimated_duration']
        
        if current_duration <= target_duration:
            return ai_script
        
        # Calculate scaling factor
        scale_factor = target_duration / current_duration
        
        # Adjust durations in script
        import re
        
        def adjust_duration(match):
            current_dur = float(match.group(1))
            new_dur = max(0.5, current_dur * scale_factor)  # Minimum 0.5 seconds
            return f'duration="{new_dur:.1f}"'
        
        optimized_script = re.sub(
            r'duration="([0-9.]+)"',
            adjust_duration,
            ai_script
        )
        
        return optimized_script
    
    def export_script_template(self, script_name, ai_script, format_type=None):
        """Export script as reusable template with format info"""
        
        template_dir = os.path.join(self.output_dir, "templates")
        os.makedirs(template_dir, exist_ok=True)
        
        # Add format info to template
        template_content = {
            'script': ai_script,
            'format_type': format_type or self.format_type,
            'created_date': str(datetime.now()),
            'preview': self.preview_script(ai_script)
        }
        
        template_file = os.path.join(template_dir, f"{script_name}.json")
        
        with open(template_file, 'w') as f:
            import json
            json.dump(template_content, f, indent=2)
        
        print(f"📄 Template saved: {template_file}")
        return template_file
    
    def load_script_template(self, template_name):
        """Load script from template file with format info"""
        
        template_file = os.path.join(self.output_dir, "templates", f"{template_name}.json")
        
        if os.path.exists(template_file):
            with open(template_file, 'r') as f:
                import json
                template_data = json.load(f)
                
            if isinstance(template_data, dict):
                self.format_type = template_data.get('format_type', 'standard')
                return template_data.get('script', '')
            else:
                # Legacy text template
                return template_data
        else:
            # Try legacy .txt format
            txt_file = os.path.join(self.output_dir, "templates", f"{template_name}.txt")
            if os.path.exists(txt_file):
                with open(txt_file, 'r') as f:
                    return f.read()
            
            raise FileNotFoundError(f"Template '{template_name}' not found")
    
    def cleanup_temp_files(self):
        """Clean up temporary files"""
        
        temp_patterns = [
            "video_list.txt",
            "temp_*.mp4",
            "*_partial.mp4"
        ]
        
        import glob
        
        for pattern in temp_patterns:
            files = glob.glob(os.path.join(self.output_dir, pattern))
            for file in files:
                try:
                    os.remove(file)
                    print(f"🗑️ Cleaned up: {file}")
                except:
                    pass
    
    def get_rendering_stats(self):
        """Get statistics about rendered videos with format breakdown"""
        
        if not os.path.exists(self.output_dir):
            return {'total_videos': 0, 'total_size': 0}
        
        video_files = [f for f in os.listdir(self.output_dir) if f.endswith('.mp4')]
        total_size = sum(os.path.getsize(os.path.join(self.output_dir, f)) for f in video_files)
        
        # Categorize by format
        format_stats = {'standard': 0, 'whiteboard': 0, 'reel': 0}
        
        for video_file in video_files:
            file_path = os.path.join(self.output_dir, video_file)
            info = self.get_video_info(file_path)
            format_type = info.get('format_type', 'standard')
            
            if format_type in format_stats:
                format_stats[format_type] += 1
            else:
                format_stats['standard'] += 1
        
        return {
            'total_videos': len(video_files),
            'total_size': total_size,
            'total_size_mb': total_size / (1024 * 1024),
            'output_directory': self.output_dir,
            'video_files': video_files,
            'format_breakdown': format_stats,
            'current_format': self.format_type
        }
    
    def create_batch_reels(self, concepts, base_title="Quick Tip"):
        """Create multiple reels from a list of concepts"""
        
        print(f"📱 Creating batch reels from {len(concepts)} concepts")
        
        reel_configs = []
        
        for i, concept in enumerate(concepts):
            if isinstance(concept, str):
                # Simple concept string
                script = f'''
                <DRAW_TEXT style="marker" position="top" size="large">💡 Tip #{i+1}</DRAW_TEXT>
                <WAIT duration="0.5" />
                
                <SKETCH_SHAPE type="rectangle" position="center" size="6,3" style="rough" />
                <DRAW_TEXT style="handwriting" position="center">{concept}</DRAW_TEXT>
                <WAIT duration="2" />
                
                <HIGHLIGHT_CIRCLE around="center" color="YELLOW" />
                <WAIT duration="1" />
                '''
            else:
                # Concept dictionary with more details
                title = concept.get('title', f'Tip #{i+1}')
                content = concept.get('content', 'Quick tip')
                svg_icon = concept.get('svg_icon', '')
                
                script = f'''
                <DRAW_TEXT style="marker" position="top" size="large">💡 {title}</DRAW_TEXT>
                <WAIT duration="0.5" />
                
                {f'<DRAW_SVG position="left" animate="stroke" duration="1">{svg_icon}</DRAW_SVG>' if svg_icon else ''}
                
                <DRAW_TEXT style="handwriting" position="center">{content}</DRAW_TEXT>
                <WAIT duration="2" />
                
                <HIGHLIGHT_UNDERLINE target="center" color="GREEN" />
                '''
            
            reel_configs.append({
                'script': script,
                'title': f"{base_title}_{i+1}",
                'format_type': 'reel'
            })
        
        return self.batch_create_videos(reel_configs, format_type='reel')
    
    def create_whiteboard_series(self, lesson_data, series_title="Whiteboard Lessons"):
        """Create a series of connected whiteboard lessons"""
        
        print(f"✏️ Creating whiteboard series: {series_title}")
        
        lesson_scripts = []
        titles = []
        
        for i, lesson in enumerate(lesson_data):
            lesson_title = lesson.get('title', f'Lesson {i+1}')
            content = lesson.get('content', '')
            key_points = lesson.get('key_points', [])
            svg_diagrams = lesson.get('svg_diagrams', [])
            
            # Build lesson script
            script = f'''
            <WHITEBOARD_CLEAR />
            <DRAW_TEXT style="marker" position="top" size="large">{lesson_title}</DRAW_TEXT>
            <WAIT duration="1" />
            
            <DRAW_TEXT style="handwriting" position="center">{content}</DRAW_TEXT>
            <WAIT duration="2" />
            '''
            
            # Add SVG diagrams if provided
            for j, svg in enumerate(svg_diagrams):
                script += f'''
                <DRAW_SVG position="left" animate="stroke" duration="2" id="diagram_{j}">{svg}</DRAW_SVG>
                <WAIT duration="1" />
                '''
            
            # Add key points
            if key_points:
                points_content = '\\n'.join(key_points)
                script += f'''
                <SHOW_BULLET_POINTS position="bottom">{points_content}</SHOW_BULLET_POINTS>
                <WAIT duration="3" />
                '''
            
            # Highlight important elements
            script += '''
            <HIGHLIGHT_CIRCLE around="center" color="BLUE" />
            <WAIT duration="1" />
            '''
            
            lesson_scripts.append(script)
            titles.append(f"{series_title}_{lesson_title.replace(' ', '_')}")
        
        return self.create_multi_scene_video(lesson_scripts, titles, format_type="whiteboard")
    
    def create_comparison_reel(self, item1, item2, comparison_points, title="Quick Comparison"):
        """Create a quick comparison reel"""
        
        script = f'''
        <DRAW_TEXT style="marker" position="top" size="large">{item1} vs {item2}</DRAW_TEXT>
        <WAIT duration="1" />
        
        <SKETCH_SHAPE type="rectangle" position="left" size="3,4" style="rough" />
        <DRAW_TEXT style="handwriting" position="left">{item1}</DRAW_TEXT>
        
        <SKETCH_SHAPE type="rectangle" position="right" size="3,4" style="rough" />
        <DRAW_TEXT style="handwriting" position="right">{item2}</DRAW_TEXT>
        
        <CONNECT_ELEMENTS from="left" to="right" style="arrow" />
        <WAIT duration="1" />
        '''
        
        # Add comparison points
        for i, point in enumerate(comparison_points):
            script += f'''
            <DRAW_TEXT style="handwriting" position="bottom" size="small">• {point}</DRAW_TEXT>
            <WAIT duration="1" />
            '''
        
        script += '''
        <HIGHLIGHT_CIRCLE around="center" color="YELLOW" />
        <WAIT duration="2" />
        '''
        
        return self.create_reel_from_script(script, title)
    
    def analyze_script_complexity(self, ai_script):
        """Analyze script complexity and suggest optimizations"""
        
        preview = self.preview_script(ai_script)
        
        analysis = {
            'total_elements': preview['total_tokens'],
            'estimated_duration': preview['estimated_duration'],
            'complexity_score': 0,
            'suggestions': []
        }
        
        # Calculate complexity score
        complexity_factors = {
            'DRAW_SVG': 3,
            'ANIMATE_NUMBER': 2,
            'SHOW_GRAPH': 4,
            'TRANSITION': 1,
            'DRAW_TEXT': 1
        }
        
        for element in preview['elements']:
            token_type = element['type']
            analysis['complexity_score'] += complexity_factors.get(token_type, 1)
        
        # Generate suggestions
        if analysis['estimated_duration'] > 180:
            analysis['suggestions'].append("Consider shortening for better engagement")
        
        if analysis['complexity_score'] > 50:
            analysis['suggestions'].append("High complexity - consider splitting into multiple videos")
        
        if preview['format_hints']['reel'] > 0 and analysis['estimated_duration'] > 60:
            analysis['suggestions'].append("Reel format detected but duration too long - optimize for mobile")
        
        if preview['format_hints']['whiteboard'] > 10:
            analysis['suggestions'].append("Many whiteboard elements - ensure smooth pacing")
        
        return analysis
    
    def export_project_summary(self):
        """Export a summary of the entire project"""
        
        stats = self.get_rendering_stats()
        
        summary = {
            'project_info': {
                'output_directory': self.output_dir,
                'current_format': self.format_type,
                'quality_setting': self.quality
            },
            'video_statistics': stats,
            'supported_formats': ['standard', 'whiteboard', 'reel'],
            'supported_tokens': [
                'DRAW_SVG', 'DRAW_TEXT', 'CONNECT_ELEMENTS', 
                'HIGHLIGHT_CIRCLE', 'WHITEBOARD_CLEAR',
                'SHOW_GRAPH', 'ANIMATE_NUMBER', 'SHOW_TITLE'
            ],
            'templates_available': [
                'concept_explanation', 'quick_tip', 'whiteboard_lesson',
                'compound_interest', 'comparison', 'process_explanation'
            ]
        }
        
        summary_file = os.path.join(self.output_dir, "project_summary.json")
        
        with open(summary_file, 'w') as f:
            import json
            json.dump(summary, f, indent=2)
        
        print(f"📊 Project summary exported: {summary_file}")
        return summary_file
    
    def validate_svg_content(self, svg_content):
        """Validate SVG content before processing"""
        
        if not svg_content.strip():
            return False, "Empty SVG content"
        
        if not svg_content.strip().startswith('<svg'):
            return False, "Invalid SVG format - must start with <svg>"
        
        if not svg_content.strip().endswith('</svg>'):
            return False, "Invalid SVG format - must end with </svg>"
        
        # Basic structure validation
        required_elements = ['<svg', 'width=', 'height=']
        for element in required_elements:
            if element not in svg_content:
                return False, f"Missing required SVG element: {element}"
        
        return True, "Valid SVG content"
    
    def generate_format_recommendation(self, ai_script):
        """Generate format recommendation based on script analysis"""
        
        preview = self.preview_script(ai_script)
        analysis = self.analyze_script_complexity(ai_script)
        
        recommendations = {
            'primary_format': preview['recommended_format'],
            'confidence': 0,
            'reasons': [],
            'alternatives': []
        }
        
        # Calculate confidence and reasons
        hints = preview['format_hints']
        total_hints = sum(hints.values())
        
        if total_hints > 0:
            max_format = max(hints, key=hints.get)
            recommendations['confidence'] = (hints[max_format] / total_hints) * 100
            
            if max_format == 'whiteboard':
                recommendations['reasons'].append("Script contains whiteboard animation elements")
            elif max_format == 'reel':
                recommendations['reasons'].append("Script optimized for mobile/social media")
            else:
                recommendations['reasons'].append("Standard format elements detected")
        
        # Duration-based recommendations
        if analysis['estimated_duration'] <= 60:
            recommendations['alternatives'].append('reel')
            recommendations['reasons'].append("Short duration suitable for reels")
        
        if analysis['complexity_score'] < 20:
            recommendations['alternatives'].append('whiteboard')
            recommendations['reasons'].append("Low complexity good for whiteboard style")
        
        return recommendations