# Y7Saver Backend API v2.0

🚀 Асинхронный бэкенд на **Quart** для загрузки видео с YouTube, VK и других платформ.

## ✨ Новое в v2.0:
- ✅ **Quart** (асинхронный Flask) - быстрее и эффективнее
- ✅ Исправлена ошибка YouTube "Sign in to confirm you're not a bot"
- ✅ Только качества: **1080p, 720p, 480p** + Audio MP3
- ✅ Улучшенная обработка ошибок

## 🚀 Быстрый деплой

### Вариант 1: Render.com (Рекомендуется)

1. Зарегистрируйтесь на [Render.com](https://render.com)
2. Нажмите "New +" → "Web Service"
3. Подключите GitHub репозиторий или загрузите файлы
4. Настройки:
   - **Name**: y7saver-api
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `hypercorn app:app --bind 0.0.0.0:$PORT`
   - **Plan**: Free
5. Нажмите "Create Web Service"
6. Скопируйте URL вашего API (например: `https://y7saver-api.onrender.com`)

### Вариант 2: Railway.app

1. Зарегистрируйтесь на [Railway.app](https://railway.app)
2. Нажмите "New Project" → "Deploy from GitHub repo"
3. Выберите репозиторий
4. Railway автоматически определит Python проект
5. Скопируйте URL вашего API

### Вариант 3: PythonAnywhere

1. Зарегистрируйтесь на [PythonAnywhere.com](https://www.pythonanywhere.com)
2. Перейдите в "Web" → "Add a new web app"
3. Выберите Flask и Python 3.10
4. Загрузите файлы проекта
5. Установите зависимости: `pip install -r requirements.txt`
6. Перезапустите приложение

## 📡 API Endpoints

### GET `/`
Проверка работоспособности API

**Response:**
```json
{
  "status": "ok",
  "message": "Y7Saver API is running"
}
```

### POST `/api/info`
Получить информацию о видео

**Request:**
```json
{
  "url": "https://www.youtube.com/watch?v=..."
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "title": "Video Title",
    "author": "Channel Name",
    "duration": 245,
    "thumbnail": "https://...",
    "formats": [
      {
        "quality": "1080p",
        "format": "MP4",
        "size": "~150 MB",
        "type": "video"
      }
    ]
  }
}
```

### POST `/api/download`
Получить прямую ссылку на скачивание

**Request:**
```json
{
  "url": "https://www.youtube.com/watch?v=...",
  "quality": "720p",
  "type": "video"
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "url": "https://direct-download-url...",
    "title": "Video Title",
    "filename": "video.mp4"
  }
}
```

## 🔧 Локальное тестирование

```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск асинхронного сервера
python app.py

# Или через hypercorn
hypercorn app:app --bind 0.0.0.0:5000
```

API будет доступен на `http://localhost:5000`

### Тестирование API:

```bash
# Проверка работы
curl http://localhost:5000/

# Получение информации о видео
curl -X POST http://localhost:5000/api/info \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

## 🌐 Поддерживаемые платформы

- YouTube
- VK (ВКонтакте)
- Instagram
- TikTok
- Twitter/X
- Facebook
- И многие другие (все, что поддерживает yt-dlp)

## ⚠️ Важно

- Бесплатный план Render.com усыпляет приложение после 15 минут неактивности
- Первый запрос может занять 30-60 секунд (пробуждение)
- Лимит: 750 часов в месяц на бесплатном плане

## 📝 Обновление фронтенда

После деплоя обновите URL API в вашем HTML файле:

```javascript
const API_URL = 'https://your-api-url.onrender.com';
```

