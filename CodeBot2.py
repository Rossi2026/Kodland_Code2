import discord
from discord.ext import commands
import os
import random



intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'Você logou como {bot.user}')


@bot.command()
async def botburro(ctx):
    await ctx.send('Me desculpe, eu sei que sou um bot noob feio e bobinho😭.  ')

@bot.command()
async def space(ctx):
    await ctx.send("_ _\n" * 40)


##---

@bot.command()
async def vazio_roxo(ctx):
    await ctx.send(file=discord.File('images/toji.png'))



@bot.command()
async def amarelo(ctx):
    await ctx.send(
        '🟡 **LIXEIRA AMARELA — METAIS**\n'
        'Destinada ao descarte de metais recicláveis, '
        'como latinhas de alumínio, tampas e embalagens de aço.\n'
        'Atenção: os materiais devem estar adequados para a coleta seletiva.'
    )

    await ctx.send(file=discord.File('images/lixeira_amarela.png'))


@bot.command()
async def azul(ctx):
    await ctx.send(
        '🔵 **LIXEIRA AZUL — PAPEL**\n'
        'Recebe papéis e papelões limpos e secos, '
        'como jornais, revistas, folhas e caixas.\n'
        'Evite descartar papel engordurado ou contaminado.'
    )

    await ctx.send(file=discord.File('images/lixeira_azul.png'))


@bot.command()
async def vermelho(ctx):
    await ctx.send(
        '🔴 **LIXEIRA VERMELHA — PLÁSTICO**\n'
        'Destinada a embalagens plásticas, garrafas PET, '
        'potes, sacolas e outros materiais recicláveis de plástico.'
    )

    await ctx.send(file=discord.File('images/lixeira_vermelha.png'))


@bot.command()
async def verde(ctx):
    await ctx.send(
        '🟢 **RESÍDUOS ORGÂNICOS**\n'
        'Incluem restos de alimentos, cascas de frutas, '
        'folhas e outros resíduos biodegradáveis.\n'
        'Podem ser reaproveitados por meio da compostagem.'
    )

    await ctx.send(file=discord.File('images/lixeira_verde.png'))

##---




@bot.command()
async def meme(ctx):
    arquivos = os.listdir("images")
    arquivo_aleatorio = random.choice(arquivos)

    with open(f'images/{arquivo_aleatorio}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send("Tá:", file=picture)


bot.run("TOKEN BOT")
