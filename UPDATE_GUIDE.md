# 🔄 Инструкция по обновлению до v2.0

## Что изменилось:

1. ✅ **Flask → Quart** (асинхронный фреймворк)
2. ✅ **Gunicorn → Hypercorn** (ASGI сервер)
3. ✅ Исправлена ошибка YouTube "bot check"
4. ✅ Ограничены качества: 1080p, 720p, 480p + Audio
5. ✅ Улучшена производительность

---

## 📋 Шаги обновления на Render.com:

### Вариант 1: Обновление через Git (рекомендуется)

```bash
# 1. Обновите файлы в вашем GitHub репозитории
# Замените старые файлы на новые:
- app.py
- requirements.txt
- Procfile

# 2. Commit и Push
git add .
git commit -m "Update to v2.0 with Quart"
git push origin main

# 3. Render автоматически задеплоит новую версию!
```

### Вариант 2: Ручное обновление настроек

Если автоматический деплой не сработал:

1. Зайдите в ваш сервис на Render.com
2. Перейдите в **Settings**
3. Найдите **Build Command** и **Start Command**
4. Измените:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `hypercorn app:app --bind 0.0.0.0:$PORT`
5. Нажмите **Manual Deploy** → **Deploy latest commit**

---

## 🧪 Тестирование после обновления:

### 1. Проверьте API:
```bash
curl https://your-api.onrender.com/
```

**Ожидаемый ответ:**
```json
{
  "status": "ok",
  "message": "Y7Saver API is running (Quart Async)",
  "version": "2.0",
  "endpoints": {
    "/api/info": "POST - Get video information",
    "/api/download": "POST - Get download link"
  }
}
```

### 2. Протестируйте YouTube:
```bash
curl -X POST https://your-api.onrender.com/api/info \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

**Ожидаемый ответ:**
- Форматы: 1080p, 720p, 480p, Audio
- Нет ошибки "bot check"

---

## ⚠️ Известные проблемы и решения:

### Проблема: "Module not found: quart"
**Решение:**
1. Убедитесь, что `requirements.txt` обновлен
2. Пересоберите сервис: **Manual Deploy** → **Clear build cache & deploy**

### Проблема: "Application failed to start"
**Решение:**
1. Проверьте логи: вкладка **Logs** на Render
2. Убедитесь, что **Start Command** правильная:
   ```
   hypercorn app:app --bind 0.0.0.0:$PORT
   ```

### Проблема: YouTube всё ещё показывает "bot check"
**Решение:**
1. Обновите yt-dlp: добавьте в `requirements.txt`
   ```
   yt-dlp>=2024.4.9
   ```
2. Пересоберите сервис

---

## 📊 Что проверить после обновления:

- [ ] API отвечает на `/`
- [ ] Возвращается версия "2.0"
- [ ] YouTube видео загружается без ошибок
- [ ] Доступны качества: 1080p, 720p, 480p
- [ ] VK видео работает
- [ ] Фронтенд корректно подключается к API

---

## 🚀 Откат к старой версии (если что-то пошло не так):

```bash
# В вашем репозитории:
git log  # Найдите коммит до обновления
git revert HEAD  # Отменить последний коммит
git push origin main

# Или восстановите старую версию вручную
```

---

## 💡 Дополнительные улучшения:

### Добавление cookies для YouTube (если нужно):

1. Экспортируйте cookies из браузера (расширение "Get cookies.txt")
2. Загрузите файл `cookies.txt` в корень проекта
3. Обновите `app.py`:
   ```python
   YDL_OPTS_BASE = {
       ...
       'cookiefile': 'cookies.txt',
   }
   ```

### Увеличение таймаута:

В Settings → Environment Variables добавьте:
```
TIMEOUT=300
```

---

**Готово! Ваш API обновлен до v2.0! 🎉**

Если возникли проблемы, проверьте логи на Render.com или откатитесь к предыдущей версии.

