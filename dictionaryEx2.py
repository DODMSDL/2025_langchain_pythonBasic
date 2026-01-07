import operator

trainDic, trainList = {}, []

trainDic = {'Thomas' : '토마스', 'Edward' : '에드워드', 'Henry' : '헨리', 'Gothen' : '고든', 'James' :'제임스', 'Thomas' : '도마스', 'Henrry' : '헨리'}
trainList = sorted(trainDic.items(), key = operator.itemgetter(1))

print(trainDic)
print(trainList)