import asyncio
import os

import discord

async def _send_dm(message: str, token: str, user_id: int) -> None:
    async with discord.Client(intents=discord.Intents.none()) as client:
        await client.login(token)
        user = await client.fetch_user(user_id)
        await user.send(message)


def send_dm(message: str) -> None:
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("Set the DISCORD_TOKEN environment variable.")

    raw_user_id = os.environ.get("DISCORD_USER_ID")
    if not raw_user_id:
        raise RuntimeError("Set the DISCORD_USER_ID environment variable.")
    try:
        user_id = int(raw_user_id)
    except ValueError as exc:
        raise RuntimeError("DISCORD_USER_ID must be a positive integer.") from exc
    if user_id <= 0:
        raise RuntimeError("DISCORD_USER_ID must be a positive integer.")

    asyncio.run(_send_dm(message, token, user_id))
