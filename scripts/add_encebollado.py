import argparse,json
from lifestyle_cards import CONFIG, load_config, generate_lifestyle
p=argparse.ArgumentParser(); p.add_argument('amount',type=int,nargs='?',default=1); a=p.parse_args()
c=load_config(); n=c['encebollado']['counter']+a.amount
if n<0: p.error('Counter cannot be negative')
c['encebollado']['counter']=n; CONFIG.write_text(json.dumps(c,indent=4,ensure_ascii=False)+'\n',encoding='utf-8'); generate_lifestyle(); print('Bowls logged:',n)
