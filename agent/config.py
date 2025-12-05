import os
from typing import Optional
from dotenv import load_dotenv

class AgentConfig:
    """Agent配置管理类"""

    def __init__(self,env_file:Optional[str]=".env"):
        if env_file and os.path.exists(env_file):
            load_dotenv(dotenv_path=env_file)
        

        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("MODEL","5")
        self.temperature = float(os.getenv("TEMPERATURE", "0.5"))
        self.max_tokens = int(os.getenv("MAX_TOKENS", "1000"))

        # Agent 配置
        self.max_retries = int(os.getenv("MAX_RETRIES", "3"))
        self.timeout = int(os.getenv("TIMEOUT", "30"))

        # 日志配置
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.log_file = os.getenv("LOG_FILE", "agent.log")

    def validate(self):
        """验证配置是否正确"""
        if not self.openai_api_key:
            raise ValueError("请设置OPENAI_API_KEY")
        return True
    
    
