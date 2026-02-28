# BTC Quant - 比特币量化交易系统

## 项目简介

一人公司级别的比特币量化交易系统，支持多空双向策略。

## 技术栈

- Python 3.11+
- CCXT - 交易所API统一接口
- Pandas/NumPy - 数据处理
- SQLite - 数据存储
- FastAPI - 监控API

## 核心策略

1. 资金费率套利
2. 网格交易
3. 双均线趋势跟踪

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 配置API密钥
cp .env.example .env
# 编辑 .env 填入你的API密钥

# 运行回测
python backtest.py --strategy grid

# 启动实盘（模拟盘）
python main.py --mode paper
```

## 项目结构

```
.
├── strategies/      # 策略实现
├── data/           # 数据获取和存储
├── risk/           # 风险管理
├── backtest/       # 回测框架
├── api/            # 监控API
└── tests/          # 单元测试
```

## 作者

lanyasheng - 一人公司量化交易者
