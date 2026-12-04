"""验证 FalkorDB 容器可用：写入中文节点/关系，再回读查询。

前置:
    docker compose up -d falkordb

用法:
    .venv/bin/python local-demo/falkordb_demo.py
"""

from semantica.graph_store.falkordb_store import FalkorDBStore

GRAPH_NAME = "demo_kg"


def main() -> None:
    store = FalkorDBStore(host="localhost", port=6379, graph_name=GRAPH_NAME)
    store.connect()
    graph = store.select_graph(GRAPH_NAME)

    # 重建演示图（幂等：先清旧数据）
    graph.query("MATCH (n) DETACH DELETE n")

    graph.query("""
        CREATE (p:Person {id: 'zhangwei', name: '张伟', title: '创始人'})
        CREATE (o:Organization {id: 'huawei', name: '华为技术有限公司', city: '深圳'})
        CREATE (c:Concept {id: 'kg', name: '知识图谱'})
        CREATE (t:Technology {id: 'falkordb', name: 'FalkorDB'})
        CREATE (p)-[:`创立`]->(o)
        CREATE (o)-[:`研发`]->(t)
        CREATE (t)-[:`支撑`]->(c)
    """)

    rows = graph.query(
        "MATCH (src)-[r]->(dst) RETURN src.name, type(r), dst.name"
    ).result_set
    print(f"图 {GRAPH_NAME!r} 中共 {len(rows)} 条关系:")
    for src, rel, dst in rows:
        print(f"  ({src}) -[{rel}]-> ({dst})")

    count = graph.query("MATCH (n) RETURN count(n) AS n").result_set
    print(f"节点总数: {count[0][0]}")
    store.close()


if __name__ == "__main__":
    main()
