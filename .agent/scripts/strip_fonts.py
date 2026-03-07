import os

APPS_DIR = r"e:\AI CODING\= DAN PROJECTS\ib-subject-html-maker\IB-Chemistry-Apps"

def strip_fonts():
    count = 0
    for filename in os.listdir(APPS_DIR):
        if not filename.endswith(".html"):
            continue
            
        filepath = os.path.join(APPS_DIR, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        new_lines = []
        modified = False
        for line in lines:
            if "fonts.googleapis.com" in line:
                modified = True
                continue # Skip this line
            new_lines.append(line)
            
        if modified:
            with open(filepath, "w", encoding="utf-8") as f:
                f.writelines(new_lines)
            print(f"Fixed: {filename}")
            count += 1
            
    print(f"Total fixed: {count}")

if __name__ == "__main__":
    strip_fonts()
