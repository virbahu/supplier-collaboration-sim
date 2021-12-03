import numpy as np
def simulate(n_periods=52, demand_mu=100, demand_sig=15, seed=42):
    rng=np.random.default_rng(seed)
    demand=np.maximum(rng.normal(demand_mu,demand_sig,n_periods),0)
    def run_chain(shared_info=False):
        inv=[200]; orders=[]; stockouts=0; total_cost=0
        for t in range(n_periods):
            d=demand[t]
            if shared_info:
                forecast=np.mean(demand[max(0,t-8):t+1]) if t>0 else demand_mu
                order=max(0,forecast*1.1-inv[-1]+demand_mu*2)
            else:
                recent=orders[-4:] if orders else [demand_mu]
                forecast=np.mean(recent)*1.3
                order=max(0,forecast-inv[-1]+demand_mu*3)
            orders.append(order)
            new_inv=inv[-1]+order-d
            if new_inv<0: stockouts+=1; total_cost+=abs(new_inv)*50
            total_cost+=max(new_inv,0)*0.5
            inv.append(max(new_inv,0))
        return {"total_cost":round(total_cost,0),"stockouts":stockouts,
                "avg_inventory":round(np.mean(inv),0),"order_variance":round(np.var(orders),0)}
    no_share=run_chain(False); shared=run_chain(True)
    saving=round((no_share["total_cost"]-shared["total_cost"])/no_share["total_cost"]*100,1)
    return {"without_sharing":no_share,"with_sharing":shared,"cost_savings_pct":saving}
if __name__=="__main__":
    r=simulate()
    print(f"Without sharing: cost=${r['without_sharing']['total_cost']:,}")
    print(f"With sharing:    cost=${r['with_sharing']['total_cost']:,}")
    print(f"Savings: {r['cost_savings_pct']}%")
