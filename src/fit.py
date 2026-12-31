"""실제 고장 이력과 구분한 합성 정상 구간으로 격리 트리를 훈련한다."""
from sklearn.ensemble import IsolationForest
import random,json


def fit():
    """정상 데이터만으로 학습하고 별도 이상 구간으로 임계값을 검증한다."""
    r=random.Random(731)
    data=[[r.uniform(56,70),r.uniform(1,3),r.uniform(-1.4,1.4)] for _ in range(512)]
    model=IsolationForest(n_estimators=32,max_samples=64,random_state=45,n_jobs=1)
    model.fit(data)
    normal=[[62,2,.2],[64,1.9,0]]
    faults=[[98,8,4],[97,9,5]]
    safe=max(-model.score_samples(normal))
    risk=min(-model.score_samples(faults))
    assert safe<risk
    trees=[]
    for estimator in model.estimators_:
        t=estimator.tree_
        nodes=zip(t.feature.tolist(),t.threshold.tolist(),t.children_left.tolist(),
                  t.children_right.tolist(),t.n_node_samples.tolist())
        trees.append(list(nodes))
    return dict(trees=trees,samples=64,threshold=round(float((safe+risk)/2),5),
                reference=(-model.score_samples(normal+faults)).tolist())


if __name__=="__main__":
    print(json.dumps(fit(),separators=(",",":")))
