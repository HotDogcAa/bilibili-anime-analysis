from flask import Flask, jsonify, render_template
import pandas as pd
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    # 读取原始数据计算总量
    raw_df = pd.read_csv('raw_data/bilibili_anime.csv')
    total_count = len(raw_df)
    total_views = int(raw_df['views'].sum())
    total_favorites = int(raw_df['favorites'].sum())

    # 读取分析后的结果
    tag_counts = pd.read_csv('analysis_results/tag_counts.csv')
    tag_views = pd.read_csv('analysis_results/tag_views.csv')
    tag_scores = pd.read_csv('analysis_results/tag_scores.csv')
    top_anime = pd.read_csv('analysis_results/top_anime.csv')
    map_data = pd.read_csv('analysis_results/map_data.csv')
    
    # 数据清洗
    tags = [str(t).strip() for t in tag_counts['Unnamed: 0'].tolist()]
    
    # 转换为 JSON 格式
    data = {
        'total_count': total_count,
        'total_views': total_views,
        'total_favorites': total_favorites,
        'tags': tags,
        'counts': tag_counts['tag'].tolist(),
        'views_tags': [str(t).strip() for t in tag_views['tag'].tolist()],
        'views': tag_views['views'].tolist(),
        'score_tags': [str(t).strip() for t in tag_scores['tag'].tolist()],
        'scores': tag_scores['score'].tolist(),
        'top_titles': top_anime['title'].tolist(),
        'top_views': top_anime['views'].tolist(),
        'map_data': map_data.to_dict(orient='records')
    }
    return jsonify(data)

if __name__ == '__main__':
    # 生产环境设置
    app.run(host='0.0.0.0', port=5000, debug=False)
