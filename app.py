from quart import Quart, request, jsonify
from quart_cors import cors
import yt_dlp
import os
import asyncio

app = Quart(__name__)
app = cors(app, allow_origin="*")  # Разрешаем запросы с любых доменов

# Настройки yt-dlp для обхода проверки бота
YDL_OPTS_BASE = {
    'quiet': True,
    'no_warnings': True,
    'extract_flat': False,
    'cookiefile': None,  # Можно добавить cookies.txt если нужно
    'nocheckcertificate': True,
    'extractor_args': {'youtube': {'player_client': ['android', 'web']}},
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

@app.route('/')
async def home():
    return jsonify({
        'status': 'ok',
        'message': 'Y7Saver API is running (Quart Async)',
        'version': '2.0',
        'endpoints': {
            '/api/info': 'POST - Get video information',
            '/api/download': 'POST - Get download link'
        }
    })

@app.route('/api/info', methods=['POST'])
async def get_video_info():
    """Получить информацию о видео (асинхронно)"""
    try:
        data = await request.get_json()
        url = data.get('url')
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        # Опции для получения информации
        ydl_opts = {
            **YDL_OPTS_BASE,
            'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        }
        
        # Запускаем в отдельном потоке, так как yt-dlp синхронный
        loop = asyncio.get_event_loop()
        info = await loop.run_in_executor(None, lambda: extract_video_info(url, ydl_opts))
        
        if 'error' in info:
            return jsonify({
                'status': 'error',
                'message': info['error']
            }), 500
            
        return jsonify({
            'status': 'success',
            'data': info
        })
            
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Ошибка: {str(e)}'
        }), 500

def extract_video_info(url, ydl_opts):
    """Синхронная функция для извлечения информации"""
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            # Получаем доступные форматы (только 1080p, 720p, 480p)
            formats = []
            desired_heights = [1080, 720, 480]
            seen_qualities = set()
            
            # Видео форматы
            if 'formats' in info:
                for f in info['formats']:
                    if f.get('vcodec') != 'none' and f.get('acodec') != 'none':
                        height = f.get('height')
                        if height in desired_heights and height not in seen_qualities:
                            filesize = f.get('filesize') or f.get('filesize_approx', 0)
                            size_mb = f"~{filesize // (1024*1024)} MB" if filesize else "Неизвестно"
                            
                            formats.append({
                                'quality': f"{height}p",
                                'format': 'MP4',
                                'size': size_mb,
                                'type': 'video',
                                'format_id': f.get('format_id')
                            })
                            seen_qualities.add(height)
            
            # Аудио формат
            formats.append({
                'quality': 'Audio',
                'format': 'MP3',
                'size': '~4 MB',
                'type': 'audio',
                'format_id': 'bestaudio'
            })
            
            # Сортируем по качеству (от большего к меньшему)
            formats.sort(key=lambda x: int(x['quality'].replace('p', '')) if x['quality'] != 'Audio' else 0, reverse=True)
            
            return {
                'title': info.get('title', 'Unknown'),
                'author': info.get('uploader', 'Unknown'),
                'duration': info.get('duration', 0),
                'thumbnail': info.get('thumbnail', ''),
                'formats': formats
            }
    except Exception as e:
        return {'error': str(e)}

@app.route('/api/download', methods=['POST'])
async def get_download_link():
    """Получить прямую ссылку на скачивание (асинхронно)"""
    try:
        data = await request.get_json()
        url = data.get('url')
        quality = data.get('quality', '720p')
        video_type = data.get('type', 'video')
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        # Настройки для получения ссылки
        if video_type == 'audio':
            format_str = 'bestaudio/best'
        else:
            # Извлекаем число из качества (например, "720p" -> 720)
            height = quality.replace('p', '')
            format_str = f'bestvideo[height<={height}]+bestaudio/best[height<={height}]'
        
        ydl_opts = {
            **YDL_OPTS_BASE,
            'format': format_str,
        }
        
        # Запускаем в отдельном потоке
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, lambda: get_download_url(url, ydl_opts, video_type))
        
        if 'error' in result:
            return jsonify({
                'status': 'error',
                'message': result['error']
            }), 500
            
        return jsonify({
            'status': 'success',
            'data': result
        })
            
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Ошибка: {str(e)}'
        }), 500

def get_download_url(url, ydl_opts, video_type):
    """Синхронная функция для получения ссылки на скачивание"""
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            # Получаем URL для скачивания
            if 'url' in info:
                download_url = info['url']
            elif 'formats' in info and len(info['formats']) > 0:
                # Берем последний (лучший) формат
                download_url = info['formats'][-1].get('url')
            else:
                return {'error': 'Не удалось получить ссылку на скачивание'}
            
            return {
                'url': download_url,
                'title': info.get('title', 'video'),
                'filename': f"{info.get('title', 'video')}.{'mp3' if video_type == 'audio' else 'mp4'}"
            }
    except Exception as e:
        return {'error': str(e)}

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False, use_reloader=False)

