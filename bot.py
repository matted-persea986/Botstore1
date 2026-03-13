import discord
from discord.ext import commands

TOKEN = "MTQ4MTg4OTQ3OTAwNTMwNjkzMQ.GeK-n_.I5i4FX1Oqxu7i6flm3pAnGdsOVIsYkY0v5hSuk"

SHOP_URL = "https://fxzzstore.onrender.com/"
SHOP_NAME = "FXZZ Store"
SHOP_LOGO_URL = "https://cdn.discordapp.com/attachments/1339436496574349404/1481901716516634664/standard_2.gif?ex=69b50005&is=69b3ae85&hm=cf1b87ef3e06a49f001c82c2e56c95e070f208bdfcfcc5e40a469369f653e22e&"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


class StoreView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(
            discord.ui.Button(
                label="🛒 دخول المتجر",
                url=SHOP_URL
            )
        )


def build_store_embed():
    embed = discord.Embed(
        title="Fxzz مرحباً بكم",
        description="اضغط على الزر بالأسفل للدخول إلى متجر السيرفر.",
        color=discord.Color.green()
    )

    embed.add_field(
        name="رابط المتجر",
        value=f"[اضغط هنا لفتح المتجر]({SHOP_URL})",
        inline=False
    )

    if SHOP_LOGO_URL.strip():
        embed.set_thumbnail(url=SHOP_LOGO_URL)

    embed.set_footer(text=SHOP_NAME)
    return embed


@bot.event
async def on_ready():
    print(f"✅ تم تشغيل البوت: {bot.user}")
    bot.add_view(StoreView())

    try:
        synced = await bot.tree.sync()
        print(f"✅ تم مزامنة {len(synced)} أمر سلاش")
    except Exception as e:
        print(f"❌ خطأ في مزامنة أوامر السلاش: {e}")


@bot.tree.command(name="shop", description="إرسال رسالة متجر FXZZ")
async def shop_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        embed=build_store_embed(),
        view=StoreView()
    )


@bot.tree.command(name="sendshop", description="إرسال رسالة المتجر في روم معين")
async def sendshop_command(
    interaction: discord.Interaction,
    channel: discord.TextChannel
):
    await interaction.response.defer(ephemeral=True)

    try:
        await channel.send(
            embed=build_store_embed(),
            view=StoreView()
        )

        await interaction.followup.send(
            f"✅ تم إرسال رسالة المتجر في {channel.mention}",
            ephemeral=True
        )

    except discord.Forbidden:
        await interaction.followup.send(
            "❌ البوت لا يملك صلاحية الإرسال في هذا الروم.",
            ephemeral=True
        )

    except Exception as e:
        await interaction.followup.send(
            f"❌ حدث خطأ: {e}",
            ephemeral=True
        )


if TOKEN == "MTQ4MTg4OTQ3OTAwNTMwNj3zMQ.GeK-n_.I5i4FX1Oqxu7i6flm3pAnGdsOVIsYkY0v5hSuk" or not TOKEN.strip():
    raise ValueError("❌ لازم تحط التوكن الجديد داخل متغير TOKEN")

bot.run(TOKEN)