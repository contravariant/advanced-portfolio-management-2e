#!/usr/bin/env python3
"""Reproduce synthetic illustrations for Sources of Alpha.

Run: python3 /absolute/path/to/synthesis_astra/calculations.py
Requirements: Python >=3.9, numpy, matplotlib. No network or market data.
Writes numerical_results.json, figures/capture.pdf, figures/transfer.pdf.
These exact model and Monte Carlo checks are not an empirical backtest.
Monte Carlo standard errors refer only to iid simulated draws.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SEED, N = 20261126, 200_000
ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / 'figures'


def exact_capture(q0,p,l0,l1,base=80.,spread=40.):
    l0,l1=np.asarray(l0,dtype=float),np.asarray(l1,dtype=float)
    assert l0.shape==l1.shape and np.all(l0>=0) and np.all(l1>=0)
    np.testing.assert_allclose([l0.sum(),l1.sum()],1.,atol=1e-14)
    probq=(1-q0)*l0+q0*l1
    assert np.all(probq>0)
    posterior=q0*l1/probq
    probp=(1-p)*l0+p*l1
    variance=np.dot(probq,(posterior-q0)**2)
    chi=variance/(q0*(1-q0))
    gain=spread*(np.dot(probp,posterior)-q0)
    np.testing.assert_allclose(np.dot(probq,posterior),q0,atol=1e-14)
    np.testing.assert_allclose(gain,chi*spread*(p-q0),atol=2e-14)
    assert -1e-14<=chi<=1+1e-14
    return dict(q0=q0,p=p,base=base,spread=spread,likelihood_given_0=l0.tolist(),
                likelihood_given_1=l1.tolist(),posterior=posterior.tolist(),
                reference_signal_prob=probq.tolist(),analyst_signal_prob=probp.tolist(),
                chi=float(chi),initial_price=base+spread*q0,
                expected_exit_price=float(base+spread*q0+gain),expected_gain=float(gain),
                terminal_valuation_edge=spread*(p-q0),identity_error=float(gain-chi*spread*(p-q0)))


def from_correlations(a,b,r):
    scale=np.sqrt((1-a*a)*(1-b*b))
    delta=r-a*b
    assert np.linalg.eigvalsh([[1,a,r],[a,1,b],[r,b,1]]).min()>=-1e-12
    return {k:float(v) for k,v in dict(a=a,b=b,r=r,product=a*b,Delta=delta,
                                      q=delta/scale,tau=r/(a*b),residual_scale=scale).items()}


def analytic_transfer(cw=1.,cn=0.,veta=0.):
    vw,vn,ve=.25,.75,2.765625
    vf=cw*cw*vw+cn*cn*vn+veta
    return from_correlations((cw*vw+cn*vn)/np.sqrt(vf*(vw+vn)),
                             vn/np.sqrt((vw+vn)*(vn+ve)),cn*vn/np.sqrt(vf*(vn+ve)))


def pearson_influence(x,y):
    x=(x-x.mean())/x.std(ddof=0)
    y=(y-y.mean())/y.std(ddof=0)
    r=np.mean(x*y)
    return float(r),x*y-.5*r*(x*x+y*y)


def sample_transfer(f,s,y):
    a,ia=pearson_influence(f,s)
    b,ib=pearson_influence(s,y)
    r,ir=pearson_influence(f,y)
    result=from_correlations(a,b,r)
    d,q,tau=result['residual_scale'],result['q'],result['tau']
    influence=dict(a=ia,b=ib,r=ir,product=b*ia+a*ib,Delta=ir-b*ia-a*ib,
                   q=(-b/d+q*a/(1-a*a))*ia+(-a/d+q*b/(1-b*b))*ib+ir/d,
                   tau=-tau*ia/a-tau*ib/b+ir/(a*b))
    result['mc_se']={k:float(v.std(ddof=1)/np.sqrt(len(v))) for k,v in influence.items()}
    return result,influence


def capture_figure(rows):
    accuracy=np.linspace(.5,1,301)
    chi=(2*accuracy-1)**2
    fig,ax=plt.subplots(2,1,figsize=(6.4,5.5),sharex=True,constrained_layout=True)
    ax[0].plot(accuracy,chi,color='#164b72',lw=2)
    ax[0].scatter([r['accuracy'] for r in rows],[r['chi'] for r in rows],color='#164b72',s=30,zorder=3)
    ax[0].set_ylabel(r'Capture coefficient $\chi$')
    ax[0].set_ylim(-.03,1.05)
    ax[0].set_title('Exact binary-signal illustration',loc='left',weight='bold')
    ax[1].plot(accuracy,6*chi,color='#a84b21',lw=2)
    ax[1].scatter([r['accuracy'] for r in rows],[r['expected_gain'] for r in rows],color='#a84b21',s=30,zorder=3)
    ax[1].set_ylabel('Expected exit gain ($ per share)')
    ax[1].set_xlabel(r'Symmetric signal accuracy $a_Z$')
    ax[1].set_ylim(-.2,6.3)
    ax[1].annotate('$1.50 gain at 75% accuracy',xy=(.75,1.5),xytext=(.60,4.3),
                   arrowprops=dict(arrowstyle='->',color='#666666'),fontsize=9)
    for panel in ax:
        panel.grid(alpha=.2)
        panel.spines[['top','right']].set_visible(False)
    fig.savefig(FIGURES/'capture.pdf',metadata={'CreationDate':None,'ModDate':None})
    plt.close(fig)


def transfer_figure(rows):
    fig,ax=plt.subplots(figsize=(6.5,4.6),constrained_layout=True)
    colors=['#164b72','#a84b21','#397b55','#7b5894']
    offsets=[(9,10),(-118,-20),(-2,17),(7,-24)]
    for row,color,offset in zip(rows,colors,offsets):
        a,r=row['analytic']['a'],row['analytic']['r']
        am,rm=row['monte_carlo']['a'],row['monte_carlo']['r']
        ax.scatter(a,r,s=92,facecolors='none',edgecolors=color,linewidths=1.8,zorder=4)
        ax.scatter(am,rm,s=40,marker='x',color=color,linewidths=1.4,zorder=5)
        ax.annotate(row['figure_label'],xy=(a,r),xytext=offset,textcoords='offset points',fontsize=9,color=color)
    ax.scatter([],[],s=80,facecolors='none',edgecolors='#333333',label='Analytic')
    ax.scatter([],[],s=35,marker='x',color='#333333',label='Monte Carlo (200,000 draws)')
    ax.axhline(0,color='#888888',lw=.8)
    ax.set(xlabel=r'KPI forecasting correlation $\mathrm{Corr}(F,S)$',
           ylabel=r'Return correlation $\mathrm{Corr}(F,Y)$',xlim=(.17,.83),ylim=(-.035,.19))
    ax.set_title('Forecast accuracy and return content',loc='left',weight='bold')
    ax.legend(loc='upper left',frameon=False,fontsize=9)
    ax.grid(alpha=.18)
    ax.spines[['top','right']].set_visible(False)
    fig.savefig(FIGURES/'transfer.pdf',metadata={'CreationDate':None,'ModDate':None})
    plt.close(fig)


def main():
    FIGURES.mkdir(exist_ok=True)
    crng,trng=[np.random.default_rng(s) for s in np.random.SeedSequence(SEED).spawn(2)]
    capture=[]
    for accuracy in [.5,.6,.75,.9,1.]:
        row=exact_capture(.5,.65,[accuracy,1-accuracy],[1-accuracy,accuracy])
        row['accuracy']=accuracy
        np.testing.assert_allclose(row['chi'],(2*accuracy-1)**2,atol=1e-14)
        capture.append(row)
    asymmetric=exact_capture(.3,.55,[.6,.3,.1],[.1,.3,.6])
    theta=crng.random(N)<.65
    correct=crng.random(N)<.75
    signal=np.where(correct,theta,~theta)
    posterior=np.where(signal,.75,.25)
    gains=80+40*posterior-100
    exact_gain=capture[2]['expected_gain']
    mc_gain=float(gains.mean())
    mc_se=float(gains.std(ddof=1)/np.sqrt(N))
    exact_se=float(np.sqrt(np.dot(capture[2]['analyst_signal_prob'],
                     (40*np.array(capture[2]['posterior'])-20-exact_gain)**2)/N))
    capture_mc=dict(accuracy=.75,expected_gain_exact=exact_gain,mean_gain=mc_gain,
                    mc_se=mc_se,exact_mc_se=exact_se,
                    difference_in_mc_standard_errors=(mc_gain-exact_gain)/mc_se,
                    interpretation='iid simulation error; not uncertainty about market returns')
    w=trng.normal(scale=.5,size=N)
    news=trng.normal(scale=np.sqrt(.75),size=N)
    epsilon=trng.normal(scale=np.sqrt(2.765625),size=N)
    eta=trng.normal(size=N)
    surprise,reaction=w+news,news+epsilon
    specs=[('pure_whisper',r'$F=W$',1.,0.,0.),
           ('news_signal',r'$F=W+0.2N$',1.,.2,0.),
           ('noisy_whisper_high',r'$F=W+\eta$, $\mathrm{Var}(\eta)=0.75$',1.,0.,.75),
           ('noisy_whisper_low',r'$F=W+\eta$, $\mathrm{Var}(\eta)=0.25$',1.,0.,.25)]
    transfer,influences=[],[]
    for name,label,cw,cn,veta in specs:
        simulation,influence=sample_transfer(cw*w+cn*news+np.sqrt(veta)*eta,surprise,reaction)
        transfer.append(dict(name=name,figure_label=label,weight_w=cw,weight_n=cn,eta_variance=veta,
                             analytic=analytic_transfer(cw,cn,veta),monte_carlo=simulation))
        influences.append(influence)
    paired=[]
    for j in range(1,len(transfer)):
        differences={}
        for metric in ['a','r','q','Delta','tau']:
            differences[metric]=dict(
                analytic_difference=transfer[j]['analytic'][metric]-transfer[0]['analytic'][metric],
                mc_difference=transfer[j]['monte_carlo'][metric]-transfer[0]['monte_carlo'][metric],
                paired_mc_se=float((influences[j][metric]-influences[0][metric]).std(ddof=1)/np.sqrt(N)))
        paired.append(dict(model=transfer[j]['name'],baseline=transfer[0]['name'],differences=differences))
    diagnostics=from_correlations(.435,.44,.016)
    strata=[from_correlations(.9,.1,.09),from_correlations(.1,.9,.09)]
    pooled=from_correlations(.5,.5,.09)
    np.testing.assert_allclose(pooled['tau'],.36,atol=1e-14)
    np.testing.assert_allclose([s['q'] for s in strata],0,atol=1e-14)
    output=dict(description='Synthetic model checks; no market data or empirical backtest',seed=SEED,N=N,
                random_generator='numpy default_rng, SeedSequence(seed).spawn(2)',
                transfer_parameters=dict(var_w=.25,var_news=.75,var_epsilon=2.765625,reaction_loading=1.),
                binary_capture=capture,asymmetric_three_signal_capture=asymmetric,
                binary_capture_monte_carlo=capture_mc,transfer=transfer,transfer_paired_monte_carlo=paired,
                reported_diagnostics=diagnostics,composition_example=dict(stratum_weights=[.5,.5],
                  within_stratum_standardized=True,strata=strata,pooled=pooled))
    (ROOT/'numerical_results.json').write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
    capture_figure(capture)
    transfer_figure(transfer)
    print(f'Synthetic checks: seed={SEED}, N={N:,}; no empirical validation.')
    print('Binary capture (accuracy, chi, expected dollar gain):')
    for row in capture:
        print(f"  {row['accuracy']:.2f}  {row['chi']:.6f}  {row['expected_gain']:.6f}")
    print(f'Capture Monte Carlo: {mc_gain:.6f} (MC SE {mc_se:.6f}); exact {exact_gain:.6f}.')
    print(f"Three-signal check: chi={asymmetric['chi']:.9f}, gain={asymmetric['expected_gain']:.9f}.")
    print('Transfer analytical (a, b, r, q, Delta, tau):')
    for row in transfer:
        values='  '.join(f"{row['analytic'][k]:.6f}" for k in ['a','b','r','q','Delta','tau'])
        print(f"  {row['name']}: {values}")
    print(f"Reported diagnostics: Delta={diagnostics['Delta']:.7f}, q={diagnostics['q']:.7f}, tau={diagnostics['tau']:.7f}.")
    print(f"Composition example: pooled tau={pooled['tau']:.2f}; each stratum tau=1.")
    print('Wrote numerical_results.json and figures/capture.pdf, figures/transfer.pdf.')

if __name__=='__main__':
    main()
