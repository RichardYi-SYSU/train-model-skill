# 列车车型查询 Skill

一个能够通过车次查询列车型号的 skill。

## 功能
- 输入车次，返回该车次近期使用的车型（基于 rail.re 数据）
- 查询失败时提供清晰的失败原因

## 目录结构
- train-model-info/
  Skill 本体
- train-model-info/SKILL.md
  触发条件与使用流程
- train-model-info/scripts/lookup_train_model.py
  车次查询脚本

## 使用示例
```bash
python train-model-info/scripts/lookup_train_model.py G1
```

## 数据来源
- https://rail.re
- https://api.rail.re
