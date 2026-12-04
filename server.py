import shutil
from pathlib import Path
from mcp.server.mcpserver import MCPServer

# 1. Create your MCP Server
mcp = MCPServer("Smart Folder Cleaner")

# 2. Define the AI Tool
@mcp.tool()
def organize_downloads() -> str:
    """Sorts messy files in the Windows Downloads folder into clean subfolders."""
    downloads = Path.home() / "Downloads"
    
    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
        "Videos": [".mp4", ".mkv", ".mov", ".avi"],
        "Installers": [".exe", ".msi", ".zip", ".rar"]
    }
    
    moved_count = 0
    for item in downloads.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            for folder_name, extensions in categories.items():
                if ext in extensions:
                    target_dir = downloads / folder_name
                    target_dir.mkdir(exist_ok=True)
                    shutil.move(str(item), str(target_dir / item.name))
                    moved_count += 1
                    break
                    
    return f"Success! Organized {moved_count} files into clean folders."

# 3. Start the MCP Server
if __name__ == "__main__":
    mcp.run()