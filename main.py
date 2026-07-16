import telebot
import schedule

import config
import scheduler
import database
import logistica

bot = telebot.TeleBot(config.TOKEN_API)


def alerta_proactiva():

    mensaje = logistica.generar_reporte()

    if "ALERTA" in mensaje:

        bot.send_message(
            config.CHAT_ID_MONITOREO,
            mensaje
        )


schedule.every(30).seconds.do(alerta_proactiva)


@bot.message_handler(commands=["start"])

def inicio(message):

    bot.reply_to(
        message,
        "Bot Logístico iniciado correctamente."
    )


@bot.message_handler(commands=["estado"])

def estado(message):

    df = database.simular_inventario()

    texto = ""

    for _, fila in df.iterrows():

        estado = "OK"

        if fila["Cantidad"] < fila["Umbral_Minimo"]:
            estado = "CRÍTICO"

        texto += (
            f"{fila['Articulo']} : "
            f"{fila['Cantidad']} ({estado})\n"
        )

    bot.reply_to(message, texto)


@bot.message_handler(commands=["alerta"])

def alerta(message):

    bot.reply_to(
        message,
        logistica.generar_reporte()
    )


if __name__ == "__main__":

    scheduler.iniciar_hilo_planificador()

    bot.infinity_polling()