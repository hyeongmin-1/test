import json

items = [("book",12000),
         ("note",8000),
         ("pen",1500),
         ("bag",25000),
         ("cup",6000)]

owned_items = {"book","pen"}
wish_items = {"pen","bag"}

print(sorted(items,key=lambda item:item[1], reverse= True))
print("※ 최고가 상품※")
print(items[0])
print("※ 추천 TOP3※")
print(items[:3])
print("※ 최저가 상품※")
print(items[-1])


print("보유하신 상품:",owned_items)
print("관심있는 상품:",wish_items)
print("※ 보유 상품vs 관심상품 비교※")
print("교집합:",sorted(owned_items & wish_items))
print("차집합:",sorted(owned_items - wish_items))
print("합집합:",sorted(owned_items | wish_items))


values = [2,3,0,-1]
totals = [n * 8000 for n in values if n > 0]
report = {str(i + 1):values for i, values in enumerate(totals)}

print("수량 일괄 정산 리포트")
print(report,sum(totals))

text = json.dumps(report, ensure_ascii=False)
print(text)
print("주문내역: ", json.loads(text)["2"])



