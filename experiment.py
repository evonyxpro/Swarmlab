import random,json
def simulate(seed=42,agents=5,size=20,steps=100,frontier=True):
    r=random.Random(seed)
    positions=[(r.randrange(size),r.randrange(size)) for _ in range(agents)]
    visited=set(positions); local=[{p} for p in positions]; revisits=0
    for _ in range(steps):
        for i,(x,y) in enumerate(positions):
            for j,p in enumerate(positions):
                if abs(p[0]-x)+abs(p[1]-y)<=2: local[i].update(local[j])
            options=[(a,b) for a,b in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)] if 0<=a<size and 0<=b<size]
            unseen=[p for p in options if p not in local[i]]
            p=r.choice(unseen if frontier and unseen else options)
            revisits+=p in visited
            positions[i]=p; visited.add(p); local[i].add(p)
    return dict(coverage=len(visited)/(size*size),revisits=revisits)
def experiment():
    return {name:{key:sum(run[key] for run in runs)/len(runs) for key in runs[0]} for name,mode in [('random_walk',False),('local_frontier',True)] for runs in [[simulate(seed=i,frontier=mode) for i in range(20)]]}
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
