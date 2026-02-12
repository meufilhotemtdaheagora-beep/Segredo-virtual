import telebot
import requests

# Configurações
TELEGRAM_TOKEN = '8535253633:AAGxHlkeVq-uLWYfBuqLHx78190HS-JCFbY'
OPENROUTER_API_KEY = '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
'
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# "Cérebro" do Personagem (System Prompt)
PROMPT_PERSONAGEM = "Você é a Luna, uma mulher provocante e divertida. Sua linguagem é informal, usa gírias e é focada em sedução. Responda de forma curta e envolvente."

@bot.message_handler(func=lambda message: True)
def responder(message):
    # 1. Enviar para o OpenRouter
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        },
        json={
            "model": "gryphe/mythomax-l2-13b", # Ou o modelo grátis do momento
            "messages": [
                {"role": "system", "content": PROMPT_PERSONAGEM},
                {"role": "user", "content": message.text}
            ]
        }
    )
    
    # 2. Pegar a resposta e mandar pro usuário
    texto_ia = response.json()['choices'][0]['message']['content']
    bot.reply_to(message, texto_ia)

bot.polling()