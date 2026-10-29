from pathlib import Path
import yaml
from main import TradingSystem
from trading import OrderSide, OrderType

def test_offline_initialization_respects_nested_risk_config(tmp_path):
    config = yaml.safe_load((Path(__file__).resolve().parents[1] / 'config.yaml').read_text())
    config['market_data']['source'] = 'yfinance'
    config['risk_management']['limits']['max_single_position'] = 0.07
    config['risk_management']['stop_loss']['percentage'] = 0.03
    config['logging']['output']['file_path'] = str(tmp_path / 'test.log')
    file = tmp_path / 'config.yaml'
    file.write_text(yaml.safe_dump(config))
    system = TradingSystem(str(file))
    assert system.risk_manager.max_single_position == 0.07
    assert system.risk_manager.stop_loss_pct == 0.03
    assert OrderSide.BUY.value == 'buy'
    assert OrderType.MARKET.value == 'market'
