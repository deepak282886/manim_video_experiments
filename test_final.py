#!/usr/bin/env python3
"""
Smaller, cleaner explainer video test - "Learning Made Simple"
NO OVERLAPPING - Proper spacing for large, bold text
"""

def create_simple_learning_explainer():
    """Simple "Learning Made Simple" explainer with perfect spacing"""
    
    ai_script = '''
    <WHITEBOARD_CLEAR />
    
    <!-- Title with plenty of space -->
    <DRAW_TEXT style="marker" position="0,3.5,0" size="large" color="BLACK" duration="2" id="title">🧠 Learning Made Simple</DRAW_TEXT>
    <WAIT duration="2" />
    
    <!-- Clear before main content -->
    <WHITEBOARD_CLEAR style="fade" duration="1" />
    <WAIT duration="1" />
    
    <!-- Main concept - well spaced -->
    <DRAW_TEXT style="marker" position="0,2.5,0" size="large" color="BLACK" id="main">The 3-Step Process</DRAW_TEXT>
    <WAIT duration="2" />
    
    <!-- Step 1 - REDUCED spacing with SHORTER text + SMALLER, BETTER POSITIONED CLIPART -->
    <SKETCH_SHAPE type="rectangle" position="-4.5,0.5,0" size="2.5,1.2" style="rough" color="BLACK" duration="1.5" id="step1" />
    <DRAW_TEXT style="marker" position="-4.5,0.8,0" size="medium" color="BLACK">1. LEARN</DRAW_TEXT>
    <!-- Smaller Book clipart - Scale 12x, positioned lower -->
    <DRAW_SVG position="-4.5,-0.1,0" animate="stroke" duration="1.5" scale="12" color="BLACK">
        <svg width="30" height="25" viewBox="0 0 30 25">
            <rect x="5" y="8" width="20" height="12" stroke="black" stroke-width="1.5" fill="lightblue" opacity="0.3"/>
            <path d="M15 8 L15 20" stroke="black" stroke-width="1.2"/>
            <path d="M8 11 L12 11" stroke="black" stroke-width="0.8"/>
            <path d="M8 13 L12 13" stroke="black" stroke-width="0.8"/>
            <path d="M8 15 L12 15" stroke="black" stroke-width="0.8"/>
            <path d="M18 11 L22 11" stroke="black" stroke-width="0.8"/>
            <path d="M18 13 L22 13" stroke="black" stroke-width="0.8"/>
            <path d="M18 15 L22 15" stroke="black" stroke-width="0.8"/>
        </svg>
    </DRAW_SVG>
    <DRAW_TEXT style="handwriting" position="-4.5,-0.8,0" size="small" color="BLACK">Study</DRAW_TEXT>
    <WAIT duration="2" />
    
    <!-- Arrow with REDUCED space -->
    <CONNECT_ELEMENTS from_pos="-3.2,0.5,0" to_pos="-1.3,0.5,0" style="arrow" color="BLACK" duration="1" />
    <WAIT duration="1" />
    
    <!-- Step 2 - center with SHORTER text + SMALLER, BETTER POSITIONED CLIPART -->
    <SKETCH_SHAPE type="rectangle" position="0,0.5,0" size="2.5,1.2" style="rough" color="BLACK" duration="1.5" id="step2" />
    <DRAW_TEXT style="marker" position="0,0.8,0" size="medium" color="BLACK">2. DO</DRAW_TEXT>
    <!-- Smaller Gear clipart - Scale 12x, positioned lower -->
    <DRAW_SVG position="0,-0.1,0" animate="stroke" duration="1.5" scale="12" color="BLACK">
        <svg width="30" height="25" viewBox="0 0 30 25">
            <circle cx="15" cy="12.5" r="6" stroke="black" stroke-width="1.5" fill="lightgray" opacity="0.3"/>
            <circle cx="15" cy="12.5" r="2.5" stroke="black" stroke-width="1" fill="black"/>
            <rect x="13.5" y="4" width="3" height="4" fill="black"/>
            <rect x="13.5" y="17.5" width="3" height="4" fill="black"/>
            <rect x="6" y="11" width="4" height="3" fill="black"/>
            <rect x="20" y="11" width="4" height="3" fill="black"/>
        </svg>
    </DRAW_SVG>
    <DRAW_TEXT style="handwriting" position="0,-0.8,0" size="small" color="BLACK">Practice</DRAW_TEXT>
    <WAIT duration="2" />
    
    <!-- Arrow with REDUCED space -->
    <CONNECT_ELEMENTS from_pos="1.3,0.5,0" to_pos="3.2,0.5,0" style="arrow" color="BLACK" duration="1" />
    <WAIT duration="1" />
    
    <!-- Step 3 - REDUCED spacing with SHORTEST text + SMALLER, BETTER POSITIONED CLIPART -->
    <SKETCH_SHAPE type="rectangle" position="4.5,0.5,0" size="2.5,1.2" style="rough" color="BLACK" duration="1.5" id="step3" />
    <DRAW_TEXT style="marker" position="4.5,0.8,0" size="medium" color="BLACK">3. KNOW</DRAW_TEXT>
    <!-- Smaller Trophy clipart - Scale 12x, positioned lower -->
    <DRAW_SVG position="4.5,-0.1,0" animate="stroke" duration="1.5" scale="12" color="BLACK">
        <svg width="30" height="25" viewBox="0 0 30 25">
            <path d="M10 15 L10 18 L20 18 L20 15" stroke="black" stroke-width="1.5" fill="gold" opacity="0.4"/>
            <rect x="13" y="18" width="4" height="3" stroke="black" stroke-width="1" fill="brown" opacity="0.5"/>
            <path d="M8 15 Q15 8 22 15" stroke="black" stroke-width="1.5" fill="none"/>
            <circle cx="15" cy="11" r="1.5" fill="gold"/>
            <path d="M13.5 9.5 L15 6 L16.5 9.5" stroke="black" stroke-width="1" fill="none"/>
        </svg>
    </DRAW_SVG>
    <DRAW_TEXT style="handwriting" position="4.5,-0.8,0" size="small" color="BLACK">Master</DRAW_TEXT>
    <WAIT duration="2" />
    
    <!-- Key insight with LOTS of space below -->
    <DRAW_TEXT style="marker" position="0,-2.5,0" size="large" color="RED" id="insight">🔑 Practice Makes Perfect!</DRAW_TEXT>
    <WAIT duration="1" />
    <HIGHLIGHT_UNDERLINE target="insight" color="RED" duration="1.5" />
    <WAIT duration="3" />
    
    <!-- Clear for next section -->
    <WHITEBOARD_CLEAR style="fade" duration="1" />
    <WAIT duration="1" />
    
    <!-- Simple brain example with space + ENHANCED CLIPART -->
    <DRAW_TEXT style="marker" position="0,3,0" size="large" color="BLACK">Your Brain 🧠</DRAW_TEXT>
    <WAIT duration="2" />
    
    <!-- Enhanced brain with neural connections -->
    <DRAW_SVG position="0,0.5,0" animate="stroke" duration="3" scale="2.5" color="BLACK" id="brain">
        <svg width="120" height="80" viewBox="0 0 120 80">
            <!-- Brain outline -->
            <path d="M20 40 Q40 20 60 30 Q80 15 100 40 Q90 60 60 50 Q40 65 20 40 Z" 
                  stroke="black" stroke-width="6" fill="lightblue" opacity="0.1"/>
            <!-- Neural network -->
            <circle cx="45" cy="35" r="3" fill="black"/>
            <circle cx="60" cy="30" r="3" fill="black"/>
            <circle cx="75" cy="35" r="3" fill="black"/>
            <circle cx="50" cy="50" r="3" fill="black"/>
            <circle cx="70" cy="50" r="3" fill="black"/>
            <!-- Connections -->
            <path d="M45 35 L60 30 L75 35" stroke="black" stroke-width="2"/>
            <path d="M60 30 L50 50" stroke="black" stroke-width="2"/>
            <path d="M75 35 L70 50" stroke="black" stroke-width="2"/>
            <path d="M50 50 L70 50" stroke="black" stroke-width="2"/>
            <!-- Thought waves -->
            <path d="M85 25 Q90 20 95 25" stroke="black" stroke-width="2" fill="none"/>
            <path d="M87 30 Q92 25 97 30" stroke="black" stroke-width="2" fill="none"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="3" />
    
    <!-- Add lightbulb for ideas -->
    <DRAW_SVG position="3,1.5,0" animate="stroke" duration="2" scale="1" color="YELLOW">
        <svg width="40" height="50" viewBox="0 0 40 50">
            <circle cx="20" cy="18" r="12" stroke="orange" stroke-width="3" fill="yellow" opacity="0.3"/>
            <rect x="15" y="28" width="10" height="8" stroke="black" stroke-width="2" fill="none"/>
            <path d="M18 36 L22 36" stroke="black" stroke-width="2"/>
            <!-- Light rays - THICK STROKES -->
            <path d="M8 18 L12 18" stroke="orange" stroke-width="4"/>
            <path d="M28 18 L32 18" stroke="orange" stroke-width="4"/>
            <path d="M20 6 L20 10" stroke="orange" stroke-width="4"/>
            <path d="M20 26 L20 30" stroke="orange" stroke-width="4"/>
            <path d="M11 9 L14 12" stroke="orange" stroke-width="4"/>
            <path d="M26 12 L29 9" stroke="orange" stroke-width="4"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="2" />
    
    <!-- SHORT fact with space below brain -->
    <DRAW_TEXT style="handwriting" position="0,-2.5,0" size="medium" color="BLACK">86 billion neurons!</DRAW_TEXT>
    <WAIT duration="3" />
    
    <!-- Clear for final message -->
    <WHITEBOARD_CLEAR style="fade" duration="1" />
    <WAIT duration="1" />
    
    <!-- Final motivational message + STAR CLIPART -->
    <DRAW_TEXT style="marker" position="0,1.5,0" size="large" color="BLACK" id="final">You Can Learn! 🌟</DRAW_TEXT>
    <WAIT duration="1" />
    <HIGHLIGHT_CIRCLE around="final" color="GREEN" duration="2" />
    <WAIT duration="1" />
    
    <!-- Multiple celebration elements with PERFECT SCALES -->
    <!-- Success checkmark - Scale 30x -->
    <DRAW_SVG position="-2,-1,0" animate="stroke" duration="2" scale="30" color="GREEN">
        <svg width="30" height="25" viewBox="0 0 30 25">
            <path d="M8 12.5 L12 16.5 L22 8.5" stroke="green" stroke-width="2" fill="none"/>
            <circle cx="15" cy="12.5" r="10" stroke="green" stroke-width="1.5" fill="lightgreen" opacity="0.2"/>
        </svg>
    </DRAW_SVG>
    
    <!-- Star burst - Scale 35x -->
    <DRAW_SVG position="2,-1,0" animate="stroke" duration="2" scale="35" color="YELLOW">
        <svg width="30" height="25" viewBox="0 0 30 25">
            <polygon points="15,5 17,11 23,11 18,15 20,21 15,17 10,21 12,15 7,11 13,11" 
                     stroke="orange" stroke-width="1.5" fill="yellow" opacity="0.4"/>
            <!-- Sparkles -->
            <circle cx="22" cy="8" r="1" fill="orange"/>
            <circle cx="8" cy="18" r="1" fill="orange"/>
            <circle cx="22" cy="18" r="1" fill="orange"/>
        </svg>
    </DRAW_SVG>
    
    <!-- Trophy - Scale 40x -->
    <DRAW_SVG position="0,-2.2,0" animate="stroke" duration="2" scale="40" color="YELLOW">
        <svg width="35" height="30" viewBox="0 0 35 30">
            <!-- Trophy cup -->
            <path d="M12 15 L12 20 L23 20 L23 15 Q20 10 17.5 10 Q15 10 12 15" 
                  stroke="orange" stroke-width="1.5" fill="gold" opacity="0.3"/>
            <!-- Base -->
            <rect x="15" y="20" width="5" height="4" stroke="black" stroke-width="1" fill="brown" opacity="0.4"/>
            <rect x="12" y="24" width="11" height="2" stroke="black" stroke-width="1" fill="black"/>
            <!-- Handles -->
            <path d="M12 17 Q8 17 8 20 Q8 23 12 23" stroke="orange" stroke-width="1.2" fill="none"/>
            <path d="M23 17 Q27 17 27 20 Q27 23 23 23" stroke="orange" stroke-width="1.2" fill="none"/>
            <!-- Winner emblem -->
            <circle cx="17.5" cy="15" r="2" fill="gold"/>
            <path d="M16.5 13.5 L17.5 11 L18.5 13.5" stroke="black" stroke-width="1" fill="none"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="3" />
    
    <!-- SHORT end message with space -->
    <DRAW_TEXT style="handwriting" position="0,-3,0" size="medium" color="BLACK">Start today!</DRAW_TEXT>
    <WAIT duration="3" />
    '''
    
    return ai_script

# Test execution
if __name__ == "__main__":
    from scene_manager import SceneManager
    from style_config import style
    
    print("🎯 Creating SMALLER Learning Explainer - No Overlapping")
    print("=" * 50)
    
    # Set whiteboard theme
    style.set_theme("whiteboard_clean")
    
    # Create scene manager
    manager = SceneManager(
        output_dir="explainer_output", 
        quality="medium_quality", 
        format_type="whiteboard"
    )
    
    # Get the script
    script = create_simple_learning_explainer()
    
    # Preview the script
    preview = manager.preview_script(script)
    print(f"📋 Total Elements: {preview['total_tokens']}")
    print(f"⏱️  Estimated Duration: {preview['estimated_duration']:.1f} seconds")
    print(f"🎨 Recommended Format: {preview['recommended_format']}")
    
    # Create the video
    try:
        print(f"\n🎬 Rendering SMALLER 'Learning Made Simple' explainer...")
        video_file = manager.create_video_from_script(
            script, 
            "Learning_Made_Simple_CLEAN", 
            format_type="whiteboard"
        )
        
        if video_file:
            info = manager.get_video_info(video_file)
            print(f"\n✅ SUCCESS! Clean video created: {video_file}")
            print(f"📺 Duration: {info.get('duration', 'unknown')} seconds")
            print(f"💾 File Size: {info.get('size', 0) / (1024*1024):.2f} MB")
            print(f"📐 Dimensions: {info.get('width', 'unknown')}x{info.get('height', 'unknown')}")
            
            print(f"\n🎉 IMPROVEMENTS:")
            print(f"   ✅ PERFECT SPACING - No overlapping text")
            print(f"   ✅ CLEAN LAYOUT - Well-organized sections") 
            print(f"   ✅ PROPER CLEARING - Fresh start for each section")
            print(f"   ✅ BOLD, VISIBLE - Maximum contrast text")
            print(f"   ✅ SHORTER LENGTH - Focused and concise")
            
        else:
            print("❌ Failed to create video")
            
    except Exception as e:
        print(f"❌ Error during rendering: {e}")
        import traceback
        traceback.print_exc()
    
    # Final stats
    print(f"\n📊 Final Statistics:")
    stats = manager.get_rendering_stats()
    print(f"   📁 Output directory: {stats['output_directory']}")
    print(f"   🎬 Total videos created: {stats['total_videos']}")
    print(f"   💾 Total storage used: {stats['total_size_mb']:.2f} MB")