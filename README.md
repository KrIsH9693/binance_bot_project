# Binance Futures Order Bot

A simple **command-line trading bot** for **Binance USDT-M Futures**.  
It supports different order types like Market, Limit, and advanced strategies (OCO, TWAP, Grid).  
Built for learning and demonstration purposes.

---

## 📂 Project Structure'
```
binance_bot_project/
│
├── api.env                 # Your Binance API keys
├── src/
│   ├── market_orders.py     # Market orders
│   ├── limit_orders.py      # Limit orders
│   └── advanced/            # Advanced strategies
│       ├── oco.py
│       ├── grid.py
│       └── twap.py
│
├── logs/                    # Log files
├── README.md                # Documentation
└── requirements.txt         # Dependencies
```

---

## ⚙️ Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Linux/Mac
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

If `requirements.txt` is missing, install manually:
```bash
pip install python-binance pandas python-dotenv requests
```

### 3. Add API Keys
Create `api.env` file in the project root:
```
BINANCE_API_KEY=yTsY4P8EpHQU5ysE1XNSGOCKTHOV8NFYShrm6miQmDBTabdPGUry7TcSxvQmEVSF
BINANCE_SECRET_KEY=wmQPZRQkvQVLqPSw7YqFCTtbmVMYLi1myPKInKEMcgclcHWJnf3uud4ZOWONBgx8
```

⚠️ Use **Testnet keys** for safe testing:  
👉 https://testnet.binancefuture.com

---

## 🚀 Usage

Go to the `src` folder before running commands.

### Market Order
```bash
python market_orders.py BTCUSDT BUY 0.01
```

### Limit Order
```bash
python limit_orders.py BTCUSDT BUY 0.01 27000
```

### Advanced Orders
```bash
python advanced/oco.py BTCUSDT 0.01 28000 26000
python advanced/twap.py BTCUSDT BUY 0.1 10
python advanced/grid.py BTCUSDT 0.01 25000 28000 10
```

---

## 📝 Logs
All actions are logged in the `logs/` folder.  

---

## 📚 Resources
- [Binance Futures API Docs](https://binance-docs.github.io/apidocs/futures/en/)

---

## ⚠️ Disclaimer
This bot interacts with the **Binance Futures API**.  
- Real keys = real trades (funds at risk).  
- Use **Testnet** for practice.  
- Author is not responsible for financial losses.

---
