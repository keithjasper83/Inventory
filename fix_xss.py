import sys

with open("src/main.py", "r") as f:
    content = f.read()

content = content.replace(
    "    return HTMLResponse(content=str(exc.detail), status_code=exc.status_code)",
    "    import html\n    return HTMLResponse(content=html.escape(str(exc.detail)), status_code=exc.status_code)"
)

with open("src/main.py", "w") as f:
    f.write(content)
