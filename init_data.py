"""
系统初始化脚本
用于在首次部署时创建必要的数据文件
"""

import os
import pandas as pd

def init_directories():
    """创建必要的目录"""
    directories = ['raw_data', 'analysis_results']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"创建目录: {directory}")
        else:
            print(f"目录已存在: {directory}")

def create_sample_raw_data():
    """创建示例原始数据文件"""
    sample_data = {
        'season_id': [1, 2, 3, 4, 5],
        'title': ['进击的巨人', '鬼灭之刃', '我的英雄学院', '咒术回战', '赛博朋克：边缘行者'],
        'score': [9.8, 9.5, 9.0, 9.2, 9.7],
        'styles': ['热血,奇幻,战斗', '热血,战斗,奇幻', '热血,校园,战斗', '热血,战斗,超能力', '科幻,动作,未来'],
        'views': [1500000000, 1200000000, 900000000, 800000000, 700000000],
        'favorites': [8000000, 6000000, 5000000, 4500000, 4000000],
        'coins': [1000000, 800000, 600000, 500000, 450000],
        'danmaku': [5000000, 4000000, 3000000, 2500000, 2000000]
    }
    
    df = pd.DataFrame(sample_data)
    file_path = 'raw_data/bilibili_anime.csv'
    df.to_csv(file_path, index=False, encoding='utf-8-sig')
    print(f"创建示例原始数据文件: {file_path}")

def create_sample_analysis_results():
    """创建示例分析结果文件"""
    # 标签计数
    tag_counts_data = {
        'Unnamed: 0': ['热血', '战斗', '奇幻', '日常', '校园'],
        'tag': [250, 200, 150, 120, 100]
    }
    df_tag_counts = pd.DataFrame(tag_counts_data)
    df_tag_counts.to_csv('analysis_results/tag_counts.csv', index=False)
    
    # 标签播放量
    tag_views_data = {
        'tag': ['热血', '战斗', '奇幻', '日常', '校园'],
        'views': [5000000000, 4000000000, 3000000000, 2000000000, 1500000000]
    }
    df_tag_views = pd.DataFrame(tag_views_data)
    df_tag_views.to_csv('analysis_results/tag_views.csv', index=False)
    
    # 标签评分
    tag_scores_data = {
        'tag': ['热血', '战斗', '奇幻', '日常', '校园'],
        'score': [9.5, 9.3, 9.2, 8.9, 8.7]
    }
    df_tag_scores = pd.DataFrame(tag_scores_data)
    df_tag_scores.to_csv('analysis_results/tag_scores.csv', index=False)
    
    # 顶级番剧
    top_anime_data = {
        'title': ['进击的巨人', '鬼灭之刃', '我的英雄学院', '咒术回战', '赛博朋克：边缘行者',
                  '钢之炼金术师', '命运石之门', '白箱', '灵能百分百', '工作细胞'],
        'views': [1500000000, 1200000000, 900000000, 800000000, 700000000,
                  600000000, 500000000, 400000000, 350000000, 300000000]
    }
    df_top_anime = pd.DataFrame(top_anime_data)
    df_top_anime.to_csv('analysis_results/top_anime.csv', index=False)
    
    # 地图数据
    provinces = ['北京市', '天津市', '河北省', '山西省', '内蒙古自治区', '辽宁省', '吉林省', '黑龙江省', 
                 '上海市', '江苏省', '浙江省', '安徽省', '福建省', '江西省', '山东省', '河南省', 
                 '湖北省', '湖南省', '广东省', '广西壮族自治区', '海南省', '重庆市', '四川省', 
                 '贵州省', '云南省', '西藏自治区', '陕西省', '甘肃省', '青海省', '宁夏回族自治区', 
                 '新疆维吾尔自治区', '台湾省', '香港特别行政区', '澳门特别行政区']
    
    map_data = []
    for i, p in enumerate(provinces):
        map_data.append({
            'name': p,
            'value': 1000 + i * 200,  # 递增的热度值
            'main_tag': ['热血', '战斗', '奇幻', '日常'][i % 4]  # 循环分配主要类型
        })
    
    df_map = pd.DataFrame(map_data)
    df_map.to_csv('analysis_results/map_data.csv', index=False)
    
    print("创建示例分析结果文件完成")

def main():
    print("开始初始化系统...")
    init_directories()
    
    # 检查原始数据文件是否存在
    raw_data_path = 'raw_data/bilibili_anime.csv'
    if not os.path.exists(raw_data_path):
        print("原始数据文件不存在，创建示例数据...")
        create_sample_raw_data()
    else:
        print("原始数据文件已存在")
    
    # 检查分析结果文件是否存在
    analysis_files = [
        'analysis_results/tag_counts.csv',
        'analysis_results/tag_views.csv',
        'analysis_results/tag_scores.csv',
        'analysis_results/top_anime.csv',
        'analysis_results/map_data.csv'
    ]
    
    all_exist = all(os.path.exists(f) for f in analysis_files)
    
    if not all_exist:
        print("分析结果文件不完整，创建示例数据...")
        create_sample_analysis_results()
    else:
        print("分析结果文件已存在")
    
    print("系统初始化完成！")

if __name__ == "__main__":
    main()