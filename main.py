import os
import discord
from discord.ext import commands
from discord import app_commands, ButtonStyle
from discord.ui import View, Button
from flask import Flask
import threading

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is online!"

def run():
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 3000)))

threading.Thread(target=run).start()

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class GamePanel(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(Button(label="Register / Upload Profile", style=ButtonStyle.success, custom_id="register"))
        for mode in ["Mace", "Netherite", "Crystal", "Axe UHC", "Sword SMP"]:
            self.add_item(Button(label=mode, style=ButtonStyle.primary, custom_id=mode.lower().replace(" ", "_")))

@bot.tree.command(name="panel", description="Send the game mode panel")
async def panel(interaction: discord.Interaction):
    view = GamePanel()
    await interaction.response.send_message("🧱 **Choose your mode or register below:**", view=view)

@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.type != discord.InteractionType.component:
        return
    cid = interaction.data.get("custom_id")
    if cid == "register":
        await interaction.response.send_message("🟢 Registration started!", ephemeral=True)
    else:
        await interaction.response.send_message(f"🔵 You selected **{cid.replace('_', ' ').title()}**!", ephemeral=True)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Logged in as {bot.user}")

bot.run(os.getenv("MTQzNTYzODA4MDIyMzgzODI4OQ.GRpDMO.lvbsEuJpQrRP4dEZ3vzuQLsABENQUN7T-s_fqU"))

