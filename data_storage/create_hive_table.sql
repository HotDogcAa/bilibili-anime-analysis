-- Hive 数据仓库建模
-- 创建番剧原始数据表

CREATE DATABASE IF NOT EXISTS bilibili_dw;
USE bilibili_dw;

-- 创建外部表，对应 HDFS 上的路径
CREATE EXTERNAL TABLE IF NOT EXISTS ods_anime_info (
    season_id INT,
    title STRING,
    score DOUBLE,
    styles STRING,
    views BIGINT,
    favorites BIGINT,
    coins BIGINT,
    danmaku BIGINT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/user/bilibili/raw_data/anime_info'
TBLPROPERTIES ("skip.header.line.count"="1");

-- 如果需要分区，可以按日期分区
-- CREATE EXTERNAL TABLE ods_anime_info_p ( ... ) PARTITIONED BY (dt STRING) ...
