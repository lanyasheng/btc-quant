"""
资金费率模块测试
"""

import pytest
from datetime import datetime
from src.data.funding_rate import FundingRate, FundingRateFetcher


class TestFundingRate:
    """测试 FundingRate 数据类"""

    def test_funding_rate_creation(self):
        """测试创建 FundingRate 对象"""
        rate = FundingRate(
            symbol="BTC/USDT:USDT",
            rate=0.0001,
            timestamp=datetime.now(),
            exchange="binance"
        )

        assert rate.symbol == "BTC/USDT:USDT"
        assert rate.rate == 0.0001
        assert rate.exchange == "binance"


class TestFundingRateFetcher:
    """测试 FundingRateFetcher 类"""

    def test_initialization(self):
        """测试初始化"""
        fetcher = FundingRateFetcher("binance")
        assert fetcher.exchange_name == "binance"
        assert fetcher.exchange is not None

    def test_fetch_funding_rate_mock(self, mocker):
        """测试获取资金费率（模拟）"""
        fetcher = FundingRateFetcher("binance")

        # 模拟 API 返回
        mock_data = {
            'fundingRate': 0.0001,
            'timestamp': 1700000000000,
            'fundingTimestamp': 1700003600000
        }

        mocker.patch.object(
            fetcher.exchange,
            'fetch_funding_rate',
            return_value=mock_data
        )

        result = fetcher.fetch_funding_rate("BTC/USDT:USDT")

        assert result is not None
        assert result.symbol == "BTC/USDT:USDT"
        assert result.rate == 0.0001

    def test_get_high_funding_rates(self, mocker):
        """测试筛选高费率"""
        fetcher = FundingRateFetcher("binance")

        # 模拟返回数据
        mock_rates = {
            "BTC/USDT:USDT": {
                'fundingRate': 0.0005,  # 高费率
                'timestamp': 1700000000000,
                'fundingTimestamp': 1700003600000
            },
            "ETH/USDT:USDT": {
                'fundingRate': 0.00001,  # 低费率
                'timestamp': 1700000000000,
                'fundingTimestamp': 1700003600000
            }
        }

        mocker.patch.object(
            fetcher.exchange,
            'fetch_funding_rates',
            return_value=mock_rates
        )

        high_rates = fetcher.get_high_funding_rates(threshold=0.0001)

        # 只应该返回 BTC（费率高）
        assert len(high_rates) == 1
        assert high_rates[0].symbol == "BTC/USDT:USDT"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
