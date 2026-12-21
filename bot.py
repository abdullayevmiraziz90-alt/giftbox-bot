<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>GIFTBOXTASHKENT — Stars, Premium & NFT</title>
    <script src="https://telegram.org"></script>
    <style>
        :root {
            --bg-color: var(--tg-theme-bg-color, #0f172a);
            --text-color: var(--tg-theme-text-color, #ffffff);
            --hint-color: var(--tg-theme-hint-color, #94a3b8);
            --button-color: var(--tg-theme-button-color, #38bdf8);
            --button-text: var(--tg-theme-button-text-color, #0f172a);
            --secondary-bg: var(--tg-theme-secondary-bg-color, #1e293b);
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-color);
            padding: 16px;
            padding-bottom: 40px;
        }

        .header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 18px;
            background: linear-gradient(135deg, #1e293b, #0f172a);
            padding: 16px;
            border-radius: 16px;
            border: 1px solid rgba(56, 189, 248, 0.25);
        }

        .brand-title {
            font-size: 18px;
            font-weight: 800;
            letter-spacing: 0.5px;
            color: #38bdf8;
        }

        .user-greeting {
            font-size: 13px;
            color: var(--hint-color);
            margin-top: 3px;
        }

        .tabs {
            display: flex;
            gap: 8px;
            margin-bottom: 18px;
            background: var(--secondary-bg);
            padding: 6px;
            border-radius: 12px;
        }

        .tab-btn {
            flex: 1;
            padding: 10px;
            border: none;
            border-radius: 8px;
            background: transparent;
            color: var(--hint-color);
            font-weight: 700;
            font-size: 14px;
            cursor: pointer;
            transition: 0.2s;
        }

        .tab-btn.active {
            background: #38bdf8;
            color: #0f172a;
        }

        .section {
            display: none;
        }

        .section.active {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
        }

        .card {
            background: var(--secondary-bg);
            border-radius: 16px;
            padding: 14px;
            text-align: center;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            border: 1px solid rgba(255, 255, 255, 0.06);
        }

        .card-icon {
            font-size: 32px;
            margin-bottom: 6px;
        }

        .card-title {
            font-size: 14px;
            font-weight: 700;
            margin-bottom: 4px;
        }

        .card-price {
            font-size: 13px;
            color: #38bdf8;
            font-weight: 700;
            margin-bottom: 10px;
        }

        .buy-btn {
            background: #38bdf8;
            color: #0f172a;
            border: none;
            padding: 9px;
            border-radius: 10px;
            font-weight: 700;
            font-size: 13px;
            cursor: pointer;
            width: 100%;
        }

        .buy-btn:active {
            opacity: 0.85;
        }

        .section.premium-list.active {
            grid-template-columns: 1fr;
        }

        .premium-card {
            flex-direction: row;
            align-items: center;
            text-align: left;
            padding: 14px 16px;
        }

        .premium-card .card-icon {
            margin-bottom: 0;
            margin-right: 14px;
        }

        .premium-info {
            flex: 1;
        }

        .premium-card .buy-btn {
            width: auto;
            padding: 10px 18px;
        }

        .modal-overlay {
            display: none;
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background: rgba(0, 0, 0, 0.8);
            z-index: 1000;
            align-items: flex-end;
            justify-content: center;
        }

        .modal-overlay.open {
            display: flex;
        }

        .modal-box {
            background: var(--secondary-bg);
            width: 100%;
            max-width: 480px;
            border-radius: 22px 22px 0 0;
            padding: 20px;
            animation: slideUp 0.25s ease-out;
        }

        @keyframes slideUp {
            from { transform: translateY(100%); }
            to { transform: translateY(0); }
        }

        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
        }

        .close-btn {
            background: rgba(255,255,255,0.1);
            border: none;
            color: #fff;
            width: 32px;
            height: 32px;
            border-radius: 50%;
            font-size: 16px;
            cursor: pointer;
        }

        .card-box {
            background: #0f172a;
            padding: 14px;
            border-radius: 12px;
            margin: 12px 0;
            border: 1px dashed #38bdf8;
        }

        .card-number-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 8px;
        }

        .card-num {
            font-size: 17px;
            font-weight: 700;
            letter-spacing: 1px;
            color: #ffffff;
        }

        .copy-btn {
            background: #38bdf8;
            color: #0f172a;
            border: none;
            padding: 6px 12px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 700;
            cursor: pointer;
        }

        .input-group {
            margin-bottom: 14px;
        }

        .input-group label {
            display: block;
            font-size: 12px;
            color: var(--hint-color);
            margin-bottom: 6px;
        }

        .input-group input {
            width: 100%;
            padding: 12px;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.15);
            background: #0f172a;
            color: #fff;
            font-size: 14px;
        }

        .confirm-pay-btn {
            width: 100%;
            padding: 14px;
            background: #22c55e;
            color: #ffffff;
            border: none;
            border-radius: 12px;
            font-size: 15px;
            font-weight: 700;
            cursor: pointer;
        }
    </style>
</head>
<body>

    <div class="header">
        <div>
            <div class="brand-title">🎁 GIFTBOXTASHKENT</div>
            <div class="user-greeting" id="user-name">Добро пожаловать в магазин!</div>
        </div>
        <div style="font-size: 28px;">💎</div>
    </div>

    <div class="tabs">
        <button class="tab-btn active" onclick="switchTab('stars', this)">⭐ Stars</button>
        <button class="tab-btn" onclick="switchTab('premium', this)">🚀 Premium</button>
        <button class="tab-btn" onclick="switchTab('nft', this)">🖼 NFT</button>
    </div>

    <!-- Stars (от 50 до 10 000) -->
    <div id="stars" class="section active">
        <div class="card">
            <div class="card-icon">⭐</div>
            <div class="card-title">50 Stars</div>
            <div class="card-price">13 500 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('50 Stars', 13500, 'stars', 50)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🌟</div>
            <div class="card-title">100 Stars</div>
            <div class="card-price">26 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('100 Stars', 26000, 'stars', 100)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">✨</div>
            <div class="card-title">250 Stars</div>
            <div class="card-price">64 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('250 Stars', 64000, 'stars', 250)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💫</div>
            <div class="card-title">500 Stars</div>
            <div class="card-price">125 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('500 Stars', 125000, 'stars', 500)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🌠</div>
            <div class="card-title">1 000 Stars</div>
            <div class="card-price">245 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('1000 Stars', 245000, 'stars', 1000)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🔥</div>
            <div class="card-title">2 500 Stars</div>
            <div class="card-price">600 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('2500 Stars', 600000, 'stars', 2500)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💎</div>
            <div class="card-title">5 000 Stars</div>
            <div class="card-price">1 180 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('5000 Stars', 1180000, 'stars', 5000)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">👑</div>
            <div class="card-title">10 000 Stars</div>
            <div class="card-price">2 320 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('10000 Stars', 2320000, 'stars', 10000)">Купить</button>
        </div>
    </div>

    <!-- Premium (включая 1 месяц за 45 000 сум) -->
    <div id="premium" class="section premium-list">
        <div class="card premium-card">
            <div class="card-icon">⚡</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 1 мес.</div>
                <div class="card-price" style="margin-bottom:0;">45 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 1 мес.', 45000, 'premium', 1)">Купить</button>
        </div>
        <div class="card premium-card">
            <div class="card-icon">🟣</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 3 мес.</div>
                <div class="card-price" style="margin-bottom:0;">165 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 3 мес.', 165000, 'premium', 3)">Купить</button>
        </div>
        <div class="card premium-card">
            <div class="card-icon">🔮</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 6 мес.</div>
                <div class="card-price" style="margin-bottom:0;">240 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 6 мес.', 240000, 'premium', 6)">Купить</button>
        </div>
        <div class="card premium-card">
            <div class="card-icon">👑</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 12 мес.</div>
                <div class="card-price" style="margin-bottom:0;">420 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 12 мес.', 420000, 'premium', 12)">Купить</button>
        </div>
    </div>

    <!-- NFT (8 коллекционных подарков) -->
    <div id="nft" class="section">
        <div class="card">
            <div class="card-icon">🐸</div>
            <div class="card-title">Plush Pepe</div>
            <div class="card-price">1 800 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Plush Pepe', 1800000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🧢</div>
            <div class="card-title">Durov's Cap</div>
            <div class="card-price">4 500 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Durov Cap', 4500000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💎</div>
            <div class="card-title">TON Diamond</div>
            <div class="card-price">1 200 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT TON Diamond', 1200000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🚀</div>
            <div class="card-title">Stellar Rocket</div>
            <div class="card-price">650 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Stellar Rocket', 650000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🍑</div>
            <div class="card-title">Precious Peach</div>
            <div class="card-price">950 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Precious Peach', 950000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💰</div>
            <div class="card-title">Loot Bag</div>
            <div class="card-price">1 450 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Loot Bag', 1450000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🔮</div>
            <div class="card-title">Astral Shard</div>
            <div class="card-price">820 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Astral Shard', 820000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🐈‍⬛</div>
            <div class="card-title">Scared Cat</div>
            <div class="card-price">540 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Scared Cat', 540000, 'nft', 1)">Купить</button>
        </div>
    </div>

    <!-- Модальное окно оплаты на карту -->
    <div id="paymentModal" class="modal-overlay">
        <div class="modal-box">
            <div class="modal-header">
                <h3 id="modal-item-title">Оплата товара</h3>
                <button class="close-btn" onclick="closePaymentModal()">✕</button>
            </div>

            <p style="font-size: 13px; color: var(--hint-color);">
                Переведите <b>точную сумму</b> на карту ниже. После оплаты нажмите кнопку «Я оплатил(а)» и отправьте чек в бот.
            </p>

            <div class="card-box">
                <div style="font-size: 13px; color: var(--hint-color);">Сумма к переводу: <b id="modal-price" style="color:#38bdf8; font-size:15px;">0 сум</b></div>
                <div class="card-number-row">
                    <span class="card-num" id="cardNumber">4916 9903 3451 5746</span>
                    <button class="copy-btn" onclick="copyCard()">Копировать</button>
                </div>
                <div style="font-size: 12px; color: var(--hint-color); margin-top: 6px;">Карта: Uzcard / Humo (GIFTBOXTASHKENT)</div>
            </div>

            <div class="input-group">
                <label>Ваш @username в Telegram (куда зачислить):</label>
                <input type="text" id="targetUsername" placeholder="@username">
            </div>

            <button class="confirm-pay-btn" onclick="confirmPayment()">✅ Я оплатил(а)</button>
        </div>
    </div>

    <script>
        const tg = window.Telegram.WebApp;
        tg.expand();

        let currentOrder = {};

        if (tg.initDataUnsafe && tg.initDataUnsafe.user) {
            const user = tg.initDataUnsafe.user;
            document.getElementById('user-name').innerText = `Привет, ${user.first_name}!`;
            if (user.username) {
                document.getElementById('targetUsername').value = `@${user.username}`;
            }
        }

        function switchTab(tabId, btnElement) {
            document.querySelectorAll('.section').forEach(sec => sec.classList.remove('active'));
            document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
            document.getElementById(tabId).classList.add('active');
            btnElement.classList.add('active');
        }

        function openPaymentModal(title, priceNum, type, amount) {
            const uniquePrice = priceNum + Math.floor(Math.random() * 99) + 1;
            currentOrder = { title, price: uniquePrice, type, amount };
            
            document.getElementById('modal-item-title').innerText = title;
            document.getElementById('modal-price').innerText = `${uniquePrice.toLocaleString('ru-RU')} сум`;
            document.getElementById('paymentModal').classList.add('open');
        }

        function closePaymentModal() {
            document.getElementById('paymentModal').classList.remove('open');
        }

        function copyCard() {
            const cardText = document.getElementById('cardNumber').innerText.replace(/\s/g, '');
            navigator.clipboard.writeText(cardText);
            tg.showAlert('Номер карты скопирован!');
        }

        function confirmPayment() {
            const username = document.getElementById('targetUsername').value.trim();
            if (!username || !username.startsWith('@')) {
                tg.showAlert('Пожалуйста, введите корректный @username (начинается с @)');
                return;
            }
            currentOrder.username = username;
            tg.sendData(JSON.stringify(currentOrder));
        }
    </script>
</body>
</html>
