import requests
import json
import time
import pandas as pd
import os

# 设置请求头，模拟浏览器访问，防止被封
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://www.bilibili.com/anime/index/'
}

def get_anime_list(page, pagesize=20):
    """获取番剧列表索引页"""
    url = f"https://api.bilibili.com/pgc/season/index/result?season_type=1&type=1&status=-1&order=3&st=-1&sort=0&page={page}&pagesize={pagesize}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print(f"请求列表第{page}页失败: {e}")
    return None

def get_anime_detail(season_id):
    """获取番剧详情，主要是为了拿风格（标签）"""
    url = f"https://api.bilibili.com/pgc/view/web/season?season_id={season_id}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            data = response.json()
            result = data.get('result', {})
            # 提取风格标签
            styles = result.get('styles', [])
            # 提取播放量和追番数等统计数据
            stat = result.get('stat', {})
            return {
                'styles': ",".join(styles),
                'views': stat.get('views', 0),
                'favorites': stat.get('favorites', 0),
                'coins': stat.get('coins', 0),
                'danmaku': stat.get('danmaku', 0)
            }
    except Exception as e:
        print(f"请求番剧{season_id}详情失败: {e}")
    return None

def main():
    all_anime_data = []
    max_pages = 2  # 爬取前2页，增加数据量
    pagesize = 20   # 每页20条
    
    print("开始爬取B站番剧数据...")
    
    for page in range(1, max_pages + 1):
        print(f"正在爬取第 {page} 页...")
        list_data = get_anime_list(page, pagesize=pagesize)
        
        if not list_data or 'data' not in list_data:
            break
            
        anime_list = list_data['data'].get('list', [])
        for item in anime_list:
            season_id = item.get('season_id')
            title = item.get('title')
            score = item.get('score', '0.0')
            
            # 获取详情
            detail = get_anime_detail(season_id)
            if detail:
                row = {
                    'season_id': season_id,
                    'title': title,
                    'score': score,
                    'styles': detail['styles'],
                    'views': detail['views'],
                    'favorites': detail['favorites'],
                    'coins': detail['coins'],
                    'danmaku': detail['danmaku']
                }
                all_anime_data.append(row)
                print(f"  已抓取: {title} | 标签: {detail['styles']}")
            
            # 稍微停顿，避免请求过快被封
            time.sleep(1)
            
        if not list_data['data'].get('has_next'):
            break

    # 保存数据
    if all_anime_data:
        df = pd.DataFrame(all_anime_data)
        os.makedirs('raw_data', exist_ok=True)
        file_path = 'raw_data/bilibili_anime.csv'
        df.to_csv(file_path, index=False, encoding='utf-8-sig')
        print(f"\n爬取完成！共抓取 {len(all_anime_data)} 条数据，已保存至 {file_path}")
    else:
        print("未抓取到任何数据。")

if __name__ == "__main__":
    main()
