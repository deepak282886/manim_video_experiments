#!/usr/bin/env python3
"""
Massive Scale SVG Test with Complex Shapes
Testing scales 10x, 15x, 20x with detailed clipart
"""

def create_massive_svg_test():
    """Test massive scales with complex SVG clipart"""
    
    ai_script = '''
    <WHITEBOARD_CLEAR />
    
    <!-- Title -->
    <DRAW_TEXT style="marker" position="0,3.5,0" size="large" color="BLACK" duration="1">Massive Scale SVG Test</DRAW_TEXT>
    <WAIT duration="1" />
    
    <!-- Test 1: Scale 10x - Book -->
    <DRAW_TEXT style="handwriting" position="-4,2.5,0" size="small" color="BLACK">Scale 10x: Book</DRAW_TEXT>
    <DRAW_SVG position="-4,1,0" animate="stroke" duration="2" scale="10" color="BLACK">
        <svg width="40" height="30" viewBox="0 0 40 30">
            <rect x="5" y="8" width="30" height="15" stroke="black" stroke-width="2" fill="none"/>
            <path d="M20 8 L20 23" stroke="black" stroke-width="1.5"/>
            <path d="M8 12 L17 12" stroke="black" stroke-width="1"/>
            <path d="M8 16 L17 16" stroke="black" stroke-width="1"/>
            <path d="M23 12 L32 12" stroke="black" stroke-width="1"/>
            <path d="M23 16 L32 16" stroke="black" stroke-width="1"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="2" />
    
    <!-- Test 2: Scale 15x - Gear -->
    <DRAW_TEXT style="handwriting" position="0,2.5,0" size="small" color="BLACK">Scale 15x: Gear</DRAW_TEXT>
    <DRAW_SVG position="0,1,0" animate="stroke" duration="2" scale="15" color="BLACK">
        <svg width="40" height="30" viewBox="0 0 40 30">
            <circle cx="20" cy="15" r="8" stroke="black" stroke-width="2" fill="none"/>
            <circle cx="20" cy="15" r="3" stroke="black" stroke-width="1.5" fill="black"/>
            <rect x="18" y="3" width="4" height="6" fill="black"/>
            <rect x="18" y="21" width="4" height="6" fill="black"/>
            <rect x="8" y="13" width="6" height="4" fill="black"/>
            <rect x="26" y="13" width="6" height="4" fill="black"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="2" />
    
    <!-- Test 3: Scale 20x - Trophy -->
    <DRAW_TEXT style="handwriting" position="4,2.5,0" size="small" color="BLACK">Scale 20x: Trophy</DRAW_TEXT>
    <DRAW_SVG position="4,1,0" animate="stroke" duration="2" scale="20" color="BLACK">
        <svg width="40" height="30" viewBox="0 0 40 30">
            <path d="M12 18 L12 22 L28 22 L28 18" stroke="black" stroke-width="2" fill="none"/>
            <rect x="17" y="22" width="6" height="4" stroke="black" stroke-width="1.5" fill="none"/>
            <path d="M10 18 Q20 8 30 18" stroke="black" stroke-width="2" fill="none"/>
            <circle cx="20" cy="13" r="2" fill="black"/>
            <path d="M18 11 L20 7 L22 11" stroke="black" stroke-width="1.5" fill="none"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="2" />
    
    <!-- Clear and test SUPER complex SVG -->
    <WHITEBOARD_CLEAR style="fade" duration="1" />
    <WAIT duration="1" />
    
    <!-- Super Complex Test: Detailed Book with Scale 25x -->
    <DRAW_TEXT style="marker" position="0,3,0" size="large" color="BLACK">Super Complex: Scale 25x</DRAW_TEXT>
    <WAIT duration="1" />
    
    <DRAW_SVG position="0,0.5,0" animate="stroke" duration="3" scale="25" color="BLACK">
        <svg width="50" height="40" viewBox="0 0 50 40">
            <!-- Book cover -->
            <rect x="8" y="12" width="34" height="18" stroke="black" stroke-width="2" fill="lightblue" opacity="0.2"/>
            <!-- Book spine -->
            <path d="M25 12 L25 30" stroke="black" stroke-width="2"/>
            <!-- Left page lines -->
            <path d="M12 16 L21 16" stroke="black" stroke-width="0.8"/>
            <path d="M12 19 L21 19" stroke="black" stroke-width="0.8"/>
            <path d="M12 22 L21 22" stroke="black" stroke-width="0.8"/>
            <path d="M12 25 L18 25" stroke="black" stroke-width="0.8"/>
            <!-- Right page lines -->
            <path d="M29 16 L38 16" stroke="black" stroke-width="0.8"/>
            <path d="M29 19 L38 19" stroke="black" stroke-width="0.8"/>
            <path d="M29 22 L38 22" stroke="black" stroke-width="0.8"/>
            <path d="M29 25 L35 25" stroke="black" stroke-width="0.8"/>
            <!-- Book binding -->
            <path d="M8 12 Q7 15 8 18 Q7 21 8 24 Q7 27 8 30" stroke="black" stroke-width="1.5" fill="none"/>
            <path d="M42 12 Q43 15 42 18 Q43 21 42 24 Q43 27 42 30" stroke="black" stroke-width="1.5" fill="none"/>
            <!-- Bookmark -->
            <rect x="23" y="8" width="4" height="8" fill="red" stroke="black" stroke-width="1"/>
            <path d="M25 16 L23 14 L27 14 Z" fill="red" stroke="black" stroke-width="1"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="3" />
    
    <!-- Ultra Complex: Detailed Lightbulb with Scale 30x -->
    <DRAW_TEXT style="handwriting" position="0,-2,0" size="medium" color="BLACK">Ultra Complex: Scale 30x</DRAW_TEXT>
    <WAIT duration="1" />
    
    <DRAW_SVG position="0,-3,0" animate="stroke" duration="3" scale="30" color="BLACK">
        <svg width="40" height="35" viewBox="0 0 40 35">
            <!-- Bulb -->
            <circle cx="20" cy="15" r="8" stroke="orange" stroke-width="2" fill="yellow" opacity="0.3"/>
            <!-- Filament -->
            <path d="M16 12 Q20 8 24 12" stroke="black" stroke-width="1" fill="none"/>
            <path d="M16 18 Q20 22 24 18" stroke="black" stroke-width="1" fill="none"/>
            <!-- Base threads -->
            <rect x="16" y="22" width="8" height="2" stroke="black" stroke-width="1" fill="gray" opacity="0.5"/>
            <rect x="16" y="24" width="8" height="2" stroke="black" stroke-width="1" fill="gray" opacity="0.5"/>
            <rect x="16" y="26" width="8" height="2" stroke="black" stroke-width="1" fill="gray" opacity="0.5"/>
            <!-- Light rays -->
            <path d="M5 15 L10 15" stroke="orange" stroke-width="2"/>
            <path d="M30 15 L35 15" stroke="orange" stroke-width="2"/>
            <path d="M20 2 L20 7" stroke="orange" stroke-width="2"/>
            <path d="M20 23 L20 28" stroke="orange" stroke-width="2"/>
            <path d="M9 6 L12 9" stroke="orange" stroke-width="1.5"/>
            <path d="M28 9 L31 6" stroke="orange" stroke-width="1.5"/>
            <path d="M9 24 L12 21" stroke="orange" stroke-width="1.5"/>
            <path d="M28 21 L31 24" stroke="orange" stroke-width="1.5"/>
            <!-- Sparkles -->
            <circle cx="32" cy="8" r="1" fill="yellow"/>
            <circle cx="8" cy="22" r="1" fill="yellow"/>
            <circle cx="32" cy="22" r="1" fill="yellow"/>
        </svg>
    </DRAW_SVG>
    <WAIT duration="4" />
    '''
    
    return ai_script

# Test execution
if __name__ == "__main__":
    from scene_manager import SceneManager
    from style_config import style
    
    print("🚀 Testing MASSIVE Scale & Complex SVG")
    print("=" * 45)
    
    # Set whiteboard theme
    style.set_theme("whiteboard_clean")
    
    # Create scene manager
    manager = SceneManager(
        output_dir="explainer_output", 
        quality="medium_quality", 
        format_type="whiteboard"
    )
    
    # Get the script
    script = create_massive_svg_test()
    
    # Create the video
    try:
        print(f"\n🎬 Rendering Massive Scale SVG test...")
        video_file = manager.create_video_from_script(
            script, 
            "Massive_Scale_SVG_Test", 
            format_type="whiteboard"
        )
        
        if video_file:
            print(f"\n✅ Massive scale test created: {video_file}")
            print(f"📺 Testing scales: 10x, 15x, 20x, 25x, 30x")
            print(f"🎨 Complex elements: Books, Gears, Trophies, Lightbulbs")
            print(f"🔍 This will show us the perfect scale for clipart!")
            
        else:
            print("❌ Failed to create massive scale test")
            
    except Exception as e:
        print(f"❌ Error during rendering: {e}")
        import traceback
        traceback.print_exc()