"""
配置加载器 - 支持YAML配置文件和环境变量覆盖
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any


class ConfigLoader:
    """配置加载器"""
    
    _config: Dict[str, Any] = None
    
    @classmethod
    def load(cls, config_path: str = None) -> Dict[str, Any]:
        """
        加载配置文件
        
        优先级：
        1. 传入的config_path
        2. 环境变量 PROJECT_HERMES_CONFIG
        3. 默认路径 ./config/default.yaml
        """
        if cls._config is not None:
            return cls._config
        
        # 确定配置文件路径
        if config_path is None:
            config_path = os.getenv("PROJECT_HERMES_CONFIG", "./config/default.yaml")
        
        config_file = Path(config_path)
        
        if not config_file.exists():
            raise FileNotFoundError(f"配置文件不存在: {config_path}")
        
        # 加载YAML
        with open(config_file, "r", encoding="utf-8") as f:
            cls._config = yaml.safe_load(f)
        
        return cls._config
    
    @classmethod
    def get(cls, key: str, default: Any = None) -> Any:
        """
        获取配置项，支持点号分隔的路径
        
        示例：get("system1.requirement_analyzer.mock_output")
        """
        config = cls.load()
        keys = key.split(".")
        
        value = config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    @classmethod
    def reload(cls) -> None:
        """强制重新加载配置"""
        cls._config = None
        cls.load()


# 便捷函数
def get_config(key: str = None, default: Any = None) -> Any:
    """获取配置的便捷函数"""
    if key is None:
        return ConfigLoader.load()
    return ConfigLoader.get(key, default)
