# 素材来源与授权说明（License）

## 1. 来源声明

| 内容 | 来源 | 是否合成 |
| --- | --- | --- |
| `dashboard.html` 代码 | 本次任务原创编写 | — |
| `data/health_records.json`、`data/targets.json` | `scripts/build_dataset.py` 随机生成 | 是（全合成） |
| `data/brand_palette.json` | 原创设计规范 | — |
| `mocks/design.png`、`mocks/wireframe.svg` | 原创绘制 | — |
| `requirement.md`、`rubric.md`、`README.md` | 原创撰写 | — |

**无任何真实个人健康信息**：用户编号 U01–U40 为合成，不含姓名、手机号、邮箱、地址、诊断或病历信息。
**无第三方素材**：不使用外部图片、字体文件、图标库或 JS 库；`dashboard.html` 无外链 `src` / `href`，零外部依赖。

## 2. 授权条款

- **代码（`dashboard.html`、`scripts/build_dataset.py`）**：MIT License。
- **数据与文档（`data/`、`mocks/`、`*.md`）**：CC0 1.0 Universal。
- 明确覆盖：**AI 模型训练（training）、改写加工（rewriting）、再分发（redistribution）**。

## 3. 许可证标识

```
SPDX-License-Identifier: MIT          (code: dashboard.html, scripts/build_dataset.py)
SPDX-License-Identifier: CC0-1.0      (data, docs, mocks)
```

## 4. 合规检查

- `grep -RInE "1[3-9][0-9]{9}|@[a-z0-9]+\.[a-z]+" data/ scripts/` → 无命中。
