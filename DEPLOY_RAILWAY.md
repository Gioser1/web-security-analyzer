# Deploy a Railway - Guía Rápida

## Pasos para Deploy:

### 1. Sube a GitHub
```powershell
cd web-security-analyzer
git init
git add .
git commit -m "Web Security Analyzer - Vulnerable Lab"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/web-security-analyzer
git push -u origin main
```

### 2. Deploy en Railway
1. Ve a https://railway.app
2. Click "Start New Project"
3. Selecciona "Deploy from GitHub repo"
4. Autoriza GitHub y selecciona tu repo
5. Railway **automáticamente detectará** que es Flask
6. Click "Deploy"

### 3. Espera 2-5 minutos
- Railway compila y despliega
- Te mostrará una URL pública (algo como `web-security-analyzer-prod.up.railway.app`)

### 4. Una vez tenga la URL:
Avísame la URL y ejecuto esto:

```powershell
cd attack_tools
python quick_attack.py  # Verá la URL pública vulnerable
```

O personalizamos el script:

```powershell
python -c "
import requests
url = 'https://tu-url.up.railway.app/vulnerable/xss-vulnerable?q=<script>alert(1)</script>'
print(f'Atacando: {url}')
response = requests.get(url)
print('Vulnerable!' if '<script>' in response.text else 'Seguro')
"
```

---

## ¿Qué pasa después?

1. ✅ Tu sitio estará público en internet
2. ✅ Ejecuto ataques contra TU servidor (100% legal)
3. ✅ Documentamos screenshots
4. ✅ Haces commit con "Attack Results" para portfolio

---

## Requisitos:
- ✅ Cuenta GitHub (gratuita)
- ✅ Cuenta Railway (gratuita, $5/mes crédito)
- ✅ Proyecto ya preparado (Procfile ✓)

**Cuando hayas deployado, dame la URL y continuamos.**
