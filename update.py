html = '''<!DOCTYPE html>
<html lang='en'>
<head>
    <meta charset='UTF-8'>
    <title>Aether Enterprise | Madeira IBC & Institutional Gateway</title>
    <style>
        :root { --bg: #090a0f; --card: #131722; --accent: #2962ff; --text: #d1d4dc; --border: #2a2e39; --green: #089981; --red: #f23645; }
        body { background: var(--bg); color: var(--text); font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; margin: 0; padding: 20px; }
        header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 15px; margin-bottom: 20px; }
        h1 { margin: 0; font-size: 20px; color: #fff; letter-spacing: 0.5px; }
        .badge { background: rgba(41,98,255,0.15); color: var(--accent); padding: 4px 10px; border-radius: 4px; font-size: 12px; font-weight: 600; }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        .card { background: var(--card); border: 1px solid var(--border); border-radius: 8px; padding: 20px; }
        h2 { font-size: 15px; margin-top: 0; color: #fff; border-bottom: 1px solid var(--border); padding-bottom: 10px; }
        .metric { display: flex; justify-content: space-between; margin: 12px 0; font-size: 14px; }
        .metric span:last-child { font-weight: 600; color: #fff; }
        .btn { background: var(--accent); color: #fff; border: none; padding: 10px 15px; border-radius: 4px; cursor: pointer; font-weight: 600; width: 100%; margin-top: 10px; }
        .btn:hover { opacity: 0.9; }
    </style>
</head>
<body>
    <header>
        <h1>AETHER ENTERPRISE <span style='font-weight: 300; opacity: 0.7;'>// Madeira IBC & Crypto Terminal</span></h1>
        <div class='badge'>SYSTEM ACTIVE : SECURE GATEWAY</div>
    </header>
    <div class='grid'>
        <div class='card'>
            <h2>Madeira Corporate Structure (IBC Gateway)</h2>
            <div class='metric'><span>Legal Entity</span><span>Aether Capital LDA (Funchal)</span></div>
            <div class='metric'><span>Tax Status</span><span>5% Corporate Tax (MIBC License)</span></div>
            <div class='metric'><span>Jurisdiction</span><span>Portugal / European Union</span></div>
            <div class='metric'><span>Bridge Node</span><span>Arkhangelsk Autonomous Core</span></div>
            <button class='btn' onclick='alert(\"Compliance audit verified. Structure active.\")'>Verify Legal Structure</button>
        </div>
        <div class='card'>
            <h2>Institutional Trading Terminal</h2>
            <div class='metric'><span>Asset Pair</span><span>BTC/USDT (Perpetual)</span></div>
            <div class='metric'><span>Live Price</span><span id='price'>96,420.50 USD</span></div>
            <div class='metric'><span>Algorithm Status</span><span>Autonomous Arbitrage & Risk Shield</span></div>
            <div class='metric'><span>Latency</span><span>14 ms</span></div>
            <button class='btn' onclick='alert(\"Execution engine online. Zero-capital arbitrage active.\")'>Deploy Strategy</button>
        </div>
    </div>
    <script>
        setInterval(() => {
            let p = 96000 + Math.random() * 500;
            document.getElementById('price').innerText = p.toFixed(2) + ' USD';
        }, 1500);
    </script>
</body>
</html>
'''
with open(r'C:\Aether\business.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Done')
