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

H=['H1_LE_24h','H2a_24_48h','H2b_48_72h','H3_72_168h','H4_GT_168h']
labels=['H1 [0,24]','H2a (24,48]','H2b (48,72]','H3 (72,168]','H4 >168']

def draw_fig6():
    f=read('fig6')

    fig,axes=start('Sai số dự báo và tỷ lệ dự báo lệch tối đa 3 giờ','Fold 3, seed 42 | Khoảng thời gian tính bằng giờ. Mỗi cấu hình dùng tập đánh giá riêng.',2,8,12)
    fig.subplots_adjust(top=.77)
    for ax,col,title in zip(axes,['MAE_hours','Within_3h_pct'],['MAE (giờ, thang log)','Tỷ lệ (%)']):
        for i,((variant,model),g) in enumerate(f.groupby(['Variant','Model'])):
            vals=g.set_index('Horizon').loc[H,col]
            if col=='MAE_hours':ax.set_yscale('log')
            bars=ax.bar(np.arange(5)+(i-1)*.28,vals,.255,label=variant+' '+model,color=[blue,teal,rust][i])
            ax.bar_label(bars,fmt='%.2f',fontsize=9,padding=4)
        ax.set_xticks(range(5),labels)
        ax.set_ylabel(title)
        ax.margins(y=.23)
    axes[0].set_ylim(1,2000)
    axes[0].legend(ncol=3,loc='lower center',bbox_to_anchor=(.5,1.06),frameon=False)
    save(fig,'fig6')


def draw_fig5(predictions):
    import zipfile
    fold=read('fig6')
    from io import BytesIO
    root = predictions
    def load_prediction(filename):
        paths = list(root.rglob('seed_42/'+filename))
        if paths:
            return pd.read_parquet(paths[0],columns=['y_true','y_pred'])
        for path in root.rglob('*.zip'):
            with zipfile.ZipFile(path) as z:
                for item in z.namelist():
                    if item.endswith('seed_42/'+filename):
                        return pd.read_parquet(BytesIO(z.read(item)),columns=['y_true','y_pred'])
        raise FileNotFoundError('Cần gắn output chứa seed_42/'+filename)

    files = {('B0','CatBoost'):'00_baseline_b0_Fold_3_CatBoost.parquet',
             ('C3_Full_Log1p','XGBoost'):'combined_modules_c3_full_log1p_Fold_3_XGBoost.parquet'}
    errors = {}
    for key,filename in files.items():
        df = load_prediction(filename).astype(float)
        assert np.isfinite(df.values).all() and df.y_true.min()>=0
        bins = np.searchsorted([24,48,72,168],df.y_true)
        errors[key] = [(df.y_pred-df.y_true).to_numpy()[bins==i] for i in range(5)]
    fig,axes = plt.subplots(2,3,figsize=(15,8),layout='constrained')
    rows=[]
    for i,ax in enumerate(axes.flat[:5]):
        bounds=np.quantile(np.concatenate([e[i] for e in errors.values()]),[.01,.99])
        edges=np.linspace(*bounds,81)
        for j,((variant,model),groups) in enumerate(errors.items()):
            err=groups[i]
            ref=fold[(fold.Variant==variant)&(fold.Model==model)&(fold.Horizon==H[i])].iloc[0]
            mae=np.abs(err).mean()
            assert len(err)==ref.N and np.isclose(mae,ref.MAE_hours,atol=.001), (variant,H[i],len(err),mae,ref)
            freq,_=np.histogram(err,bins=edges)
            ax.stairs(100*freq/len(err),edges,color=colors[j],label=variant+' '+model)
            rows.append([variant,model,H[i],len(err),mae,err.mean(),np.median(err),100*(1-freq.sum()/len(err))])
        ax.axvline(0,ls=':',color='gray')
        ax.set(title=labels[i],xlabel='Dự báo - thực tế (giờ)',ylabel='Tỷ lệ mỗi khoảng (%)')
    axes.flat[5].axis('off')
    axes.flat[5].legend(*axes.flat[0].get_legend_handles_labels(),loc='center')
    fig.suptitle('Phân bố sai số có dấu | Fold 3, seed 42 | Hiển thị P1-P99 gộp')
    pd.DataFrame(rows,columns=['Variant','Model','Horizon','N','MAE','Bias','Median','Outside_pct']).to_csv(data/'fig5.csv',index=False)
    save(fig,'fig5')

if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('predictions',type=Path,help='Folder containing seed_42 prediction files')
    draw_fig5(parser.parse_args().predictions)
    draw_fig6()
