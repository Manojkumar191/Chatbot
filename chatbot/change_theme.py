"""
Quick theme changer for competition day.
Run this script to instantly change the chatbot theme.
"""

import os
import sys

# Available themes
THEMES = {
    "1": ("healthcare", "Healthcare and Medical Information"),
    "2": ("education", "Education and Learning"),
    "3": ("technology", "Technology and Programming"),
    "4": ("environment", "Environment and Sustainability"),
    "5": ("finance", "Finance and Investment"),
    "6": ("sustainable_living", "Sustainable Living"),
    "7": ("sports", "Sports and Athletics"),
    "8": ("custom", "Create Custom Theme")
}

def change_theme():
    """Change the theme by updating theme_filter.py"""
    
    print("\n" + "="*60)
    print("🚀 QUICK THEME CHANGER FOR CHATBOT COMPETITION")
    print("="*60)
    print("\nAvailable Themes:")
    for key, (theme_id, theme_name) in THEMES.items():
        print(f"  {key}. {theme_name}")
    
    choice = input("\nSelect theme number (1-8): ").strip()
    
    if choice not in THEMES:
        print("❌ Invalid choice!")
        return
    
    theme_id, theme_name = THEMES[choice]
    
    if choice == "8":
        # Custom theme creation
        print("\n📝 CREATE CUSTOM THEME")
        theme_id = input("Enter theme ID (lowercase, no spaces): ").strip().lower().replace(" ", "_")
        theme_name = input("Enter theme display name: ").strip()
        
        keywords = input("Enter keywords (comma-separated): ").strip()
        keyword_list = [k.strip() for k in keywords.split(",")]
        
        description = input("Enter theme description: ").strip()
        
        # Read current file
        file_path = os.path.join("backend", "app", "theme_filter.py")
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Create custom theme block
        custom_theme = f'''
    "{theme_id}": ThemeFilter(
        theme="{theme_name}",
        theme_keywords={keyword_list},
        theme_description="{description}"
    ),
'''
        
        # Insert before closing brace
        insert_pos = content.rfind("}")
        content = content[:insert_pos] + custom_theme + "\n" + content[insert_pos:]
        
        # Update CURRENT_THEME
        content = content.replace(
            'CURRENT_THEME = ',
            f'CURRENT_THEME = "{theme_id}"  # Changed to {theme_name}\n# Old: CURRENT_THEME = '
        )
        
        # Write back
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"\n✅ Custom theme '{theme_name}' created and activated!")
    
    else:
        # Use existing theme
        file_path = os.path.join("backend", "app", "theme_filter.py")
        
        # Read file
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        # Find and update CURRENT_THEME line
        for i, line in enumerate(lines):
            if line.strip().startswith("CURRENT_THEME ="):
                lines[i] = f'CURRENT_THEME = "{theme_id}"  # {theme_name}\n'
                break
        
        # Write back
        with open(file_path, "w", encoding="utf-8") as f:
            f.writelines(lines)
        
        print(f"\n✅ Theme changed to: {theme_name}")
    
    print("\n🔄 Changes applied! If server is running, it will auto-reload.")
    print("🌐 Refresh your browser to see the new theme.")
    print("="*60 + "\n")

if __name__ == "__main__":
    # Change to project root directory
    if os.path.basename(os.getcwd()) == "backend":
        os.chdir("..")
    
    try:
        change_theme()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you're running this from the project root directory!")
        sys.exit(1)
