// Global Cart and Favorites Logic for Royal Cake Paradise

// Initialize from localStorage
let cart = JSON.parse(localStorage.getItem('cake_cart')) || [];
let favs = JSON.parse(localStorage.getItem('cake_favs')) || [];

function updateBadges() {
    const cartBadge = document.getElementById('cart-badge');
    const favBadge = document.getElementById('fav-badge');

    if (cartBadge) cartBadge.innerText = cart.length;
    if (favBadge) favBadge.innerText = favs.length;
}

function toggleCart() {
    const drawer = document.getElementById('cart-drawer');
    const overlay = document.getElementById('drawer-overlay');

    if (drawer && overlay) {
        drawer.classList.toggle('open');
        overlay.classList.toggle('active');
        if (drawer.classList.contains('open')) {
            renderCart();
        }
    }
}

function renderCart() {
    const container = document.getElementById('cart-items');
    const totalEl = document.getElementById('cart-total-amount');

    if (!container || !totalEl) return;

    if (cart.length === 0) {
        container.innerHTML = '<p style="text-align: center; color: #999; margin-top: 2rem;">Your cart is empty</p>';
        totalEl.innerText = '₹0.00';
        return;
    }

    container.innerHTML = '';
    let total = 0;
    cart.forEach((item, index) => {
        total += item.price * item.qty;
        container.innerHTML += `
            <div class="cart-item">
                <img src="${item.image}" alt="${item.name}">
                <div class="cart-item-info">
                    <h4>${item.name}</h4>
                    <p>₹${item.price} x ${item.qty} (${item.weight})</p>
                    <span class="remove-item" onclick="removeFromCart(${index})" style="color: #ff4757; cursor: pointer; font-size: 0.8rem;">Remove</span>
                </div>
            </div>
        `;
    });
    totalEl.innerText = '₹' + total.toFixed(2);
}

function removeFromCart(index) {
    cart.splice(index, 1);
    localStorage.setItem('cake_cart', JSON.stringify(cart));
    renderCart();
    updateBadges();
}

function quickAddToCart(event, id, name, image, price, weight) {
    if (event) {
        event.preventDefault();
        event.stopPropagation();
    }

    const existing = cart.find(item => item.id === id && item.weight === weight);
    if (existing) {
        existing.qty += 1;
    } else {
        cart.push({ id, name, image, price, weight, qty: 1 });
    }

    localStorage.setItem('cake_cart', JSON.stringify(cart));
    updateBadges();
    toggleCart();
}

function toggleFavorite(event, id, name, image, price) {
    if (event) {
        event.preventDefault();
        event.stopPropagation();
    }

    const btn = event ? event.currentTarget : null;
    const index = favs.findIndex(f => f.id === id);

    if (index > -1) {
        favs.splice(index, 1);
        if (btn) btn.classList.remove('active');
    } else {
        favs.push({ id, name, image, price });
        if (btn) {
            btn.classList.add('active');
            btn.style.transform = 'scale(1.3)';
            setTimeout(() => btn.style.transform = 'scale(1)', 200);
        }
    }

    localStorage.setItem('cake_favs', JSON.stringify(favs));
    updateBadges();

    // Dispatch event for components that might need to react (like favorites page)
    window.dispatchEvent(new CustomEvent('favUpdated'));
}

// WhatsApp Checkout
function checkoutOnWhatsApp() {
    if (cart.length === 0) return;
    let msg = "*New Order from Royal Cake Paradise*\n\n";
    let total = 0;
    cart.forEach((item, i) => {
        msg += `${i + 1}. *${item.name}* (${item.weight}) x ${item.qty} = \u20B9${item.price * item.qty}\n`;
        total += item.price * item.qty;
    });
    msg += `\n*Total Amount: \u20B9${total.toFixed(2)}*\n\nPlease confirm my order.`;
    window.open(`https://wa.me/917305370248?text=${encodeURIComponent(msg)}`, '_blank');
}

// Initial badge update
document.addEventListener('DOMContentLoaded', () => {
    updateBadges();

    // Add event listeners for cart drawer if buttons exist
    const cartBtn = document.getElementById('cart-btn');
    const closeCart = document.getElementById('close-cart');
    const overlay = document.getElementById('drawer-overlay');
    const checkoutBtn = document.getElementById('whatsapp-checkout');

    if (cartBtn) cartBtn.addEventListener('click', (e) => { e.preventDefault(); toggleCart(); });
    if (closeCart) closeCart.addEventListener('click', toggleCart);
    if (overlay) overlay.addEventListener('click', toggleCart);
    if (checkoutBtn) checkoutBtn.addEventListener('click', checkoutOnWhatsApp);
});
