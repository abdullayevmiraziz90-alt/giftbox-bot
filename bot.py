<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>GIFTBOXTASHKENT — Магазин Stars, Premium и NFT</title>
    <style>
        :root {
            --bg-color: #0b1120;
            --card-bg: #1e293b;
            --card-border: rgba(56, 189, 248, 0.15);
            --text-color: #f8fafc;
            --hint-color: #94a3b8;
            --accent-color: #38bdf8;
            --accent-hover: #0ea5e9;
            --success-color: #22c55e;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            -webkit-tap-highlight-color: transparent;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-color);
            padding: 16px;
            padding-bottom: 50px;
            min-height: 100vh;
        }

        /* Шапка магазина */
        .header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 20px;
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            padding: 16px 18px;
            border-radius: 18px;
            border: 1px solid rgba(56, 189, 248, 0.3);
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
        }

        .brand-title {
            font-size: 18px;
            font-weight: 800;
            letter-spacing: 0.6px;
            color: var(--accent-color);
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .user-greeting {
            font-size: 13px;
            color: var(--hint-color);
            margin-top: 4px;
        }

        .header-badge {
            font-size: 28px;
            background: rgba(56, 189, 248, 0.12);
            width: 46px;
            height: 46px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 14px;
        }

        /* Навигационные вкладки */
        .tabs {
            display: flex;
            gap: 8px;
            margin-bottom: 20px;
            background: var(--card-bg);
            padding: 6px;
            border-radius: 14px;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }

        .tab-btn {
            flex: 1;
            padding: 11px 8px;
            border: none;
            border-radius: 10px;
            background: transparent;
            color: var(--hint-color);
            font-weight: 700;
            font-size: 14px;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .tab-btn.active {
            background: var(--accent-color);
            color: #0b1120;
            box-shadow: 0 4px 12px rgba(56, 189, 248, 0.3);
        }

        /* Сетки товаров */
        .section {
            display: none;
        }

        .section.active {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
            animation: fadeIn 0.25s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(6px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .card {
            background: var(--card-bg);
            border-radius: 18px;
            padding: 16px 14px;
            text-align: center;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            border: 1px solid var(--card-border);
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        }

        .card-icon {
            font-size: 36px;
            margin-bottom: 8px;
        }

        .card-title {
            font-size: 15px;
            font-weight: 700;
            margin-bottom: 4px;
            color: #ffffff;
        }

        .card-sub {
            font-size: 11px;
            color: var(--hint-color);
            margin-bottom: 8px;
        }

        .card-price {
            font-size: 14px;
            color: var(--accent-color);
            font-weight: 800;
            margin-bottom: 12px;
        }

        .buy-btn {
            background: var(--accent-color);
            color: #0b1120;
            border: none;
            padding: 10px 12px;
            border-radius: 11px;
            font-weight: 700;
            font-size: 13px;
            cursor: pointer;
            width: 100%;
            transition: transform 0.1s ease, background 0.2s ease;
        }

        .buy-btn:active {
            transform: scale(0.96);
            background: var(--accent-hover);
        }

        /* Список Premium на всю ширину */
        .section.premium-list.active {
            grid-template-columns: 1fr;
        }

        .premium-card {
            flex-direction: row;
            align-items: center;
            text-align: left;
            padding: 16px;
        }

        .premium-card .card-icon {
            margin-bottom: 0;
            margin-right: 14px;
            font-size: 34px;
        }

        .premium-info {
            flex: 1;
        }

        .premium-card .card-price {
            margin-bottom: 0;
        }

        .premium-card .buy-btn {
            width: auto;
            padding: 11px 20px;
        }

        /* Модальное окно оплаты на карту */
        .modal-overlay {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(2, 6, 23, 0.85);
            backdrop-filter: blur(4px);
            z-index: 9999;
            align-items: flex-end;
            justify-content: center;
        }

        .modal-overlay.open {
            display: flex;
        }

        .modal-box {
            background: #1e293b;
            width: 100%;
            max-width: 480px;
            border-radius: 24px 24px 0 0;
            padding: 22px 20px 28px;
            border-top: 2px solid var(--accent-color);
            box-shadow: 0 -10px 30px rgba(0, 0, 0, 0.5);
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

        .modal-header h3 {
            font-size: 18px;
            font-weight: 800;
            color: #ffffff;
        }

        .close-btn {
            background: rgba(255, 255, 255, 0.1);
            border: none;
            color: #ffffff;
            width: 34px;
            height: 34px;
            border-radius: 50%;
            font-size: 16px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .modal-note {
            font-size: 13px;
            color: var(--hint-color);
            line-height: 1.45;
        }

        .card-box {
            background: #0f172a;
            padding: 16px;
            border-radius: 14px;
            margin: 14px 0;
            border: 1px dashed var(--accent-color);
        }

        .price-row {
            font-size: 13px;
            color: var(--hint-color);
        }

        .price-row b {
            color: var(--accent-color);
            font-size: 16px;
        }

        .card-number-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 10px;
            padding-top: 10px;
            border-top: 1px solid rgba(255, 255, 255, 0.08);
        }

        .card-num {
            font-size: 17px;
            font-weight: 800;
            letter-spacing: 1px;
            color: #ffffff;
        }

        .copy-btn {
            background: var(--accent-color);
            color: #0b1120;
            border: none;
            padding: 7px 12px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 700;
            cursor: pointer;
        }

        .card-holder {
            font-size: 12px;
            color: var(--hint-color);
            margin-top: 8px;
        }

        .input-group {
            margin-bottom: 16px;
        }

        .input-group label {
            display: block;
            font-size: 12px;
            color: var(--hint-color);
            margin-bottom: 6px;
            font-weight: 600;
        }

        .input-group input {
            width: 100%;
            padding: 13px 14px;
            border-radius: 12px;
            border: 1px solid rgba(56, 189, 248, 0.3);
            background: #0f172a;
            color: #ffffff;
            font-size: 15px;
            outline: none;
        }

        .input-group input:focus {
            border-color: var(--accent-color);
        }

        .confirm-pay-btn {
            width: 100%;
            padding: 15px;
            background: var(--success-color);
            color: #ffffff;
            border: none;
            border-radius: 14px;
            font-size: 16px;
            font-weight: 800;
            cursor: pointer;
            box-shadow: 0 6px 18px rgba(34, 197, 94, 0.35);
        }

        .confirm-pay-btn:active {
            transform: scale(0.98);
        }
    </style>
</head>
<body>

    <div class="header">
        <div>
            <div class="brand-title">🎁 GIFTBOXTASHKENT</div>
            <div class="user-greeting" id="user-name">Добро пожаловать в магазин!</div>
        </div>
        <div class="header-badge">💎</div>
    </div>

    <div class="tabs">
        <button class="tab-btn active" onclick="switchTab('stars', this)">⭐ Stars</button>
        <button class="tab-btn" onclick="switchTab('premium', this)">🚀 Premium</button>
        <button class="tab-btn" onclick="switchTab('nft', this)">🖼 NFT</button>
    </div>

    <!-- Раздел: Telegram Stars (от 50 до 10 000) -->
    <div id="stars" class="section active">
        <div class="card">
            <div class="card-icon">⭐</div>
            <div class="card-title">50 Stars</div>
            <div class="card-sub">Моментальное зачисление</div>
            <div class="card-price">13 500 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('50 Stars', 13500, 'stars', 50)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🌟</div>
            <div class="card-title">100 Stars</div>
            <div class="card-sub">Популярный выбор</div>
            <div class="card-price">26 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('100 Stars', 26000, 'stars', 100)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">✨</div>
            <div class="card-title">250 Stars</div>
            <div class="card-sub">Выгодный пакет</div>
            <div class="card-price">64 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('250 Stars', 64000, 'stars', 250)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💫</div>
            <div class="card-title">500 Stars</div>
            <div class="card-sub">Для подарков и реакций</div>
            <div class="card-price">125 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('500 Stars', 125000, 'stars', 500)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🌠</div>
            <div class="card-title">1 000 Stars</div>
            <div class="card-sub">Оптимальный запас</div>
            <div class="card-price">245 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('1000 Stars', 245000, 'stars', 1000)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🔥</div>
            <div class="card-title">2 500 Stars</div>
            <div class="card-sub">Для коллекционеров</div>
            <div class="card-price">600 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('2500 Stars', 600000, 'stars', 2500)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💎</div>
            <div class="card-title">5 000 Stars</div>
            <div class="card-sub">VIP пакет</div>
            <div class="card-price">1 180 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('5000 Stars', 1180000, 'stars', 5000)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">👑</div>
            <div class="card-title">10 000 Stars</div>
            <div class="card-sub">Максимальный пакет</div>
            <div class="card-price">2 320 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('10000 Stars', 2320000, 'stars', 10000)">Купить</button>
        </div>
    </div>

    <!-- Раздел: Telegram Premium -->
    <div id="premium" class="section premium-list">
        <div class="card premium-card">
            <div class="card-icon">⚡</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 1 мес.</div>
                <div class="card-sub">Быстрая активация по @username</div>
                <div class="card-price">45 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 1 мес.', 45000, 'premium', 1)">Купить</button>
        </div>
        <div class="card premium-card">
            <div class="card-icon">🟣</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 3 мес.</div>
                <div class="card-sub">Подписка на 3 месяца</div>
                <div class="card-price">165 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 3 мес.', 165000, 'premium', 3)">Купить</button>
        </div>
        <div class="card premium-card">
            <div class="card-icon">🔮</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 6 мес.</div>
                <div class="card-sub">Выгодная подписка на полгода</div>
                <div class="card-price">240 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 6 мес.', 240000, 'premium', 6)">Купить</button>
        </div>
        <div class="card premium-card">
            <div class="card-icon">👑</div>
            <div class="premium-info">
                <div class="card-title">Telegram Premium — 12 мес.</div>
                <div class="card-sub">Максимальная выгода на год</div>
                <div class="card-price">420 000 сум</div>
            </div>
            <button class="buy-btn" onclick="openPaymentModal('Premium 12 мес.', 420000, 'premium', 12)">Купить</button>
        </div>
    </div>

    <!-- Раздел: NFT Подарки -->
    <div id="nft" class="section">
        <div class="card">
            <div class="card-icon">🐸</div>
            <div class="card-title">Plush Pepe</div>
            <div class="card-sub">Редкий коллекционный NFT</div>
            <div class="card-price">1 800 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Plush Pepe', 1800000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🧢</div>
            <div class="card-title">Durov's Cap</div>
            <div class="card-sub">Лимитированный выпуск</div>
            <div class="card-price">4 500 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Durov Cap', 4500000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💎</div>
            <div class="card-title">TON Diamond</div>
            <div class="card-sub">Бриллиант экосистемы TON</div>
            <div class="card-price">1 200 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT TON Diamond', 1200000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🚀</div>
            <div class="card-title">Stellar Rocket</div>
            <div class="card-sub">Анимированный подарок</div>
            <div class="card-price">650 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Stellar Rocket', 650000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🍑</div>
            <div class="card-title">Precious Peach</div>
            <div class="card-sub">Редкий NFT подарок</div>
            <div class="card-price">950 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Precious Peach', 950000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">💰</div>
            <div class="card-title">Loot Bag</div>
            <div class="card-sub">Эксклюзивная коллекция</div>
            <div class="card-price">1 450 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Loot Bag', 1450000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🔮</div>
            <div class="card-title">Astral Shard</div>
            <div class="card-sub">Магический кристалл</div>
            <div class="card-price">820 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Astral Shard', 820000, 'nft', 1)">Купить</button>
        </div>
        <div class="card">
            <div class="card-icon">🐈‍⬛</div>
            <div class="card-title">Scared Cat</div>
            <div class="card-sub">Коллекционный питомец</div>
            <div class="card-price">540 000 сум</div>
            <button class="buy-btn" onclick="openPaymentModal('NFT Scared Cat', 540000, 'nft', 1)">Купить</button>
        </div>
    </div>

    <!-- Модальное окно оплаты на карту -->
    <div id="paymentModal" class="modal-overlay" onclick="handleOverlayClick(event)">
        <div class="modal-box">
            <div class="modal-header">
                <h3 id="modal-item-title">Оплата товара</h3>
                <button class="close-btn" onclick="closePaymentModal()">✕</button>
            </div>

            <p class="modal-note">
                Переведите <b>точную сумму</b> на карту ниже. После перевода нажмите <b>«Я оплатил(а)»</b> и отправьте чек в бот для автоматического зачисления.
            </p>

            <div class="card-box">
                <div class="price-row">Сумма к переводу: <b id="modal-price">0 сум</b></div>
                <div class="card-number-row">
                    <span class="card-num" id="cardNumber">5614 6818 5891 3167</span>
                    <button class="copy-btn" id="copyBtn" onclick="copyCard()">Копировать</button>
                </div>
                <div class="card-holder">Карта: Uzcard / Humo (GIFTBOXTASHKENT)</div>
            </div>

            <div class="input-group">
                <label>Ваш @username в Telegram (куда зачислить):</label>
                <input type="text" id="targetUsername" placeholder="@username">
            </div>

            <button class="confirm-pay-btn" onclick="confirmPayment()">✅ Я оплатил(а)</button>
        </div>
    </div>

    <script>
        var currentOrder = {};
        var tg = (window.Telegram && window.Telegram.WebApp) ? window.Telegram.WebApp : null;

        if (tg) {
            try {
                tg.expand();
                if (tg.initDataUnsafe && tg.initDataUnsafe.user) {
                    var user = tg.initDataUnsafe.user;
                    document.getElementById('user-name').innerText = 'Привет, ' + user.first_name + '!';
                    if (user.username) {
                        document.getElementById('targetUsername').value = '@' + user.username;
                    }
                }
            } catch (e) {}
        }

        function switchTab(tabId, btnElement) {
            var sections = document.querySelectorAll('.section');
            for (var i = 0; i < sections.length; i++) {
                sections[i].classList.remove('active');
            }
            var buttons = document.querySelectorAll('.tab-btn');
            for (var j = 0; j < buttons.length; j++) {
                buttons[j].classList.remove('active');
            }
            document.getElementById(tabId).classList.add('active');
            btnElement.classList.add('active');
        }

        function openPaymentModal(title, priceNum, type, amount) {
            var uniquePrice = priceNum + Math.floor(Math.random() * 99) + 1;
            currentOrder = {
                title: title,
                price: uniquePrice,
                type: type,
                amount: amount
            };
            document.getElementById('modal-item-title').innerText = title;
            document.getElementById('modal-price').innerText = uniquePrice.toLocaleString('ru-RU') + ' сум';
            document.getElementById('copyBtn').innerText = 'Копировать';
            document.getElementById('paymentModal').classList.add('open');
        }

        function closePaymentModal() {
            document.getElementById('paymentModal').classList.remove('open');
        }

        function handleOverlayClick(event) {
            if (event.target.id === 'paymentModal') {
                closePaymentModal();
            }
        }

        function copyCard() {
            var rawNum = document.getElementById('cardNumber').innerText.replace(/\s/g, '');
            if (navigator.clipboard && navigator.clipboard.writeText) {
                navigator.clipboard.writeText(rawNum);
            } else {
                var tempInput = document.createElement('input');
                tempInput.value = rawNum;
                document.body.appendChild(tempInput);
                tempInput.select();
                document.execCommand('copy');
                document.body.removeChild(tempInput);
            }
            document.getElementById('copyBtn').innerText = 'Скопировано ✓';
        }

        function confirmPayment() {
            var username = document.getElementById('targetUsername').value.trim();
            if (!username || username.charAt(0) !== '@') {
                alert('Пожалуйста, введите корректный @username (должен начинаться с @)');
                return;
            }
            currentOrder.username = username;

            if (tg && typeof tg.sendData === 'function') {
                try {
                    tg.sendData(JSON.stringify(currentOrder));
                } catch (err) {
                    alert('Заказ оформлен! Отправьте скриншот чека в бот @Giftboxtashkent_bot');
                    closePaymentModal();
                }
            } else {
                alert('Заявка принята! Отправьте скриншот чека на сумму ' + currentOrder.price + ' сум в бот @Giftboxtashkent_bot');
                closePaymentModal();
            }
        }
    </script>
</body>
</html>
