from flask import request, jsonify # Import request to read URL query parameters and jsonify to send JSON responses

# Paginate SQLAlchemy query and return JSON data
def paginate_query(query, schema, default_per_page=10):

    # Get 'page' from URL params, default 1 as int
    page = request.args.get('page', 1, type=int)

    # Get 'per_page' from URL params, default to default_per_page as int
    per_page = request.args.get('per_page', default_per_page, type=int)

    # Paginate query with page and per_page; no error if out of range
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)

    # Return JSON with serialized items, total count, pages, and current page
    return jsonify({
        "items": schema.dump(paginated.items, many=True),
        "total": paginated.total,
        "pages": paginated.pages,
        "current_page": paginated.page
    })