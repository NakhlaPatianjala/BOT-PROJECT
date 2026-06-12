import discord
import random
import asyncio
meme_dict = {
            "CRINGE": "something that is weird or embarrassing",
            "LOL": "general response to something funny",
            "NONCHALANT":"someone who is indifferent and relaxed",
            "RIZZ" : "high charisma",
            "BET" : 'agreein on something/one',
            "STAN" : 'supporting a person(s)/fictional character(s)',
            'DELULU': 'delusional'
}

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')

    async def on_message(self, message):
        # we do not want the bot to reply to itself
        if message.author.id == self.user.id:
            return

        if message.content.startswith('$guess'):
            await message.channel.send('Guess a number between 1 and 10.')

            def is_correct(m):
                return m.author == message.author and m.content.isdigit()

            answer = random.randint(1, 10)

            try:
                guess = await self.wait_for('message', check=is_correct, timeout=5.0)
            except asyncio.TimeoutError:
                return await message.channel.send(f'Sorry, you took too long it was {answer}.')

            if int(guess.content) == answer:
                await message.channel.send('You are right!')
            else:
                await message.channel.send(f'Oops. It is actually {answer}.')
        elif message.content.startswith('$hello'):
            await message.channel.send(f'Hi! I am a bot {client.user}!')
        elif  message.content.startswith('$heh'):
            if len(message.content) > 4:
                count_heh = int(message.content[4:])
            else:
                count_heh = 5
                await message.channel.send("he" * count_heh)
        elif message.content.startswith('$dict'):
            await message.channel.send(f'write the meme word that you do not understand!(use uppercase letters)')
            def check(msg) :
                return msg.author == message.author and msg.channel == message.chanel
            try :
                response = await client.wait_for('message', timeout = 30.0)
                word = response.content.strip()
                if word in meme_dict :
                    await message.channel.send(f'{word} : {meme_dict[word]}')
                else:
                    await message.channel.send (f'sorry, {word} is not in the dictionary')
            except asyncio.TimeoutError:
                return await message.channel.send('you took too long to reply')
            
                


intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run('token')
