[![Sky Tablet](docs/repository-banner.svg)](https://sky-tablet.vercel.app/)

# Sky Tablet — Project Genesis

**探索文明，以证据检验假设。**

> English: [README.md](README.md)

## 初次访问

Sky Tablet 是 Project Genesis 的历史研究与教育网站，提供互动数值实验。可先使用地球—金字塔几何计算器，改变尺寸或比例并比较计算结果，再独立查阅历史资料。数值相近并不能证明古人的设计意图。

[探索 Project Genesis](https://sky-tablet.vercel.app/) · [研究章程](docs/PROJECT-GENESIS.md) · [电影级旅程](https://sky-tablet.vercel.app/heritage.html)

**当前边界：** 探索性假设并非已确立的科学发现；商业概念不是可购买的产品。

[浏览完整作品集](https://github.com/AndrewLamSingapore/AndrewLamSingapore/blob/main/README.zh-CN.md#精选项目)。


**文明的考古。现实的架构。**

一个使命，三翼对齐：独立研究、沉浸式教育体验，以及处于资质验证中的使命对齐商业。科学假设并非已确立的发现。统一的 V1–V7 网站发布在规范域名。其 2026 年 12 月 3 日独立公开审计通过 29/29 项检查，包括只读 API 响应。它不是交易商店，也非独立验证的科学。

[研究章程](docs/PROJECT-GENESIS.md) · [演化与评估](docs/GENESIS-EVOLUTION.md) · [Sky Tablet](https://sky-tablet.vercel.app/) · [原始电影级旅程](https://sky-tablet.vercel.app/heritage.html)

研究从探索性的地球—金字塔计算器开始；体验复用电影级旅程、Interpretation Lens、六十进制、乌尔皇室游戏与来源资料库。商业概念仅作教育用途且不可购买。通用零售保留在[商业归档](https://github.com/AndrewLamSingapore/sky-tablet/tree/archive/commerce-20261202)；原始电影级源码保留在[电影级归档](https://github.com/AndrewLamSingapore/sky-tablet/tree/archive/cinematic-20261202)。

## 公开验证路径

[作品集公开信任中心](https://authority-engine-app.vercel.app/about#trust) · [带日期的公开浏览器审计历史](https://github.com/AndrewLamSingapore/authority-engine/actions/workflows/live-public-browser-evidence.yml) · [生态证据档案](https://github.com/AndrewLamSingapore)。

Authority Engine 的在线浏览器证据流水线使用 Chromium 与 WebKit 捕获其公开生产界面。其固定导航与定期检查记录在 [PR #181](https://github.com/AndrewLamSingapore/authority-engine/pull/181)。这些链接是共享的发现路径，并非声称本仓库的最新部署修订已通过该流水线测试。请分别检查所属项目的源码、当前 CI 与部署。不转移任何私有数据、运行时权限或产品所有权。

## 工作原理 —— 公开引擎与证据

**Project Genesis —— 证据登记册、科学图谱、观测站、研究 API、云工程、免费学习与资质验证中的藏品。**

**决策/数据流：** 公开来源 → SQLite 约束 → 类型化图谱与数值模型 → 生成 HTML/JSON → 学习与修正。

**查看实现：** [登记册](labs/evidence/registry.py)、[图谱](labs/evidence/graph.py)、[天文](labs/observatory/model.py)、[API](labs/api/server.py)、[恢复](labs/operations/operations.py)、[图谱集](labs/atlas/atlas.py)、[教育](labs/education/education.py)、[公开生成器](labs/public/publish.py)。

**复现并理解其边界：** 运行 `npm run check` 与 `npm run test:browser`。V1–V7 发布包含 59 项研究测试；扩展图谱 38 个节点、32 条边。固定星图模型并非历史重建。不声称任何独立发现、Azure 部署、合格产品或经验证的在线编排。

[公开 CI 历史](https://github.com/AndrewLamSingapore/sky-tablet/actions)。源码、自动化检查、在线部署与独立现实结果是不同的事物。公开源码可供审查；密钥、私有记录与认证运行时内容保持受保护。AI 辅助开发并不等同于无人辅助的原创声明。

## 探索公开研究与教育计划

已发布的 V1–V7 版本包含证据登记册、版本化科学图谱、观测站、只读研究 API、恢复/容器练习、七计划图谱集与免费学习版。从[可读的 Operation 43,200 版与学习计划](docs/GENESIS-PUBLICATIONS-V7.md)、[科学发现图谱集](docs/GENESIS-SCIENTIFIC-ATLAS-V6.md)、[云工程](docs/GENESIS-CLOUD-V5.md)、[公开研究架构](docs/GENESIS-PUBLIC-RESEARCH.md) 与[观测站方法论](docs/GENESIS-OBSERVATORY-V3.md) 开始。原始 V4 API 与 V2 图谱仍可复现。带日期的[公开验收回执](https://github.com/AndrewLamSingapore/AndrewLamSingapore/actions/runs/47033894032/attempts/2) 覆盖选定的桌面/移动路由与 API 响应，并非穷尽式交互或科学验证。不声称任何在线 ORQEVIA 集成、同行评审发现、已完成的新纪录片或合格实物产品。

## 独立复现几何实验

首页几何计算器现在分别展示每个地球参考的拟合比例。它使用匹配 `labs/cloud/pyramid_lab.py` 的取整示例参考；证据登记册使用其单独记录、更高精度的参考。数值接近与拟合值并不证明古代意图。浏览器计算在本地进行；无需模型、凭证或后端。运行 `python3 labs/cloud/pyramid_lab.py --height 146.5 --side 230.3 --scale 43200` 或 `node --test tests/geometry-lab.test.mjs`，在变更输入下比较浏览器算术与所属 Python 实现。`npm run check` 包含这些测试。完整本地站点用 `npm run serve`。部署验收仍是分开的。

## 开发

`npm ci` · `npm run check` · `npm run test:browser` · `npm run serve`

该发布实现了一个来源链接的科学知识图谱；不声称任何活跃 AI 服务、自动来源摄取、商业履约或经验证的科学发现。ORQEVIA 是活跃编排系统，取代已退役的 JARVIS PRIME。此处未实现任何在线 ORQEVIA 集成。

当前作品集引用：[STATUS.md](https://github.com/AndrewLamSingapore/orqevia/blob/main/STATUS.md) 与[带日期组件引用](https://github.com/AndrewLamSingapore/orqevia/blob/main/governance/operational-manifest.json)。每个产品都拥有其源码、配置、契约与领域记录。源码、测试、部署、研究发现与商业验收各不相同。

## 云工程实验室
[实用云与 DevOps 学习](docs/CLOUD-ENGINEERING-LAB.md) 将 Linux、Python、Shell、Git、Azure 与基础设施自动化连接到 Genesis。本地从 `python3 labs/cloud/pyramid_lab.py` 与 `python3 -m unittest discover -s labs/cloud -p 'test_*.py'` 开始。这是一条学习路径，并非新的云部署或认证声明。

<!-- portfolio-cinematic-alignment-20261202 -->
## 更广阔的旅程 —— 从经验到可能

Project Genesis：研究、电影级教育、资质验证中的使命对齐藏品与应用云工程。这是 Andrew Lam 更广泛工作中的一章，连接运营经验、应用 AI、科学好奇心与持续的云工程学习。

[关注电影级旅程](https://authority-engine-app.vercel.app/cinematic) · [查看运营证据](https://authority-engine-app.vercel.app/evidence) · [浏览完整 GitHub 作品集](https://github.com/AndrewLamSingapore) · [在领英上联系](https://www.linkedin.com/in/lam-teck-sing-andrew-79886719/)

这一整合源码候选加入 Genesis 研究与教育发布。实际网站可用性与独立验收仍与源码可见性分开。每个产品都保留其源码、数据、运行时与发布关卡的所有权。这一叙事对齐并不暗示任何新的私有集成、商业可用性或已验证成果。
<!-- /portfolio-cinematic-alignment-20261202 -->

## 宇宙地址实验室 —— 合成研究候选

[方法、范围与复现](docs/GENESIS-COSMIC-ADDRESS.md) · [Python 源码](labs/observatory/cosmic_address.py) · [单元测试](labs/observatory/test_cosmic_address.py)。一个无依赖的有限贝叶斯实验为观测站扩展合成脉冲星计时、稀有事件匹配与地球自转模糊性。它不恢复古代代码，也不演示真实的宇宙地址。完整 V7 连续求解器仍是分开的。新的生成研究路由在表示为在线之前需发布验证。

## 中文几何实验 · Chinese geometry lab

`geometry-zh.html` 复用现有本地几何模块与 Python 对等测试；无需模型或 API。中文结果与参数拟合局限均显式说明。仅为源码候选；大陆可用性与手动无障碍验收仍是分开的。

## 可移植 Python 研究实验室 / 独立 Python 科学实验室

经审查的候选提供独立 ZIP 应用，使用现有几何与合成宇宙地址引擎，无需 Node、pip、云端推理或外部运行时依赖。它与完整网站及证据登记册分开。

```sh
python labs/cloud/build_portable.py --output release/genesis.pyz
python -I -S release/genesis.pyz geometry --height 146.5 --side 230.3 --scale 43200
python -I -S release/genesis.pyz cosmic --seed 20261204
python -m unittest discover -s labs/cloud -p 'test_*.py' -v
```

使用 Python 3.10 或更新版本。保留独立可信的 SHA-256 回执；将单个 .pyz 文件转移到装有 Python 的机器。JSON 对中文文本使用 ASCII 转义以兼容终端编码；JSON 读取器会正常显示翻译后的说明。该包仅包含两个原始引擎与一个有界入口。几何报告两个分别拟合的比例，并显式保留取整参考值。宇宙地址完整输出原始合成结果不变。不暗示任何真实天文数据、档案、网站、历史证明或物理设备验收。完整有限网格实验在较慢 CPU 上可能耗时更长；不断言任何运行基准。

中文：只需 Python，无需第三方依赖。几何比例和合成天文实验不能证明古代意图；结果保留原始计算与证据边界。