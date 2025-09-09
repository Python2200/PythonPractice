# 中国平安 笔试 测试岗位
import json
s = '{"a":{"b":{"c":1,"d":2},"f":22},"sd":66}'

data = json.loads(s)
def transfer(d, parent='', sep='.'):
    items = {}
    for k, v in d.items():
        new_key = f'{parent}{sep}{k}' if parent else k
        if type(v) is dict:
            items.update(transfer(v, new_key,sep='.'))
        else:
            items[new_key] = v
    return items
print(transfer(data))