#「計測したメトリクス一覧」と「バグ修正のハッシュ値」を元にバグ修正の変更にラベル付け
import pandas as pd
import os

def joinMetricsBug(metricsData,folder,saveFile):
    bugData=os.path.join(folder,"hashBug.txt")
    metricsDF=pd.read_csv(metricsData)
    hashBugDF=pd.read_table(bugData,sep=",")
    metricsDF["num"]=metricsDF["num"]+1
    join=metricsDF.merge(hashBugDF,how="left",on=["num"])
    cols=["file","class","method","ATFD","ATLD","LAA","FDP","wmc","loc"]
    join=join.drop_duplicates(subset=cols)  #colsが同じ物を削除⇒ファイル内で他の箇所を変更したもの．コメント編集．タイプミスなど
    join.to_csv(saveFile)   
    
