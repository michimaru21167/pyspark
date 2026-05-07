-- 元号の部分を変数にしています。
Insert overwrite table jinko_en_avg PARTITION(kenmei_en)
select
    avg(jinko_male) as male_avg,
    avg(jinko_female) as female_avg ,
    kenmei,
    kenmei_en
 from jinko_en
  where gengo='{GENGO}' and kenmei != '人口集中地区以外の地区'
 group by kenmei, kenmei_en
 order by male_avg
