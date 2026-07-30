智慧交通项目：路口车流量拥堵等级判定算法
功能：依据实时车流量判定拥堵等级，为信号灯配时提供决策支撑
"""

def judge_traffic_status(vehicle_num: int) -> str:
    if vehicle_num >= 80:
        return "严重拥堵，建议延长直行绿灯+警力现场疏导"
    elif vehicle_num >= 40:
        return "车流高峰缓行，小幅增加直行放行时长"
    elif vehicle_num >= 10:
        return "通行状态正常，现有信号配时无需调整"
    else:
        return "低流量空闲时段，缩短绿灯时长节约能耗"


if __name__ == "__main__":
    # 模拟多个路口实时监测数据
    road_data = [
        ("城市主干道", 95),
        ("学校周边路口", 46),
        ("小区内部支路", 17),
        ("环城辅路", 4)
    ]

    print("===== 智慧交通路网拥堵监测系统 =====")
    for road, count in road_data:
        res = judge_traffic_status(count)
        print(f"{road}：实时车辆{count}辆 → {res}")

