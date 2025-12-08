#2番で作った「bugラベルを含むhash値」と「計測時に作成する番号付きのhash値」を引っ付ける．
import pandas as pd
import os

def joinHashBug(allHashFile,folder):
    bugFile=os.path.join(folder,"BugHashData.txt")
    saveFile=os.path.join(folder,"hashBug.txt")
    
    columns1=["num","hash"]
    columns2=["hash"]
    df=pd.read_table(allHashFile,sep=",",names=columns1)
    df2=pd.read_table(bugFile,names=columns2)
    df2["bugModify"]=1
    join=df.merge(df2,how="left",on=["hash"],)
    join=join.fillna(0)
    join.to_csv(saveFile,index=False,sep=",")
        
