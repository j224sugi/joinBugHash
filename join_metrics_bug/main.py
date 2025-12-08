import getBugLabel
import getBugHash
import joinHashBug
import joinMetricsBug

gitProject="C:\\Users\\syuuj\\gitProject\\mybatis-3"
outPutFolder="C:\\Users\\syuuj\\joinBugHash\\mybatis"
hashFile="C:\\Users\\syuuj\\joinBugHash\\mybatis\\logHash.txt"
metricsFile="C:\\Users\\syuuj\\joinBugHash\\mybatis\\allClass.csv"
saveFile="C:\\Users\\syuuj\\joinBugHash\\mybatis\\classData.csv"

getBugLabel.getBugLabel(gitProject,outPutFolder)
getBugHash.getBugHash(gitProject,outPutFolder)
joinHashBug.joinHashBug(hashFile,outPutFolder)
joinMetricsBug.joinMetricsBug(metricsFile,outPutFolder,saveFile)
