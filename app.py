import os
import json
import secrets
import logging
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, send_file
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from models import db, Generation, FollowUpMessage, Quiz
from utils.cache import get_cached_generation, save_generation
from utils.genai_utils import call_genai, get_mock_followup_answer
from utils.audio_utils import text_to_audio, delete_old_audio_files
from utils.code_executor import detect_dependencies, save_code_to_file
from utils.image_utils import generate_images, get_model_info
from utils.quiz_utils import generate_quiz_questions
from utils.pdf_utils import generate_study_pack_pdf
load_dotenv()
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', secrets.token_hex(16))
db_path = os.path.join(app.root_path, 'gyanguru.db')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', f'sqlite:///{db_path}')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
UPLOAD_FOLDER = os.path.join(app.root_path, 'uploads')
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'py', 'mp3'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(os.path.join(app.root_path, 'generated_audio'), exist_ok=True)
os.makedirs(os.path.join(app.root_path, 'generated_code'), exist_ok=True)
with app.app_context():
    db.create_all()
delete_old_audio_files(max_age_hours=48)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/text-explanation')
def text_explanation():
    return render_template('text_explanation.html')

@app.route('/code-generation')
def code_generation():
    return render_template('code_generation.html')

@app.route('/audio-learning')
def audio_learning():
    return render_template('audio_learning.html')

@app.route('/image-visualization')
def image_visualization():
    return render_template('image_visualization.html')

@app.route('/history')
def history():
    return render_template('history.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/api/generate-text', methods=['POST'])
def generate_text():
    try:
        data = request.get_json() or {}
        topic = data.get('topic', '').strip()
        length = data.get('length', 'Detailed')
        api_key = data.get('api_key') or os.getenv('GEMINI_API_KEY', '')
        session_id = data.get('session_id', 'default_session')
        if not topic:
            return (jsonify({'error': 'Learning topic is required'}), 400)
        cached = get_cached_generation(topic, 'Text explanation', length)
        if cached and cached.content:
            return jsonify({'success': True, 'content': cached.content, 'generation_id': cached.id, 'cached': True})
        briefing, _, _, _ = call_genai(api_key=api_key, topic=topic, length=length, mode='Text explanation')
        gen = save_generation(session_id=session_id, topic=topic, modality='Text explanation', length=length, content=briefing, cache_hit=False)
        return jsonify({'success': True, 'content': briefing, 'generation_id': gen.id if gen else None})
    except Exception as e:
        logger.error(f'Error in generate_text endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/generate-code', methods=['POST'])
def generate_code():
    try:
        data = request.get_json() or {}
        topic = data.get('topic', '').strip()
        length = data.get('length', 'Detailed')
        api_key = data.get('api_key') or os.getenv('GEMINI_API_KEY', '')
        session_id = data.get('session_id', 'default_session')
        if not topic:
            return (jsonify({'error': 'Algorithm/Topic is required'}), 400)
        cached = get_cached_generation(topic, 'Code with explanation', length)
        if cached and cached.code_content:
            deps = detect_dependencies(cached.code_content)
            return jsonify({'success': True, 'explanation': cached.content, 'code': cached.code_content, 'dependencies': deps, 'filename': cached.file_path, 'generation_id': cached.id, 'cached': True})
        briefing, code_content, _, _ = call_genai(api_key=api_key, topic=topic, length=length, mode='Code with explanation')
        dependencies = detect_dependencies(code_content) if code_content else []
        code_filename = save_code_to_file(code_content, topic) if code_content else None
        gen = save_generation(session_id=session_id, topic=topic, modality='Code with explanation', length=length, content=briefing, code_content=code_content, file_path=code_filename, cache_hit=False)
        return jsonify({'success': True, 'explanation': briefing, 'code': code_content, 'dependencies': dependencies, 'filename': code_filename, 'generation_id': gen.id if gen else None})
    except Exception as e:
        logger.error(f'Error in generate_code endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/generate-audio', methods=['POST'])
def generate_audio():
    try:
        data = request.get_json() or {}
        topic = data.get('topic', '').strip()
        length = data.get('length', 'Brief')
        api_key = data.get('api_key') or os.getenv('GEMINI_API_KEY', '')
        session_id = data.get('session_id', 'default_session')
        if not topic:
            return (jsonify({'error': 'Learning topic is required'}), 400)
        cached = get_cached_generation(topic, 'Audio', length)
        if cached and cached.file_path:
            return jsonify({'success': True, 'explanation': cached.content, 'script': cached.audio_script, 'audio_filename': cached.file_path, 'generation_id': cached.id, 'cached': True})
        briefing, _, audio_script, _ = call_genai(api_key=api_key, topic=topic, length=length, mode='Audio')
        script_to_speak = audio_script if audio_script else briefing
        audio_filename = text_to_audio(script_to_speak, topic)
        gen = save_generation(session_id=session_id, topic=topic, modality='Audio', length=length, content=briefing, audio_script=audio_script, file_path=audio_filename, cache_hit=False)
        return jsonify({'success': True, 'explanation': briefing, 'script': audio_script, 'audio_filename': audio_filename, 'generation_id': gen.id if gen else None})
    except Exception as e:
        logger.error(f'Error in generate_audio endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/generate-images', methods=['POST'])
def generate_images_api():
    try:
        data = request.get_json() or {}
        topic = data.get('topic', '').strip()
        length = data.get('length', 'Detailed')
        backend = data.get('backend', 'Google Gemini (Fast & Free)')
        api_key = data.get('api_key') or os.getenv('GEMINI_API_KEY', '')
        hf_key = data.get('hf_key') or os.getenv('HF_API_KEY', '')
        session_id = data.get('session_id', 'default_session')
        if not topic:
            return (jsonify({'error': 'Concept/Topic is required'}), 400)
        briefing, _, _, image_prompts = call_genai(api_key=api_key, topic=topic, length=length, mode='Image Explanation')
        if not image_prompts:
            image_prompts = [f'Technical diagram of {topic} architecture and workflow, clean educational style.', f'Flowchart illustrating step-by-step training pipeline of {topic}.']
        image_urls = generate_images(prompts=image_prompts, gemini_key=api_key, hf_key=hf_key, backend=backend)
        gen = save_generation(session_id=session_id, topic=topic, modality='Image Explanation', length=length, content=briefing, cache_hit=False)
        return jsonify({'success': True, 'explanation': briefing, 'images': image_urls, 'prompts': image_prompts, 'generation_id': gen.id if gen else None})
    except Exception as e:
        logger.error(f'Error in generate_images endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/followup', methods=['POST'])
def followup():
    try:
        data = request.get_json() or {}
        topic = data.get('topic', '').strip()
        question = data.get('question', '').strip()
        generation_id = data.get('generation_id')
        api_key = data.get('api_key') or os.getenv('GEMINI_API_KEY', '')
        if not question:
            return (jsonify({'error': 'Question is required'}), 400)
        if not api_key or api_key.strip() == '' or api_key.startswith('your_'):
            answer_text = get_mock_followup_answer(topic, question)
        else:
            prompt_topic = f"Answer this contextual follow-up question regarding '{topic}' directly: {question}"
            answer_text, _, _, _ = call_genai(api_key=api_key, topic=prompt_topic, length='Detailed', mode='Text explanation')
        if generation_id:
            try:
                user_msg = FollowUpMessage(generation_id=generation_id, role='user', message=question)
                ai_msg = FollowUpMessage(generation_id=generation_id, role='assistant', message=answer_text)
                db.session.add_all([user_msg, ai_msg])
                db.session.commit()
            except Exception as ex:
                db.session.rollback()
                logger.error(f'Error logging follow-up message: {ex}')
        return jsonify({'success': True, 'answer': answer_text})
    except Exception as e:
        logger.error(f'Error in followup endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/quiz', methods=['POST'])
def generate_quiz():
    try:
        data = request.get_json() or {}
        topic = data.get('topic', '').strip()
        content = data.get('content', '')
        generation_id = data.get('generation_id')
        questions = generate_quiz_questions(topic, content)
        if generation_id:
            try:
                quiz_entry = Quiz(generation_id=generation_id, questions_json=json.dumps(questions))
                db.session.add(quiz_entry)
                db.session.commit()
            except Exception as ex:
                db.session.rollback()
                logger.error(f'Error saving quiz entry: {ex}')
        return jsonify({'success': True, 'questions': questions})
    except Exception as e:
        logger.error(f'Error in generate_quiz endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/export-study-pack/<topic>')
def export_study_pack(topic):
    try:
        topic_clean = topic.strip()
        gen = Generation.query.filter(db.func.lower(Generation.topic) == topic_clean.lower()).order_by(Generation.created_at.desc()).first()
        text_content = gen.content if gen and gen.content else f'Study Pack Guide for {topic_clean}'
        code_content = gen.code_content if gen and gen.code_content else ''
        audio_script = gen.audio_script if gen and gen.audio_script else ''
        pdf_filename = generate_study_pack_pdf(topic_clean, text_content, code_content, audio_script)
        pdf_path = os.path.join(app.root_path, 'generated_code', pdf_filename)
        if os.path.exists(pdf_path):
            return send_file(pdf_path, as_attachment=True)
        return (jsonify({'error': 'Failed to generate PDF study pack'}), 500)
    except Exception as e:
        logger.error(f'Error in export_study_pack: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/history', methods=['GET'])
def get_history():
    try:
        generations = Generation.query.order_by(Generation.created_at.desc()).all()
        gen_dicts = [g.to_dict() for g in generations]
        total = len(generations)
        cache_hits = sum((1 for g in generations if g.cache_hit))
        hit_rate = int(cache_hits / total * 100) if total > 0 else 0
        return jsonify({'success': True, 'generations': gen_dicts, 'total_generations': total, 'cache_hit_rate': hit_rate, 'streak_days': 1})
    except Exception as e:
        logger.error(f'Error in get_history endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/history/<int:gen_id>', methods=['GET'])
def get_history_item(gen_id):
    try:
        gen = Generation.query.get(gen_id)
        if not gen:
            return (jsonify({'error': 'Generation record not found'}), 404)
        return jsonify({'success': True, 'generation': gen.to_dict()})
    except Exception as e:
        logger.error(f'Error in get_history_item endpoint: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/model-info', methods=['GET'])
def model_info():
    try:
        info = get_model_info()
        return jsonify(info)
    except Exception as e:
        logger.error(f'Error fetching model info: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'database': 'connected'})

@app.route('/api/download-code/<filename>')
def download_code(filename):
    try:
        safe_name = secure_filename(filename)
        filepath = os.path.join(app.root_path, 'generated_code', safe_name)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        return (jsonify({'error': 'Requested code file not found'}), 404)
    except Exception as e:
        logger.error(f'Error in download_code: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.route('/api/download-audio/<filename>')
def download_audio(filename):
    try:
        safe_name = secure_filename(filename)
        filepath = os.path.join(app.root_path, 'generated_audio', safe_name)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        return (jsonify({'error': 'Requested audio file not found'}), 404)
    except Exception as e:
        logger.error(f'Error in download_audio: {str(e)}')
        return (jsonify({'error': str(e)}), 500)

@app.errorhandler(404)
def page_not_found(_error):
    return (render_template('404.html'), 404)

@app.errorhandler(500)
def internal_server_error(_error):
    return (render_template('500.html'), 500)
if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    print(f'\n=======================================================')
    print(f'[STARTING] GyanGuru: AI Powered Learning Assistant')
    print(f'[SERVER] Running on http://127.0.0.1:{port}')
    print(f'=======================================================\n')
    app.run(host='0.0.0.0', port=port, debug=debug)