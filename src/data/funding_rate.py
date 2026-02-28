"""
资金费率数据获取模块
支持多交易所资金费率监控
"""

import ccxt
import pandas as pd
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class FundingRate:
    """资金费率数据结构"""
    symbol: str
    rate: float
    timestamp: datetime
    exchange: str
    next_funding_time: Optional[datetime] = None


class FundingRateFetcher:
    """
    资金费率获取器

    支持币安、OKX、Bybit 等主流交易所
    """

    def __init__(self, exchange_name: str = "binance"):
        """
        初始化获取器

        Args:
            exchange_name: 交易所名称 (binance, okx, bybit)
        """
        self.exchange_name = exchange_name
        self.exchange = getattr(ccxt, exchange_name)({
            'enableRateLimit': True,
            'options': {
                'defaultType': 'swap',  # 永续合约
            }
        })
        logger.info(f"Initialized {exchange_name} funding rate fetcher")

    def fetch_funding_rate(self, symbol: str = "BTC/USDT:USDT") -> Optional[FundingRate]:
        """
        获取单个币种的资金费率

        Args:
            symbol: 交易对符号

        Returns:
            FundingRate 对象或 None
        """
        try:
            data = self.exchange.fetch_funding_rate(symbol)

            return FundingRate(
                symbol=symbol,
                rate=data['fundingRate'],
                timestamp=datetime.fromtimestamp(data['timestamp'] / 1000),
                exchange=self.exchange_name,
                next_funding_time=datetime.fromtimestamp(data['fundingTimestamp'] / 1000) if 'fundingTimestamp' in data else None
            )
        except Exception as e:
            logger.error(f"Failed to fetch funding rate for {symbol}: {e}")
            return None

    def fetch_all_funding_rates(self) -> List[FundingRate]:
        """
        获取所有永续合约的资金费率

        Returns:
            FundingRate 列表
        """
        try:
            rates = self.exchange.fetch_funding_rates()
            results = []

            for symbol, data in rates.items():
                # 只处理 USDT 计价的合约
                if 'USDT' in symbol:
                    results.append(FundingRate(
                        symbol=symbol,
                        rate=data['fundingRate'],
                        timestamp=datetime.fromtimestamp(data['timestamp'] / 1000),
                        exchange=self.exchange_name,
                        next_funding_time=datetime.fromtimestamp(data['fundingTimestamp'] / 1000) if 'fundingTimestamp' in data else None
                    ))

            logger.info(f"Fetched {len(results)} funding rates from {self.exchange_name}")
            return results

        except Exception as e:
            logger.error(f"Failed to fetch all funding rates: {e}")
            return []

    def get_high_funding_rates(self, threshold: float = 0.0001) -> List[FundingRate]:
        """
        获取高资金费率的币种（套利机会）

        Args:
            threshold: 费率阈值 (默认 0.01%)

        Returns:
            高费率列表
        """
        all_rates = self.fetch_all_funding_rates()

        # 筛选高费率（正费率适合做空收取）
        high_rates = [
            rate for rate in all_rates
            if abs(rate.rate) > threshold
        ]

        # 按费率绝对值排序
        high_rates.sort(key=lambda x: abs(x.rate), reverse=True)

        return high_rates

    def to_dataframe(self, rates: List[FundingRate]) -> pd.DataFrame:
        """
        转换为 DataFrame 格式

        Args:
            rates: FundingRate 列表

        Returns:
            pandas DataFrame
        """
        data = [
            {
                'symbol': r.symbol,
                'rate': r.rate,
                'rate_pct': f"{r.rate * 100:.4f}%",
                'exchange': r.exchange,
                'timestamp': r.timestamp,
                'next_funding': r.next_funding_time
            }
            for r in rates
        ]
        return pd.DataFrame(data)


def compare_exchanges(symbols: List[str] = None) -> pd.DataFrame:
    """
    对比多个交易所的资金费率

    Args:
        symbols: 要对比的币种列表，默认 BTC, ETH

    Returns:
        对比结果 DataFrame
    """
    if symbols is None:
        symbols = ["BTC/USDT:USDT", "ETH/USDT:USDT"]

    exchanges = ["binance", "okx", "bybit"]
    results = []

    for exchange_name in exchanges:
        try:
            fetcher = FundingRateFetcher(exchange_name)
            for symbol in symbols:
                rate = fetcher.fetch_funding_rate(symbol)
                if rate:
                    results.append({
                        'exchange': exchange_name,
                        'symbol': symbol,
                        'rate': rate.rate,
                        'rate_pct': f"{rate.rate * 100:.4f}%"
                    })
        except Exception as e:
            logger.warning(f"Failed to fetch from {exchange_name}: {e}")

    return pd.DataFrame(results)


if __name__ == "__main__":
    # 测试代码
    fetcher = FundingRateFetcher("binance")

    # 获取 BTC 资金费率
    btc_rate = fetcher.fetch_funding_rate("BTC/USDT:USDT")
    if btc_rate:
        print(f"\nBTC 资金费率: {btc_rate.rate * 100:.4f}%")
        print(f"下次结算: {btc_rate.next_funding_time}")

    # 获取所有高费率币种
    print("\n=== 高资金费率币种 (前10) ===")
    high_rates = fetcher.get_high_funding_rates(threshold=0.0001)
    df = fetcher.to_dataframe(high_rates[:10])
    print(df.to_string(index=False))

    # 对比交易所
    print("\n=== 交易所对比 ===")
    comparison = compare_exchanges()
    print(comparison.to_string(index=False))
