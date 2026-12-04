import json, sympy as sp
S='inputs/seeds/lop-9/dai-so/lop-c/chuong-06-ham-so-va-pt-bac-hai/'
x,y,m=sp.symbols('x y m')
assert sp.solve([3*x+2*y-6,2*x-2*y-14])=={x:4,y:-3} and sp.solve([x-y-3,3*x-4*y-2])=={x:10,y:7}
u,v=sp.solve(x**2+6*x-3,x); assert sp.simplify(1/u+1/v-2)==0
d=json.load(open(S+'phieu-3-viete-bieu-thuc-khong-doi-xung.json'))
B={b['label']:b for s in d['stages'] for b in s['blocks'] if b.get('type')=='problem'}
assert len(B)==43
H=r'\hspace*{1.4em}'; j='[[br]]'.join
b4=B['Bài 4.']
b4['statement']=j([r'Giải các hệ phương trình sau: [[nguon:SGK 1{.}7, 1{.}6]]',
 r'a) [NB] $\begin{cases}3x+2y=6\\2x-2y=14\end{cases}$', r'b) [NB] $\begin{cases}x-y=3\\3x-4y=2\end{cases}$'])
b4['solution']=j([r'a) Cộng từng vế hai phương trình của hệ, ta được $5x=20$, nên $x=4$.',
 H+r'Thay $x=4$ vào phương trình $3x+2y=6$, ta được $12+2y=6$, nên $y=-3$.',
 H+r'Vậy hệ phương trình có nghiệm là $(4;\,-3)$.',
 r'b) Từ phương trình thứ nhất, ta có $x=y+3$.',
 H+r'Thế $x=y+3$ vào phương trình thứ hai, ta được $3(y+3)-4y=2$.',
 H+r'Thu gọn vế trái, ta được $9-y=2$, nên $y=7$.',
 H+r'Thay $y=7$ vào $x=y+3$, ta được $x=10$.',
 H+r'Vậy hệ phương trình có nghiệm là $(10;\,7)$.'])
moi={'type':'problem','label':'Bài 0.','level':2,'tier':'btvn','dang_id':'TH5',
 'statement':r'[TH] Cho phương trình $x^2+(m+1)x-3=0$ ($m$ là tham số). Tìm $m$ để phương trình có hai nghiệm $x_1$, $x_2$ thỏa mãn $\dfrac{1}{x_1}+\dfrac{1}{x_2}=2$. [[nguon:tài liệu Mathtech \textquotedblleft Định lí Viète và ứng dụng\textquotedblright]]',
 'solution':j([r'Phương trình có $a\cdot c=1\cdot(-3)=-3<0$ nên có hai nghiệm phân biệt $x_1$, $x_2$ khác $0$.',
 H+r'Theo định lí Viète, ta có $x_1+x_2=-(m+1)$ và $x_1x_2=-3$.',
 H+r'Ta có $\dfrac{1}{x_1}+\dfrac{1}{x_2}=\dfrac{x_1+x_2}{x_1x_2}=\dfrac{m+1}{3}$.',
 H+r'Theo đề bài, $\dfrac{m+1}{3}=2$, nên $m=5$.',
 H+r'Vậy $m=5$.']),'hints':[]}
last=[b for b in B.values() if b['tier']=='btvn' and b['dang_id']=='TH5'][-1]
for s in d['stages']:
    if last in s['blocks']: s['blocks'].insert(s['blocks'].index(last)+1, moi)
k=0
for s in d['stages']:
    for b in s['blocks']:
        if b.get('type')=='problem': k+=1; b['label']=f'Bài {k}.'
assert k==44
rf=d['stages'][-1]
for cu,m_ in [('Bài 22--35','Bài 22--36'),('Bài 36--43','Bài 37--44'),('Bài 41--43','Bài 42--44')]:
    assert rf['teacher_note'].count(cu)==1,(cu,rf['teacher_note']); rf['teacher_note']=rf['teacher_note'].replace(cu,m_)
tm=json.load(open(S+'thuyet-minh.json'))
R={r['stt']:r for r in tm['phieu'][2]['rows']}
R[9]['source_refs']=['gk2-ba-dinh-2024-III2']  # bài trong chương dùng bước giải hệ; số liệu SGK in trên phiếu
R[9]['dang']='Ôn Chương I: giải hệ hai phương trình bậc nhất hai ẩn bằng phương pháp cộng đại số và phương pháp thế — bước giải hệ trong dạng hệ thức bậc nhất'
assert R[14]['btvn']==2; R[14]['btvn']=3; R[14]['source_refs'].append('tl-viete-19-tr4')
open(S+'phieu-3-viete-bieu-thuc-khong-doi-xung.json','w').write(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
open(S+'thuyet-minh.json','w').write(json.dumps(tm,ensure_ascii=False,indent=2)+'\n')
print([(b['label'],b['tier']) for s in d['stages'] for b in s['blocks'] if b is moi or b.get('tier')=='extend'][:3])
