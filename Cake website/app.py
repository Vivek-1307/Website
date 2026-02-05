from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Product, Contact, Order
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here' # Change this in production
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'royal_cake.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Initialize database and add dummy data if empty
def create_tables():
    with app.app_context():
        # ALWAYS reset DB for Schema Update while in development to ensure new columns exist
        db.drop_all()
        db.create_all()
        # Add User's Specific Catalog (Theobroma Style)
        sample_products = [
            # --- REGULAR CAKES (1/2 kg = 500g) ---
            Product(name="Chocolate Cake", description="Classic rich chocolate cake", price=350.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800&q=80"),
            Product(name="Vanilla Cake", description="Light and fluffy vanilla sponge", price=300.0, category="Cake", is_eggless=True, flavor="Vanilla", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1519340333755-56e9c1d04579?w=800&q=80"),
            Product(name="Black Forest Cake", description="Chocolate layers with cherry", price=300.0, category="Cake", is_eggless=False, flavor="Chocolate", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1606890737304-57a1ca8a5b62?w=800&q=80"),
            Product(name="White Forest Cake", description="White chocolate with cherry", price=350.0, category="Cake", is_eggless=False, flavor="Vanilla", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1562440499-64c9a5cca31b?w=800&q=80"),
            Product(name="Butterscotch Cake", description="Creamy butterscotch delight", price=350.0, category="Cake", is_eggless=True, flavor="Vanilla", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1557925923-cd4648e211a0?w=800&q=80"),
            Product(name="Red Velvet Cake", description="Smooth red velvet with cream cheese", price=400.0, category="Cake", is_eggless=False, flavor="Red Velvet", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1616541823729-00fe0aacd32c?w=800&q=80"),
            Product(name="Rasmalai Cake", description="Traditional rasmalai flavored cake", price=500.0, category="Cake", is_eggless=True, flavor="Vanilla", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80"),
            Product(name="Choco Truffle Cake", description="Rich chocolate truffle layers", price=650.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1571115177098-24ec42ed204d?w=800&q=80"),
            Product(name="Mango Cake", description="Fresh mango flavored cake", price=400.0, category="Cake", is_eggless=True, flavor="Fruit", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1557308536-ee471ef2c390?w=800&q=80"),
            Product(name="Strawberry Cake", description="Fresh strawberry delight", price=400.0, category="Cake", is_eggless=True, flavor="Fruit", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1565958011703-44f9829ba187?w=800&q=80"),
            Product(name="Pineapple Cake", description="Tropical pineapple cake", price=400.0, category="Cake", is_eggless=True, flavor="Fruit", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1488477181946-6428a0291777?w=800&q=80"),
            Product(name="Oreo Cake", description="Cookies and cream perfection", price=400.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=800&q=80"),
            Product(name="Pista Cake", description="Rich pistachio flavored cake", price=450.0, category="Cake", is_eggless=True, flavor="Vanilla", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1586788680434-30d324671b1c?w=800&q=80"),
            Product(name="Nutella Cake", description="Premium Nutella chocolate cake", price=750.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1464349095431-e9a21285b5f3?w=800&q=80"),
            Product(name="Chocochip Cake", description="Chocolate chip studded cake", price=650.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1606313564200-e75d5e30476d?w=800&q=80"),
            Product(name="Ferrero Rocher Cake", description="Luxurious Ferrero Rocher cake", price=900.0, category="Cake", is_eggless=False, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800&q=80"),
            Product(name="Gulab Jamun Cake", description="Traditional gulab jamun cake fusion", price=600.0, category="Cake", is_eggless=True, flavor="Vanilla", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80"),
            Product(name="Black Currant Cake", description="Tangy black currant cake", price=400.0, category="Cake", is_eggless=True, flavor="Fruit", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1533134242443-d4fd215305ad?w=800&q=80"),
            Product(name="Blueberry Cake", description="Fresh blueberry cake", price=400.0, category="Cake", is_eggless=True, flavor="Fruit", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1513342082260-264667d71688?w=800&q=80"),
            Product(name="Rose Milk Cake", description="Delicate rose milk flavored cake", price=400.0, category="Cake", is_eggless=True, flavor="Vanilla", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1562772379-08ae7dc00018?w=800&q=80"),
            Product(name="Choco Almond Cake", description="Chocolate with crunchy almonds", price=400.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=False, weight="500gm", image_url="https://images.unsplash.com/photo-1542826438-bd32f43d626f?w=800&q=80"),
            Product(name="KitKat Cake", description="KitKat chocolate bar cake", price=900.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1606890737304-57a1ca8a5b62?w=800&q=80"),
            Product(name="Fruit Cake", description="Mixed fruit celebration cake", price=900.0, category="Cake", is_eggless=True, flavor="Fruit", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1488477181946-6428a0291777?w=800&q=80"),
            Product(name="Pinata Cake", description="Surprise pinata cake with treats inside", price=1000.0, category="Cake", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1558301211-0d8c8ddee6ec?w=800&q=80"),

            # --- BENTO CAKES (200g) ---
            Product(name="Vanilla Bento", description="Mini vanilla bento cake", price=150.0, category="Bento", is_eggless=True, flavor="Vanilla", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1519340333755-56e9c1d04579?w=800&q=80"),
            Product(name="Chocolate Bento", description="Mini chocolate bento cake", price=190.0, category="Bento", is_eggless=True, flavor="Chocolate", is_gift=False, weight="200gm", image_url="/static/images/products/chocolate_bento.png"),
            Product(name="Black Forest Bento", description="Mini black forest bento", price=200.0, category="Bento", is_eggless=False, flavor="Chocolate", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1606890737304-57a1ca8a5b62?w=800&q=80"),
            Product(name="White Forest Bento", description="Mini white forest bento", price=200.0, category="Bento", is_eggless=False, flavor="Vanilla", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1550617931-e17a7b70dce2?w=800&q=80"),
            Product(name="Black Currant Bento", description="Mini black currant bento", price=200.0, category="Bento", is_eggless=True, flavor="Fruit", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1533134242443-d4fd215305ad?w=800&q=80"),
            Product(name="Butterscotch Bento", description="Mini butterscotch bento", price=200.0, category="Bento", is_eggless=True, flavor="Vanilla", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1557925923-cd4648e211a0?w=800&q=80"),
            Product(name="Strawberry Bento", description="Mini strawberry bento", price=200.0, category="Bento", is_eggless=True, flavor="Fruit", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1565958011703-44f9829ba187?w=800&q=80"),
            Product(name="Mango Bento", description="Mini mango bento", price=200.0, category="Bento", is_eggless=True, flavor="Fruit", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1557308536-ee471ef2c390?w=800&q=80"),
            Product(name="Pineapple Bento", description="Mini pineapple bento", price=200.0, category="Bento", is_eggless=True, flavor="Fruit", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1488477181946-6428a0291777?w=800&q=80"),
            Product(name="Choco Truffle Bento", description="Mini choco truffle bento", price=250.0, category="Bento", is_eggless=True, flavor="Chocolate", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1571115177098-24ec42ed204d?w=800&q=80"),
            Product(name="Oreo Bento", description="Mini Oreo bento", price=200.0, category="Bento", is_eggless=True, flavor="Chocolate", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=800&q=80"),
            Product(name="Rasmalai Bento", description="Mini rasmalai bento", price=300.0, category="Bento", is_eggless=True, flavor="Vanilla", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80"),
            Product(name="Pista Bento", description="Mini pista bento", price=250.0, category="Bento", is_eggless=True, flavor="Vanilla", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1586788680434-30d324671b1c?w=800&q=80"),
            Product(name="KitKat Bento", description="Mini KitKat bento", price=350.0, category="Bento", is_eggless=True, flavor="Chocolate", is_gift=True, weight="200gm", image_url="https://images.unsplash.com/photo-1606890737304-57a1ca8a5b62?w=800&q=80"),
            Product(name="Premium Nutella Bento", description="Mini premium Nutella bento", price=350.0, category="Bento", is_eggless=True, flavor="Chocolate", is_gift=True, weight="200gm", image_url="https://images.unsplash.com/photo-1464349095431-e9a21285b5f3?w=800&q=80"),
            Product(name="Biscoff Bento", description="Mini Biscoff bento", price=400.0, category="Bento", is_eggless=True, flavor="Vanilla", is_gift=True, weight="200gm", image_url="https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80"),
            Product(name="Ferrero Rocher Bento", description="Mini Ferrero Rocher bento", price=450.0, category="Bento", is_eggless=False, flavor="Chocolate", is_gift=True, weight="200gm", image_url="https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800&q=80"),
            Product(name="Gulab Jamun Bento", description="Mini gulab jamun bento", price=350.0, category="Bento", is_eggless=True, flavor="Vanilla", is_gift=True, weight="200gm", image_url="https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80"),
            Product(name="Peanut Butter Bento", description="Mini peanut butter bento", price=350.0, category="Bento", is_eggless=True, flavor="Chocolate", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1542826438-bd32f43d626f?w=800&q=80"),
            Product(name="Chocochip Bento", description="Mini chocochip bento", price=300.0, category="Bento", is_eggless=True, flavor="Chocolate", is_gift=False, weight="200gm", image_url="https://images.unsplash.com/photo-1606313564200-e75d5e30476d?w=800&q=80"),
            Product(name="Cute Mini Bouquet", description="Adorable mini cake bouquet", price=300.0, category="Bento", is_eggless=True, flavor="Multiple", is_gift=True, weight="200gm", image_url="https://images.unsplash.com/photo-1562772379-08ae7dc00018?w=800&q=80"),

            # --- BROWNIES (1/4 kg = 250g) ---
            Product(name="Plain Brownie", description="Classic chocolate brownie", price=200.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="/static/images/products/walnut_brownie.png"),
            Product(name="Assorted Brownie - Classic", description="Classic assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="/static/images/products/cookie_brownie.png"),
            Product(name="Assorted Brownie - Double Chocolate", description="Double chocolate assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1564355808853-1ce6e4b6e4d9?w=800&q=80"),
            Product(name="Assorted Brownie - Triple Chocolate", description="Triple chocolate assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1606890737304-57a1ca8a5b62?w=800&q=80"),
            Product(name="Assorted Brownie - White Chocolate", description="White chocolate assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1562440499-64c9a5cca31b?w=800&q=80"),
            Product(name="Assorted Brownie - KitKat", description="KitKat assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=800&q=80"),
            Product(name="Assorted Brownie - Oreo", description="Oreo assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=800&q=80"),
            Product(name="Assorted Brownie - Almond", description="Almond assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1542826438-bd32f43d626f?w=800&q=80"),
            Product(name="Assorted Brownie - Sprinkles", description="Sprinkles assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1606313564200-e75d5e30476d?w=800&q=80"),
            Product(name="Assorted Brownie - Chocochip", description="Chocochip assorted brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1606313564200-e75d5e30476d?w=800&q=80"),
            Product(name="Brownie Slab", description="Large brownie slab", price=300.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1607920591413-4ec007e70023?w=800&q=80"),
            Product(name="Red Velvet Brownie", description="Red velvet flavored brownie", price=350.0, category="Brownie", is_eggless=False, flavor="Red Velvet", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1616541823729-00fe0aacd32c?w=800&q=80"),
            Product(name="Nutella Brownie", description="Premium Nutella brownie", price=350.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=True, weight="250gm", image_url="/static/images/products/overload_brownie.png"),
            Product(name="Blondie", description="White chocolate blondie", price=350.0, category="Brownie", is_eggless=True, flavor="Vanilla", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1519340333755-56e9c1d04579?w=800&q=80"),
            Product(name="Biscoff Brownie", description="Biscoff flavored brownie", price=350.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=True, weight="250gm", image_url="/static/images/products/millionaire_brownie.png"),
            Product(name="Rose Milk Blondie", description="Rose milk flavored blondie", price=350.0, category="Brownie", is_eggless=True, flavor="Vanilla", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1562772379-08ae7dc00018?w=800&q=80"),
            Product(name="Pista Blondie", description="Pistachio flavored blondie", price=350.0, category="Brownie", is_eggless=True, flavor="Vanilla", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1586788680434-30d324671b1c?w=800&q=80"),
            Product(name="Brookies", description="Brownie and cookie fusion", price=350.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=800&q=80"),

            # --- GLUTEN-FREE BROWNIES (1/4 kg = 250g) ---
            Product(name="Ragi Brownie", description="Healthy ragi flour brownie", price=300.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1607920591413-4ec007e70023?w=800&q=80"),
            Product(name="Karupukavuni Brownie", description="Black rice brownie", price=350.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=True, weight="250gm", image_url="https://images.unsplash.com/photo-1606313564200-e75d5e30476d?w=800&q=80"),
            Product(name="Wheat Brownie", description="Whole wheat brownie", price=250.0, category="Brownie", is_eggless=True, flavor="Chocolate", is_gift=False, weight="250gm", image_url="https://images.unsplash.com/photo-1607920591413-4ec007e70023?w=800&q=80"),

            # --- DREAM CAKES (Layered Cakes in Tins) ---
            Product(name="Chocolate Dream Cake", description="5 layer chocolate indulgence in a tin", price=600.0, category="Dream Cake", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1571115177098-24ec42ed204d?w=800&q=80"),
            Product(name="Tiramisu Dream Cake", description="Coffee infused layers with mascarpone", price=700.0, category="Dream Cake", is_eggless=False, flavor="Vanilla", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800&q=80"),
            Product(name="Red Velvet Dream Cake", description="Layered red velvet with cream cheese", price=650.0, category="Dream Cake", is_eggless=False, flavor="Red Velvet", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1562280963-8a5475740a10?w=800&q=80"),
            Product(name="Lotus Biscoff Dream Cake", description="Caramel biscoff layered dream", price=750.0, category="Dream Cake", is_eggless=True, flavor="Vanilla", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80"),
            Product(name="Nutella Dream Cake", description="Premium Nutella layered cake", price=800.0, category="Dream Cake", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1512484491122-832ceda59275?w=800&q=80"),
            Product(name="Oreo Dream Cake", description="Cookies and cream layered delight", price=650.0, category="Dream Cake", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=800&q=80"),
            Product(name="Strawberry Dream Cake", description="Fresh strawberry layered cake", price=700.0, category="Dream Cake", is_eggless=True, flavor="Fruit", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1565958011703-44f9829ba187?w=800&q=80"),
            Product(name="Mango Dream Cake", description="Tropical mango layered cake", price=700.0, category="Dream Cake", is_eggless=True, flavor="Fruit", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1557308536-ee471ef2c390?w=800&q=80"),
            Product(name="Blueberry Dream Cake", description="Blueberry compote layered cake", price=750.0, category="Dream Cake", is_eggless=True, flavor="Fruit", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1533134242443-d4fd215305ad?w=800&q=80"),
            Product(name="Rasmalai Dream Cake", description="Traditional rasmalai layered fusion", price=800.0, category="Dream Cake", is_eggless=True, flavor="Vanilla", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1621303837174-89787a7d4729?w=800&q=80"),
            Product(name="Ferrero Rocher Dream Cake", description="Luxurious Ferrero Rocher layers", price=950.0, category="Dream Cake", is_eggless=False, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800&q=80"),
            Product(name="KitKat Dream Cake", description="KitKat chocolate layered cake", price=900.0, category="Dream Cake", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1606890737304-57a1ca8a5b62?w=800&q=80"),

            # --- CUSTOMISE CAKES ---
            Product(name="Custom Birthday Cake", description="Personalized birthday cake with custom design", price=1000.0, category="Customise Cakes", is_eggless=True, flavor="Vanilla", is_gift=True, weight="1kg", image_url="https://images.unsplash.com/photo-1558301211-0d8c8ddee6ec?w=800&q=80"),
            Product(name="Wedding Tier Cake", description="Elegant multi-tier wedding cake", price=2500.0, category="Customise Cakes", is_eggless=False, flavor="Vanilla", is_gift=True, weight="3kg", image_url="https://images.unsplash.com/photo-1535254973040-607b474cb50d?w=800&q=80"),
            Product(name="Anniversary Theme Cake", description="Romantic anniversary cake with hearts", price=1200.0, category="Customise Cakes", is_eggless=True, flavor="Red Velvet", is_gift=True, weight="1.5kg", image_url="https://images.unsplash.com/photo-1562772379-08ae7dc00018?w=800&q=80"),
            Product(name="Engagement Cake", description="Beautiful engagement ring theme cake", price=1500.0, category="Customise Cakes", is_eggless=False, flavor="Vanilla", is_gift=True, weight="1.5kg", image_url="https://images.unsplash.com/photo-1623428454614-abaf00244e52?w=800&q=80"),
            Product(name="Kids Cartoon Cake", description="Spiderman, Frozen, Peppa Pig character cakes", price=1300.0, category="Customise Cakes", is_eggless=True, flavor="Chocolate", is_gift=True, weight="1kg", image_url="https://images.unsplash.com/photo-1535141192574-5d4897c12636?w=800&q=80"),
            Product(name="Baby Shower Cake", description="Adorable baby shower themed cake", price=1100.0, category="Customise Cakes", is_eggless=True, flavor="Vanilla", is_gift=True, weight="1kg", image_url="https://images.unsplash.com/photo-1550617931-e17a7b70dce2?w=800&q=80"),
            Product(name="Graduation Cake", description="Celebrate achievements with custom graduation cake", price=1000.0, category="Customise Cakes", is_eggless=True, flavor="Chocolate", is_gift=True, weight="1kg", image_url="https://images.unsplash.com/photo-1535141192574-5d4897c12636?w=800&q=80"),
            Product(name="Corporate Event Cake", description="Professional cakes for corporate events", price=2000.0, category="Customise Cakes", is_eggless=True, flavor="Vanilla", is_gift=True, weight="2kg", image_url="https://images.unsplash.com/photo-1486427944299-d1955d23e34d?w=800&q=80"),
            Product(name="Photo Cake", description="Personalized photo printed cake", price=900.0, category="Customise Cakes", is_eggless=True, flavor="Vanilla", is_gift=True, weight="1kg", image_url="https://images.unsplash.com/photo-1558301211-0d8c8ddee6ec?w=800&q=80"),
            Product(name="Number Cake", description="Trendy number shaped cake", price=1200.0, category="Customise Cakes", is_eggless=True, flavor="Vanilla", is_gift=True, weight="1.5kg", image_url="https://images.unsplash.com/photo-1562772379-08ae7dc00018?w=800&q=80"),

            # --- GIFTS ---
            Product(name="Assorted Brownie Box", description="Box of 6 assorted premium brownies", price=500.0, category="Gifts", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1607920591413-4ec007e70023?w=800&q=80"),
            Product(name="Grand Celebration Hamper", description="Deluxe hamper with cakes, brownies and cookies", price=1500.0, category="Gifts", is_eggless=True, flavor="Multiple", is_gift=True, weight="1.5kg", image_url="https://images.unsplash.com/photo-1549462980-6a03f32c1857?w=800&q=80"),
            Product(name="Cupcake Gift Box", description="12 assorted gourmet cupcakes", price=600.0, category="Gifts", is_eggless=True, flavor="Multiple", is_gift=True, weight="600gm", image_url="https://images.unsplash.com/photo-1426869884541-df7117556757?w=800&q=80"),
            Product(name="Chocolate Truffle Gift Box", description="Luxury chocolate truffles assortment", price=800.0, category="Gifts", is_eggless=True, flavor="Chocolate", is_gift=True, weight="500gm", image_url="https://images.unsplash.com/photo-1571115177098-24ec42ed204d?w=800&q=80"),
            Product(name="Cookie Jar Collection", description="Assorted premium cookies in decorative jar", price=450.0, category="Gifts", is_eggless=True, flavor="Multiple", is_gift=True, weight="400gm", image_url="https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=800&q=80"),
            Product(name="Mini Cake Sampler", description="4 mini cakes in different flavors", price=700.0, category="Gifts", is_eggless=True, flavor="Multiple", is_gift=True, weight="800gm", image_url="https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800&q=80"),
            Product(name="Festive Sweet Box", description="Traditional and modern sweets combo", price=900.0, category="Gifts", is_eggless=True, flavor="Multiple", is_gift=True, weight="1kg", image_url="https://images.unsplash.com/photo-1582231246107-3a1314389947?w=800&q=80"),
            Product(name="Premium Dessert Platter", description="Elegant dessert platter for parties", price=1200.0, category="Gifts", is_eggless=True, flavor="Multiple", is_gift=True, weight="1.2kg", image_url="https://images.unsplash.com/photo-1551024601-bec78aea704b?w=800&q=80"),
        ]
        db.session.add_all(sample_products)
        db.session.commit()

create_tables()

@app.route('/')
def index():
    featured_products = Product.query.all() # Show ALL products as requested
    return render_template('index.html', featured_products=featured_products)

@app.route('/menu')
def menu():
    products = Product.query.all()
    return render_template('menu.html', products=products)

@app.route('/favorites')
def favorites():
    return render_template('favorites.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')
        
        new_contact = Contact(name=name, email=email, phone=phone, message=message)
        db.session.add(new_contact)
        db.session.commit()
        flash('Message sent successfully! We will contact you shortly.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')

@app.route('/product/<int:product_id>')
def product_details(product_id):
    product = Product.query.get_or_404(product_id)
    # Generate Fake Reviews for the Product
    reviews = [
        {"user": "Anjali S.", "rating": 5, "comment": f"The {product.name} was absolutely delicious! Highly recommended."},
        {"user": "Rahul K.", "rating": 5, "comment": "Perfect sweetness and very fresh. Will definitely order again."},
        {"user": "Priya M.", "rating": 4, "comment": "Great packaging and timely delivery. The taste was amazing."}
    ]
    return render_template('product_details.html', product=product, reviews=reviews)

@app.route('/order/<int:product_id>', methods=['GET', 'POST'])
def order(product_id):
    product = Product.query.get_or_404(product_id)
    if request.method == 'POST':
        # Get detailed customer address
        customer_name = request.form.get('customer_name')
        father_name = request.form.get('father_name')
        door_no = request.form.get('door_no')
        street = request.form.get('street')
        post = request.form.get('post')
        taluk = request.form.get('taluk')
        district = request.form.get('district')
        pincode = request.form.get('pincode')
        phone = request.form.get('phone')
        phone2 = request.form.get('phone2', '')
        
        # Format complete address
        address = f"{customer_name}, {father_name}, {door_no}, {street}, {post}, {taluk}, {district} - {pincode}"
        payment_method = request.form.get('payment_method')
        quantity = int(request.form.get('quantity', 1))
        weight = request.form.get('weight', '500g')
        
        # Calculate Logic
        multiplier = 1
        if weight == '1kg':
            multiplier = 2
        elif weight == '2kg':
            multiplier = 4
            
        total_price = product.price * multiplier * quantity
        items_summary = f"{product.name} ({weight}) x {quantity}"
        
        new_order = Order(
            customer_name=customer_name,
            phone=phone,
            address=address,
            items=items_summary,
            total_price=total_price,
            payment_method=payment_method
        )
        db.session.add(new_order)
        db.session.commit()
        flash(f'Order placed successfully! Total: ₹{total_price}', 'success')
        
        # WhatsApp Notification Logic
        import urllib.parse
        message = f"*New Order #{new_order.id}*\n" \
                  f"Image: {product.image_url}\n" \
                  f"Item: {product.name}\n" \
                  f"Weight: {weight}\n" \
                  f"Qty: {quantity}\n" \
                  f"Total: ₹{total_price}\n\n" \
                  f"*Payment: {payment_method}*\n" \
                  f"*Customer Details:*\n" \
                  f"Name: {customer_name}\n" \
                  f"Father Name: {father_name}\n" \
                  f"Door No: {door_no}\n" \
                  f"Street: {street}\n" \
                  f"Post: {post}\n" \
                  f"Taluk: {taluk}\n" \
                  f"District: {district}\n" \
                  f"Pincode: {pincode}\n" \
                  f"Phone 1: {phone}" + (f"\nPhone 2: {phone2}" if phone2 else "")
        
        encoded_message = urllib.parse.quote(message)
        whatsapp_url = f"https://wa.me/917305370248?text={encoded_message}"
        
        return redirect(whatsapp_url)
        
    return render_template('order.html', product=product)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
