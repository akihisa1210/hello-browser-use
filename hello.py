# リクエスト先にはLiteLLMで構築したOpenAI互換APIを使用する。
# 環境変数 AZURE_OPENAI_API_KEY と AZURE_OPENAI_ENDPOINT を設定しておく。
# Azure用の環境変数を使うのは、browser-useで現時点でリクエスト先のエンドポイントを指定できるモデルがAzureのものしかなかったため。

import asyncio
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from dotenv import load_dotenv

load_dotenv()

from browser_use import Agent
from browser_use.llm import ChatAzureOpenAI

azure_openai_api_key = os.getenv('AZURE_OPENAI_API_KEY')
azure_openai_endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')

if not azure_openai_api_key or not azure_openai_endpoint:
	raise ValueError('AZURE_OPENAI_API_KEY or AZURE_OPENAI_ENDPOINT is not set')

llm = ChatAzureOpenAI(
	model='azure/gpt4-1', # LiteLLMで定義されているモデル名を使用する。
	api_key=azure_openai_api_key,
	azure_endpoint=azure_openai_endpoint,
)

agent = Agent(
	task='Go to amazon.com, search for laptop, sort by best rating, and give me the price of the first result',
	llm=llm,
)


async def main():
	await agent.run(max_steps=10)
	input('Press Enter to continue...')


asyncio.run(main())