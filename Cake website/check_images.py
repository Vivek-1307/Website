from app import app, db, Product

with app.app_context():
    products = Product.query.all()
    for p in products:
        if not p.image_url or p.image_url.strip() == "":
            print(f"MISSING: {p.id} - {p.name}")
        else:
            print(f"OK: {p.id} - {p.name} - {p.image_url[:50]}...")
