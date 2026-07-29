import sys
import os
import ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from utils.code_executor import detect_dependencies, save_code_to_file
from utils.audio_utils import text_to_audio, clean_script_for_tts
from utils.image_utils import generate_images, get_model_info, generate_topic_svg
from utils.genai_utils import call_genai, get_topic_category
from app import app

def run_tests():
    print('--- 1. Testing Code Executor AST Dependency Detection ---')
    sample_code = '\nimport os\nimport logging\nimport numpy as np\nimport matplotlib.pyplot as plt\nfrom sklearn.neural_network import MLPClassifier\nimport torch\nimport xgboost as xgb\n\nlogger = logging.getLogger(__name__)\nmodel = MLPClassifier()\n'
    deps = detect_dependencies(sample_code)
    print(f'Detected dependencies: {deps}')
    assert 'numpy' in deps
    assert 'scikit-learn' in deps
    assert 'matplotlib' in deps
    assert 'torch' in deps
    assert 'xgboost' in deps
    print('[PASS] Code Executor AST dependency test passed!')
    print('\n--- 2. Testing Audio Utils TTS & Pacing ---')
    script_with_pauses = 'Hello! (Pause) Welcome to GyanGuru. [Pause] Today we learn about Transformers.'
    cleaned = clean_script_for_tts(script_with_pauses)
    assert '(Pause)' not in cleaned and '[Pause]' not in cleaned
    assert '...' in cleaned
    print(f'Cleaned script for TTS: {cleaned}')
    audio_file = text_to_audio(script_with_pauses, 'transformer_lesson')
    print(f'Synthesized audio file: {audio_file}')
    assert audio_file is not None
    assert os.path.exists(os.path.join('generated_audio', audio_file))
    print('[PASS] Audio Utils TTS test passed!')
    print('\n--- 3. Testing Image Utils Topic-Aware SVG Generators ---')
    new_prompts = ['SVM Hyperplane and Support Vector Margins', 'PCA Principal Component Variance Diagram', 'Transformer Multi-Head Self-Attention Architecture', 'GAN Generator and Discriminator Adversarial Loop', 'Reinforcement Learning Agent Environment Loop', 'Confusion Matrix Precision and Recall Grid', 'Gradient Descent Contour Optimization Path']
    for p in new_prompts:
        svg_url = generate_topic_svg(p)
        assert svg_url.startswith('data:image/svg+xml;base64,')
    print(f'[PASS] Successfully generated topic-aware SVG diagrams for {len(new_prompts)} categories!')
    print('\n--- 4. Testing Depth Tiering & Word Count Differentiation ---')
    brief_res, _, _, _ = call_genai(None, 'Gradient Descent', 'Brief', 'Text explanation')
    comp_res, _, _, _ = call_genai(None, 'Gradient Descent', 'Comprehensive', 'Text explanation')
    brief_words = len(brief_res.split())
    comp_words = len(comp_res.split())
    print(f'Brief word count: {brief_words} words | Comprehensive word count: {comp_words} words')
    assert comp_words > brief_words, f'Expected Comprehensive ({comp_words}) to be longer than Brief ({brief_words})'
    print('[PASS] Depth tiering word count test passed!')
    print('\n--- 5. Testing Specific Fallback Content Across 5+ New Categories ---')
    test_topics = [('Support Vector Machines', 'Hyperplane'), ('Transformers Attention', 'Attention'), ('Generative Adversarial Networks', 'Minimax'), ('PCA Dimensionality Reduction', 'Eigenvector'), ('Reinforcement Learning', 'Bellman'), ('Evaluation Metrics Precision Recall', 'Precision')]
    for topic, expected_keyword in test_topics:
        content, _, _, _ = call_genai(None, topic, 'Detailed', 'Text explanation')
        assert expected_keyword.lower() in content.lower(), f"Expected keyword '{expected_keyword}' in content for topic '{topic}'"
        print(f"  - Verified topic '{topic}' contains keyword '{expected_keyword}'")
    print('[PASS] Topic-specific fallback content test passed for all new categories!')
    print('\n--- 6. Testing Code Generation Syntax & AST Parse Validity ---')
    for depth in ['Basic', 'Detailed', 'Comprehensive']:
        _, code_str, _, _ = call_genai(None, 'Factorial Recursion', depth, 'Code with explanation')
        assert code_str and len(code_str) > 0, f'Expected code for depth {depth}'
        try:
            ast.parse(code_str)
            print(f"  - Code for depth '{depth}' parsed as valid Python AST.")
        except SyntaxError as e:
            raise AssertionError(f'Generated Python code failed AST parse for depth {depth}: {e}')
    print('[PASS] Generated Python code AST validity test passed!')
    print('\n--- 7. Testing Flask App Endpoints ---')
    client = app.test_client()
    resp = client.get('/')
    assert resp.status_code == 200
    resp = client.post('/api/generate-text', json={'topic': 'Gradient Descent', 'length': 'Comprehensive'})
    assert resp.status_code == 200
    assert resp.get_json()['success'] is True
    resp = client.post('/api/generate-code', json={'topic': 'Linear Regression', 'length': 'Detailed'})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['success'] is True
    assert 'code' in data and len(data['code']) > 0
    resp = client.post('/api/generate-audio', json={'topic': 'Neural Networks', 'length': 'Brief'})
    assert resp.status_code == 200
    assert resp.get_json()['success'] is True
    resp = client.post('/api/generate-images', json={'topic': 'Support Vector Machines', 'length': 'Detailed'})
    assert resp.status_code == 200
    assert resp.get_json()['success'] is True
    print('\n=======================================================')
    print('ALL 7 SYSTEM TESTS PASSED SUCCESSFULLY! GyanGuru is ready!')
    print('=======================================================')
if __name__ == '__main__':
    run_tests()