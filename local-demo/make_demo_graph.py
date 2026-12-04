"""生成 Explorer 演示图：中文内容的知识图谱，保存为 demo_graph.json。

用法:
    .venv/bin/python local-demo/make_demo_graph.py
"""

from pathlib import Path

from semantica.context import ContextGraph


def main() -> None:
    graph = ContextGraph()

    # 人物
    graph.add_node("zhangwei", "person", content="张伟", 公司="华为技术有限公司")
    graph.add_node("likun", "person", content="李坤", 公司="北京大学")
    graph.add_node("chenjing", "person", content="陈静", 公司="智源研究院")

    # 机构
    graph.add_node("huawei", "organization", content="华为技术有限公司", 城市="深圳")
    graph.add_node("pku", "organization", content="北京大学", 城市="北京")
    graph.add_node("biaiyuan", "organization", content="智源研究院", 城市="北京")

    # 技术与概念
    graph.add_node("kg", "concept", content="知识图谱")
    graph.add_node("nlp", "concept", content="自然语言处理")
    graph.add_node("falkordb", "technology", content="FalkorDB 图数据库")
    graph.add_node("semantica", "technology", content="Semantica 语义基础设施")

    graph.add_node("beijing", "location", content="北京")
    graph.add_node("shenzhen", "location", content="深圳")

    # 关系
    graph.add_edge("zhangwei", "huawei", "创立")
    graph.add_edge("likun", "pku", "任职于")
    graph.add_edge("chenjing", "biaiyuan", "任职于")
    graph.add_edge("huawei", "shenzhen", "位于")
    graph.add_edge("pku", "beijing", "位于")
    graph.add_edge("biaiyuan", "beijing", "位于")
    graph.add_edge("semantica", "kg", "构建")
    graph.add_edge("kg", "falkordb", "存储于")
    graph.add_edge("kg", "nlp", "依赖")
    graph.add_edge("chenjing", "kg", "研究")
    graph.add_edge("likun", "nlp", "研究")

    out = Path(__file__).resolve().parent / "demo_graph.json"
    graph.save_to_file(str(out))
    stats = graph.stats()
    print(f"已保存 {out}")
    print(f"节点 {stats['node_count']} 个，边 {stats['edge_count']} 条")


if __name__ == "__main__":
    main()
