import discord
import random
import os

messages_array = ['SALA MALECON ALECON SALA 💣',
    'Eskibidi Toilet 🚽',
    'Waiwaiwaiwaiwaiwai ✋',
    'Linganguli guli guli wataa linganguuu linganguu 🕺🏿',
    'Blah blah blah, bleh bleh bleh, bluh bluh bluh, HUP blublublublublublubblu 🤏🏿',
    "I'm sorry every follow me, today I speak only in english 🗣️",
    'Salsa y Picante, Enofuemo. MHMMMMMMMMMMM 😋',
    'Un video mas mi gente para perder el tiempo, Trrrrrrrringggggg 📞',
    'WAZZZZAAAAAAPPPPPP 🤙🏾',
    os.getenv('HIDDEN_MESSAGE'),
    'NO 😱! NO 😱! NO LO DIGA 😱']

def get_random_message():
    available_messages = [msg for msg in messages_array if msg is not None]
    return random.choice(messages_array)

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))
    
    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith('$donp'):
            await message.channel.send(get_random_message())

# Sets the intents that will be passed into a given instance of MyClient
intents = discord.Intents.default()
intents.message_content = True

# Instantiates the MyClient class and calls run
client = MyClient(intents=intents)
client.run(os.getenv('DISCORD_TOKEN'))