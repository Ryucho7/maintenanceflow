"""합성 설비의 시계열 특징으로 Isolation Forest 경로 길이를 계산한다."""
import json,math
from functools import lru_cache
from importlib.resources import files


@lru_cache
def forest():
    return json.loads(files("service_data").joinpath("forest.json").read_text())


def correction(n):
    """같은 잎에 여러 표본이 남으면 기대 탐색 길이를 더한다."""
    if n<=2:
        return max(0,n-1)
    return 2*(math.log(n-1)+.5772156649015329)-2*(n-1)/n


def anomaly(values):
    """각 트리의 경로를 평균내 정상 표본 수로 정규화한다."""
    model=forest()
    depths=[]
    for tree in model["trees"]:
        i=depth=0
        while tree[i][0]>=0:
            feature,threshold,left,right,_=tree[i]
            i=left if values[feature]<=threshold else right
            depth+=1
        depths.append(depth+correction(tree[i][4]))
    return round(2**(-sum(depths)/len(depths)/correction(model["samples"])),5)


def diagnose(window):
    """최근 온도, 진동 평균과 진동 증가량으로 정비 우선순위를 산출한다."""
    if len(window)<4:
        raise ValueError("관측 부족")
    score=anomaly([window[-1][0],sum(x[1] for x in window[-4:])/4,window[-1][1]-window[-4][1]])
    return dict(score=score,stop=score>=forest()["threshold"],
                service="즉시 정비" if score>=forest()["threshold"] else "다음 교대 점검")
