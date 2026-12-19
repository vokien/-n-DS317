"""Tạo hình EDA, Fig3, Fig6 và M7+ tổng hợp từ CSV. Fig5 dùng notebook CPU03."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parents[1]
data = root / 'Du_lieu'
blue,teal,rust = '#17476b','#007b75','#bd4a1e'
palette = [blue,teal,'#8bcdbb','#f7c761',rust]
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':blue,
                     'xtick.color':blue,'ytick.color':blue,'text.color':blue,'pdf.fonttype':42})
def read(n):
    return pd.read_csv(data/(n+'.csv'))
def start(title,sub,panels=1,height=5.6,width=10):
    fig,axes=plt.subplots(panels,1,figsize=(width,height),squeeze=False)
    fig.subplots_adjust(left=.115,right=.96,top=1-1.18/height,bottom=.72/height,hspace=.49)
    fig.text(.04,1-.4/height,title,fontsize=18,weight='bold')
    fig.text(.04,1-.79/height,sub,fontsize=11,color='#42637a')
    for ax in axes[:,0]:
        ax.tick_params(length=0,pad=7)
        ax.set_axisbelow(True)
        ax.grid(axis='y',color='#dce5ea')
    return fig,axes[:,0]
def save(fig,name):
    target = root / 'EDA' if name.startswith('eda') else root
    for ext in ['png','pdf']:
        fig.savefig(target/(name+'.'+ext),dpi=320)
    plt.close(fig)
def grouped(name,title,sub,x,series,unit):
    fig,(ax,)=start(title,sub)
    for i,(label,values) in enumerate(series.items()):
        bars=ax.bar(np.arange(len(x))+(i-.5)*.38,values,.35,label=label,color=palette[i])
        ax.bar_label(bars,fmt='%.2f',padding=4,fontsize=11)
    ax.set_xticks(range(len(x)),x)
    ax.set_ylabel(unit)
    ax.margins(y=.3)
    ax.legend(ncol=2,frameon=False,loc='upper right')
    save(fig,name)
months=read('monthly_counts_raw_vs_prep27')
assert months.prep27_rows.sum()==96998859
fig,(ax,)=start('Số bản ghi AIS theo tháng năm 2025','Đơn vị: triệu bản ghi. Một chuyến tàu có thể tạo nhiều bản ghi.')
for i,col in enumerate(['raw_rows','prep27_rows']):
    ax.plot(range(1,13),months[col]/1e6,'o-',lw=2.5,color=palette[i],label=['RAW_18','PREP_27'][i])
ax.set_xticks(range(1,13),[f'T{i}' for i in range(1,13)])
ax.set_ylim(0,26)
ax.legend(ncol=2,frameon=False)
save(fig,'eda01')
dist=read('sample_target_by_distance_prep27')
assert dist['count'].sum()==320000
grouped('eda02','Khoảng cách đến bến và thời gian còn lại','Mẫu 320.000 bản ghi PREP_27. Khoảng cách tính bằng hải lý.',
        ['[0, 25)','[25, 100)','[100, 250)','[250, 800)','Từ 800'],{'Trung vị':dist['median'],'Trung bình':dist['mean']},'Giờ')
for name,key,codes,title in [('eda03','vessel_type',[70,80,71,79,89],'Cơ cấu bản ghi theo mã loại tàu'),
                             ('eda04','status',[0,5,1,3],'Cơ cấu bản ghi theo trạng thái AIS')]:
    frame=read(key+('s' if name=='eda03' else '')+'_raw_vs_prep27').set_index(key)
    series={}
    for col,total,group in [('raw_count',208622888,'RAW_18'),('prep27_count',96998859,'PREP_27')]:
        assert frame[col].sum()==total
        vals=frame.loc[codes,col]/total*100
        series[group]=[*vals,100-vals.sum()]
    grouped(name,title,'Năm 2025. Tỷ trọng tính riêng trên tổng số bản ghi của từng phiên bản.',
            [f'Mã {i}' for i in codes]+['Khác'],series,'Tỷ trọng (%)')
H=['H1_LE_24h','H2a_24_48h','H2b_48_72h','H3_72_168h','H4_GT_168h']
labels=['H1 [0,24]','H2a (24,48]','H2b (48,72]','H3 (72,168]','H4 >168']
a=read('eda05').pivot(index='Quarter',columns='Horizon',values='Count')[H]
assert a.sum(axis=1).tolist()==[18486710,27906228,26413447,24192474]
a.loc['Cả năm']=a.sum()
a=a.div(a.sum(axis=1),axis=0)*100
fig,(ax,)=start('Thời gian còn lại đến khi cập bến theo quý','PREP_27 năm 2025 | 96.998.859 bản ghi | Tỷ trọng (%) theo từng khoảng giờ',width=11)
fig.subplots_adjust(top=.68)
for i,h in enumerate(H):
    bars=ax.barh(a.index,a[h],left=a.iloc[:,:i].sum(axis=1),color=palette[i],label=labels[i],height=.72)
    ax.bar_label(bars,label_type='center',fmt='%.1f',color='white' if i in [0,1,4] else '#102e41',weight='bold',fontsize=11)
ax.invert_yaxis()
ax.grid(False)
ax.set_xlim(0,100)
ax.legend(ncol=5,loc='lower center',bbox_to_anchor=(.5,1),fontsize=10,frameon=False)
save(fig,'eda05')
m=read('eda06')
grouped('eda06','Bản ghi thiếu ít nhất một trường theo quý','Năm 2025 | Tỷ lệ thiếu = 100% trừ độ đầy đủ cấp bản ghi theo DAMA.',m.Scope,{'RAW_18':m.RAW_18,'PREP_27':m.PREP_27},'Tỷ lệ (%)')
d=read('fig3_delta')
c=read('fig3_C0_C3_All')
fig,(ax,)=start(
    'CatBoost | Thay đổi MAE theo 5 khoảng so với cấu hình đối chứng',
    'Bảng nhiệt: nguồn benchmark_5horizons_mean_std.csv (pre-RTMA 2026-12-10; không trộn bảng 09_/10_ mới).',
    height=9.4,width=12.4
)
fig.text(.04,1-1.08/9.4,'Đơn vị: giờ (số âm = MAE giảm). M2 so với V0, M6 so với V0c, các dòng khác so với B0 cùng nguồn. (*) Cấu hình có RTMA.',fontsize=10.5,color='#42637a')
fig.subplots_adjust(left=.24,right=.96,top=1-1.45/9.4,bottom=.24)
ax.grid(False)
v=d[H].to_numpy()
ax.imshow(v,cmap='RdBu_r',vmin=-14,vmax=14,aspect='auto')
ax.set_xticks(range(5),labels)
rtma_rows={'RTMA_32','C2_Plus_M4_M8','C3_Full_Log1p'}
ylabels=[(f'M{i+1}  {x}' if i<8 else x)+(' *' if x in rtma_rows else '') for i,x in enumerate(d.Variant)]
ax.set_yticks(range(11),ylabels)
for (i,j),z in np.ndenumerate(v):
    ax.text(j,i,f'{z:+.2f}' if abs(z)>.005 else '0.00',ha='center',va='center',color='white' if abs(z)>7 else '#112940')
fig.text(.04,.145,'Đối chiếu sau RTMA q1-q4 (tách nguồn riêng, bảng 09_/10_ & combined_3seed_mean_std.csv, PR #40 / 0d54634):',weight='bold',fontsize=11)
for i,r in c.iterrows():
    fig.text(.04+i*.235,.095,f'{r.Variant[:2]} vs C0 (All): {r.Delta_C0:+.2f} h',fontsize=12.5,color=teal,weight='bold')
fig.text(.04,.045,'(*) Delta vs B0 cùng nguồn 09_/10_ sau RTMA q1-q4:  M4 (All +0.16, <=168h -0.19, >168h +1.57 h)  |  C2 (-2.60, -1.04, -8.34 h)  |  C3 (-2.21, -3.40, +2.42 h)',fontsize=10.2,color='#42637a')
save(fig,'fig3')
from generate_buoc4_fig5_fig6 import draw_fig6
draw_fig6()
a=read('m7plus')
assert len(a)==105 and not a.duplicated(['Variant','Model','Stratum']).any()
summary=a.groupby(['Variant','Stratum']).mean(numeric_only=True)
summary.to_csv(data/'m7plus_7models_mean.csv')
fig,axes=start('M7+ | Độ bao phủ, độ rộng và chi phí cầu bến','Trung bình đều 7 mô hình theo thời gian còn lại (giờ). Đường ngang tại 90% là mục tiêu bao phủ.',3,10,11)
fig.subplots_adjust(top=.82)
for ax,col,title in zip(axes,summary.columns,['PICP (%)','MPIW (giờ)','Chi phí (USD)']):
    for i,(variant,part) in enumerate(summary.groupby(level=0)):
        vals=part.droplevel(0).loc[H,col]
        ax.plot(labels,vals,marker=['o','s','^'][i],lw=2.2,ls=['-','--','-'][i],color=[blue,teal,rust][i],label=variant)
    ax.set_ylabel(title)
    ax.ticklabel_format(axis='y',style='plain')
axes[0].axhline(90,color='#777777',ls=':')
axes[0].legend(ncol=3,loc='lower center',bbox_to_anchor=(.5,1.05),fontsize=11,frameon=False)
save(fig,'fig9_m7plus_7models')
