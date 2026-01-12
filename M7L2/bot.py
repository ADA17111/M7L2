import discord
from discord.ext import commands
from utils import process_image, load_model
import os


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)
model = load_model('model.tflite', 'labels.txt')

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    
@bot.command()
async def check(ctx):
    if not ctx.message.attachments:
        await ctx.send("Olvidaste adjuntar una imagen.")
        return
    for attachment in ctx.message.attachments:
        filename = attachment.filename
        await attachment.save(filename)
        
        try:
            result = getclass(modelpath='model.tflite', labels_path='labels.txt', image_path=filename)
        except Exception as e:
            await ctx.send(f'Error al procesar la imagen {filename}: {str(e)}')
            os.remove(filename)
            
        await ctx.send(f'El modelo predice que la imagen {filename} es: {result[0]} con una confianza de {result[1]:.2f}')
    bot.run("")