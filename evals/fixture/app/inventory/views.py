"""HTML for the storefront page."""
from html import escape


def render_item(item):
    """A regular row: the name, then the price, then any note."""
    name = '<span class="name">' + escape(item["name"]) + "</span>"
    parts = [name, price_tag(item)]
    if item.get("note"):
        parts.append('<em class="note">' + escape(item["note"]) + "</em>")
    return '<li class="item">' + " ".join(parts) + "</li>"


def render_featured_item(item):
    """A featured row: a badge and the price lead, and the name is set in bold."""
    name = "<strong>" + escape(item["name"]) + "</strong>"
    parts = ['<span class="badge">Featured</span>', price_tag(item), name]
    if item.get("note"):
        parts.append('<em class="note">' + escape(item["note"]) + "</em>")
    return '<li class="item featured">' + " ".join(parts) + "</li>"


def price_tag(item):
    return '<span class="price">$' + format(item["price"], ".2f") + "</span>"


def render_page(items):
    rows = [
        render_featured_item(item) if item["featured"] else render_item(item)
        for item in items
    ]
    return "<ul>" + "".join(rows) + "</ul>"
