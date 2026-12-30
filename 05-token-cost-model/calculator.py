"""Token cost calculator — illustrative prices only; replace with current vendor pricing.
Usage: python calculator.py --input-tokens 3500 --output-tokens 350 --input-price 2.50 --output-price 10 --chats 100000
Prices are USD per 1M tokens.
"""
import argparse
p=argparse.ArgumentParser()
p.add_argument("--input-tokens",type=float,default=3500)
p.add_argument("--output-tokens",type=float,default=350)
p.add_argument("--input-price",type=float,default=2.50,help="USD per 1M input tokens")
p.add_argument("--output-price",type=float,default=10.00,help="USD per 1M output tokens")
p.add_argument("--chats",type=float,default=100000,help="chats per month")
p.add_argument("--turns",type=float,default=1,help="model calls per chat")
a=p.parse_args()
per_call=(a.input_tokens/1e6)*a.input_price+(a.output_tokens/1e6)*a.output_price
per_chat=per_call*a.turns
print(f"Cost per model call : ${per_call:.6f}")
print(f"Cost per chat       : ${per_chat:.6f}  ({a.turns:g} calls/chat)")
print(f"Cost per month      : ${per_chat*a.chats:,.2f}  ({a.chats:,.0f} chats)")
print(f"Cost per year       : ${per_chat*a.chats*12:,.2f}")
