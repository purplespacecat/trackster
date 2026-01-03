# Assets Directory

This directory is for static assets used by the application.

## Purpose

Store static files such as:
- Images (logos, icons, illustrations)
- Fonts
- CSS files (if not using Tailwind)
- JavaScript files
- Other static resources

## Usage with Reflex

Reflex automatically serves static assets from the `assets/` directory. Files placed here will be accessible at:

```
http://localhost:3000/assets/filename.ext
```

## Organization

Consider organizing assets by type:

```
assets/
├── images/
│   ├── logo.png
│   ├── favicon.ico
│   └── icons/
├── fonts/
│   └── custom-font.woff2
└── styles/
    └── custom.css
```

## Examples

### Using Images in Reflex

```python
import reflex as rx

def my_component():
    return rx.image(src="/assets/images/logo.png", alt="Logo")
```

### Custom Favicon

Place `favicon.ico` in this directory and reference it in your app:

```python
app = rx.App()
app.add_page(index, route="/", title="Trackster")
```

## Notes

- Assets are served statically and not processed by Reflex
- For production, consider using a CDN for better performance
- Large files should be optimized before adding to this directory
- This directory is tracked in git (except for specific exclusions in .gitignore)
