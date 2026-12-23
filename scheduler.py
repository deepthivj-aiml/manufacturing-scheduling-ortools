"""Manufacturing scheduling with OR-Tools CP-SAT: assign jobs to machines, minimize makespan."""
from ortools.sat.python import cp_model
def schedule(jobs):
    m=cp_model.CpModel(); horizon=sum(d for _,d in jobs); starts={}; ends={}
    for name,d in jobs:
        s=m.NewIntVar(0,horizon,f"s_{name}"); e=m.NewIntVar(0,horizon,f"e_{name}")
        m.Add(e==s+d); starts[name]=s; ends[name]=e
    names=[n for n,_ in jobs]
    for i in range(len(names)):
        for j in range(i+1,len(names)):
            b=m.NewBoolVar(f"b{i}_{j}")
            m.Add(starts[names[j]]>=ends[names[i]]).OnlyEnforceIf(b)
            m.Add(starts[names[i]]>=ends[names[j]]).OnlyEnforceIf(b.Not())
    makespan=m.NewIntVar(0,horizon,"makespan")
    for n in names: m.Add(makespan>=ends[n])
    m.Minimize(makespan); solver=cp_model.CpSolver(); solver.Solve(m)
    return {n:(solver.Value(starts[n]),solver.Value(ends[n])) for n in names}, solver.Value(makespan)
if __name__=="__main__":
    print(schedule([("cut",3),("weld",5),("paint",2),("inspect",1)]))
