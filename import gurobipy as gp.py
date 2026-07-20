import gurobipy as gp

def test_gurobi():
    """最小模型验证Gurobi全链路是否正常。"""
    print("gurobipy version:", gp.__version__)

    # 创建模型
    m = gp.Model("test")

    # 添加变量：x是binary决策变量，y是连续变量
    x = m.addVar(vtype=gp.GRB.BINARY, name="x")
    y = m.addVar(lb=0, vtype=gp.GRB.CONTINUOUS, name="y")

    # 添加约束：x + y <= 10
    m.addConstr(x + y <= 10, "c0")

    # 设置目标：最大化 y
    m.setObjective(y, gp.GRB.MAXIMIZE)

    # 求解（OutputFlag=1显示日志，=0静默）
    m.setParam("OutputFlag", 1)
    m.optimize()

    # 检查结果
    if m.Status == gp.GRB.OPTIMAL:
        print(f"Status: OPTIMAL")
        print(f"x = {x.X}")      # 预期 0.0
        print(f"y = {y.X}")      # 预期 10.0
        print(f"Obj = {m.ObjVal}")  # 预期 10.0
        return True
    else:
        print(f"FAILED. Status: {m.Status}")
        return False

if __name__ == "__main__":
    success = test_gurobi()
    print("\n✅ 环境正常" if success else "\n❌ 环境异常，排查上述报错")