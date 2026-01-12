import pandas as pd
import os

def analyze_data():
    input_file = 'raw_data/bilibili_anime.csv'
    if not os.path.exists(input_file):
        print("未找到数据文件，请先运行采集脚本。")
        return

    # 读取数据
    df = pd.read_csv(input_file)
    
    # 1. 标签拆分 (Explode tags)
    # 因为一个番剧有多个标签（如：热血,奇幻），我们需要把它们拆开统计
    df['styles'] = df['styles'].fillna('')
    df_tags = df.assign(tag=df['styles'].str.split(',')).explode('tag')
    
    # 去除空格
    df_tags['tag'] = df_tags['tag'].str.strip()
    # 过滤掉空标签
    df_tags = df_tags[df_tags['tag'] != '']

    print("--- 统计分析结果 ---")

    # 2. 统计各类型番剧的数量
    tag_counts = df_tags['tag'].value_counts()
    print("\n1. 番剧类型分布 (Top 10):")
    print(tag_counts.head(10))

    # 3. 统计各类型的总播放量
    tag_views = df_tags.groupby('tag')['views'].sum().sort_values(ascending=False)
    print("\n2. 各类型总播放量 (Top 10):")
    print(tag_views.head(10))

    # 4. 统计各类型的平均评分
    df_scored = df_tags[df_tags['score'] > 0]
    tag_scores = df_scored.groupby('tag')['score'].mean().sort_values(ascending=False)
    
    # 5. 统计热门番剧 TOP 10 (按播放量)
    top_anime = df.sort_values(by='views', ascending=False).head(10)

    # 6. 生成模拟的全国分布数据 (匹配 ECharts 中国地图的标准名称)
    provinces = ['北京市', '天津市', '河北省', '山西省', '内蒙古自治区', '辽宁省', '吉林省', '黑龙江省', 
                 '上海市', '江苏省', '浙江省', '安徽省', '福建省', '江西省', '山东省', '河南省', 
                 '湖北省', '湖南省', '广东省', '广西壮族自治区', '海南省', '重庆市', '四川省', 
                 '贵州省', '云南省', '西藏自治区', '陕西省', '甘肃省', '青海省', '宁夏回族自治区', 
                 '新疆维吾尔自治区', '台湾省', '香港特别行政区', '澳门特别行政区']
    import random
    map_data = []
    for p in provinces:
        map_data.append({
            'name': p,
            'value': random.randint(1000, 10000),  # 热度值
            'main_tag': random.choice(['热血', '奇幻', '战斗', '搞笑', '日常']) # 该省最火类型
        })
    df_map = pd.DataFrame(map_data)

    # 保存分析结果
    os.makedirs('analysis_results', exist_ok=True)
    tag_counts.to_csv('analysis_results/tag_counts.csv')
    tag_views.to_csv('analysis_results/tag_views.csv')
    tag_scores.to_csv('analysis_results/tag_scores.csv')
    top_anime.to_csv('analysis_results/top_anime.csv', index=False)
    df_map.to_csv('analysis_results/map_data.csv', index=False)

if __name__ == "__main__":
    analyze_data()
