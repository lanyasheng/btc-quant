# BTC Quant Trading System

## 项目概述

比特币量化交易系统 - 基于多空双向策略的自动化交易框架。

## 技术栈

- **语言**: Python 3.10+
- **交易所API**: CCXT
- **数据处理**: Pandas, NumPy
- **技术指标**: TA-Lib
- **数据库**: SQLite (开发) / PostgreSQL (生产)

## 项目结构

```
btc-quant/
├── strategies/        # 交易策略
│   ├── __init__.py
│   ├── base.py       # 策略基类
│   ├── trend.py      # 趋势跟踪策略
│   └── mean_reversion.py  # 均值回归策略
├── data/             # 数据获取和存储
│   ├── __init__.py
│   ├── fetcher.py    # 交易所数据获取
│   └── storage.py    # 数据存储
├── risk/             # 风险管理
│   ├── __init__.py
│   └── manager.py    # 风控管理器
├── backtest/         # 回测框架
│   ├── __init__.py
│   └── engine.py     # 回测引擎
├── trading/          # 实盘交易
│   ├── __init__.py
│   ├── executor.py   # 订单执行
│   └── monitor.py    # 实时监控
├── config/           # 配置文件
│   └── settings.yaml
├── tests/            # 单元测试
├── notebooks/        # 研究笔记
└── requirements.txt
```

## 开发规范

### Git 提交规范
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `test`: 测试相关
- `refactor`: 重构

### 代码规范
- 使用 Black 格式化
- 类型注解必须
- 函数文档字符串
- 单元测试覆盖率 > 80%

## 环境变量

```bash
export BINANCE_API_KEY=xxx
export BINANCE_SECRET=xxx
export DATABASE_URL=sqlite:///trading.db
```

## 常用命令

```bash
# 安装依赖
pip install -r requirements.txt

# 运行回测
python -m backtest.engine --strategy trend --symbol BTC/USDT

# 启动实盘交易
python -m trading.executor --mode live

# 运行测试
pytest tests/ -v
```

## 开发日志

### 2024-02-28
- **功能**: 实现资金费率获取模块 (funding_rate.py)
- **分支**: feature/funding-rate-fetcher
- **变更**:
  - 支持币安、OKX、Bybit 多交易所
  - 实现高费率筛选功能（套利机会识别）
  - 添加完整单元测试
  - 创建配置文件模板
- **状态**: 待 Code Review

