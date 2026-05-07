#!/usr/bin/env python
# coding: utf-8
import sys
import argparse
from pyspark import SparkConf
from pyspark import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType
import json

# parser
class ParamProcessor(argparse.Action):
    """
    --param foo=a型の引数を辞書に入れるargparse.Action
    """
    def __call__(self, parser, namespace, values, option_strings=None):
        param_dict = getattr(namespace,self.dest,[])
        if param_dict is None:
            param_dict = {}

        k, v = values.split("=")
        param_dict[k] = v
        setattr(namespace, self.dest, param_dict)

def main():

    # 引数の処理
    parser = argparse.ArgumentParser(description='args')
    parser.add_argument('-a', '--appName', type=str, required=True, help='application name displaied at spark history server')
    parser.add_argument('-s', '--sql', type=str, required=False, help='specify sql path')
    parser.add_argument('-b', '--sqlBinding', required=False, help='sql placeholder ex. --sqlBinding dt=2019-01-01 --sqlBinding action=show',action=ParamProcessor)
    parser.add_argument('-t', '--tableName', type=str, required=False, help='specify sql path')
    parser.add_argument('-z', '--struct', type=str, required=False, default=None, help='specify schema path')
    parser.add_argument('-f', '--file', type=str, required=False, default=None, help='specify data source path')

    args = parser.parse_args()
    parser=argparse.ArgumentParser()

    # spark sessionの作成
    spark = SparkSession.builder \
    .appName("chapter5") \
    .config("hive.exec.dynamic.partition", "true") \
    .config("hive.exec.dynamic.partition.mode", "nonstrict") \
    .config("spark.sql.session.timeZone", "JST") \
    .config("spark.ui.enabled","true") \
    .config("spark.eventLog.enabled","true") \
    .enableHiveSupport() \
    .getOrCreate()

    print(args)

    #SQLを読み込む(etl.sqlを読み込んでみます)
    # S3などのオブジェクトストレージでも大丈夫です
    df=spark.read.option("encoding", "utf-8").text(args.sql)
    query=' \n '.join([str(x.asDict()['value']) for x in df.collect()])

    # プレースホルダーに値をセットする
    if args.sqlBinding is not None:
      query=query.format(**args.sqlBinding)

    print(query)

    # スキーマを読み込む
    # S3などのオブジェクトストレージでも大丈夫です
    schema_df=spark.read.option("encoding", "utf-8").text(args.struct)
    struct=' '.join([str(x.asDict()['value']) for x in schema_df.collect()])
    schema_json=json.loads(struct)

    # jinko.csvの読み込み
    df=spark.read.option("multiLine", "true") \
        .option("encoding", "SJIS") \
            .csv(args.file, header=False, sep=',', inferSchema=False, schema=StructType.fromJson(schema_json))

    #　テンポラリテーブルを作成する(jinkoテーブル)
    df.createOrReplaceTempView(args.tableName)

    spark.sql("""
    CREATE OR REPLACE TEMP VIEW pref_map AS
    SELECT * FROM VALUES
        ('北海道','Hokkaido'),
        ('青森県','Aomori'),
        ('岩手県','Iwate'),
        ('宮城県','Miyagi'),
        ('秋田県','Akita'),
        ('山形県','Yamagata'),
        ('福島県','Fukushima'),
        ('茨城県','Ibaraki'),
        ('栃木県','Tochigi'),
        ('群馬県','Gunma'),
        ('埼玉県','Saitama'),
        ('千葉県','Chiba'),
        ('東京都','Tokyo'),
        ('神奈川県','Kanagawa'),
        ('新潟県','Niigata'),
        ('富山県','Toyama'),
        ('石川県','Ishikawa'),
        ('福井県','Fukui'),
        ('山梨県','Yamanashi'),
        ('長野県','Nagano'),
        ('岐阜県','Gifu'),
        ('静岡県','Shizuoka'),
        ('愛知県','Aichi'),
        ('三重県','Mie'),
        ('滋賀県','Shiga'),
        ('京都府','Kyoto'),
        ('大阪府','Osaka'),
        ('兵庫県','Hyogo'),
        ('奈良県','Nara'),
        ('和歌山県','Wakayama'),
        ('鳥取県','Tottori'),
        ('島根県','Shimane'),
        ('岡山県','Okayama'),
        ('広島県','Hiroshima'),
        ('山口県','Yamaguchi'),
        ('徳島県','Tokushima'),
        ('香川県','Kagawa'),
        ('愛媛県','Ehime'),
        ('高知県','Kochi'),
        ('福岡県','Fukuoka'),
        ('佐賀県','Saga'),
        ('長崎県','Nagasaki'),
        ('熊本県','Kumamoto'),
        ('大分県','Oita'),
        ('宮崎県','Miyazaki'),
        ('鹿児島県','Kagoshima'),
        ('沖縄県','Okinawa'),
        ('人口集中地区以外の地区','JinkouShuchuChikuIgai'),
        ('null','NULL'),
        ('人口集中地区','JinkouShuchuChiku'),
        ('全国','Zenkoku'),
        ('都道府県名 ','Todoufuken')
    AS pref_map(kenmei, kenmei_en)
    """)

    df_jinko_en = spark.sql("""
    SELECT
        a.code,
        a.kenmei,
        a.gengo,
        a.wareki,
        a.seireki,
        a.chu,
        cast(a.sokei as double) as soukei,
        cast(a.jinko_male as double) as jinko_male,
        cast(a.jinko_female as double) as jinko_female,
        m.kenmei_en
    FROM jinko a
    LEFT JOIN pref_map m
    ON a.kenmei = m.kenmei
    """)

    spark.sql("DROP TABLE IF EXISTS jinko_en_avg")

    #　テーブルの作成
    spark.sql(""" 
    CREATE EXTERNAL TABLE IF NOT EXISTS default.jinko_en_avg (
        male_avg double,
        female_avg double,
        kenmei string
    )
    PARTITIONED BY (kenmei_en String)
    STORED AS PARQUET
    LOCATION 'hdfs://namenode:8020/data/chapter4/parquet';
    """)

    df_jinko_en.createOrReplaceTempView("jinko_en")

    # SQLを発行する(今回はinsert 文)
    etl=spark.sql(query)

    #以降にselectしてきてdataframeの処理を書いてももちろん問題なしです。

    # 最後は停止処理をします
    spark.stop()

if __name__ == '__main__':
    main()
