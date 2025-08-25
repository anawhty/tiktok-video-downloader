import urllib.request
import json

def baixar_tiktok(url, nome_arquivo):
    api_url = f"https://www.tikwm.com/api/?url={url}"
    try:
        with urllib.request.urlopen(api_url) as response:
            data = json.loads(response.read().decode())

        if "data" in data and "play" in data["data"]:
            video_url = data["data"]["play"]

            print("\n⬇⏱️ Baixando vídeo... aguarde...")
            video_content = urllib.request.urlopen(video_url).read()

            with open(nome_arquivo, "wb") as f:
                f.write(video_content)

            print(f"✅ Download concluído: {nome_arquivo}")
        else:
            print("❌ Não consegui encontrar o link do vídeo.")
    except Exception as e:
        print("⚠️ Erro:", e)


print(".・。.・゜ TikTok ♡ Downloader ・゜・。.")

while True:
    link = input("\n📎 Cole a URL do vídeo do TikTok: ").strip()
    nome = input("💾 Digite o nome do arquivo (sem .mp4): ").strip() + ".mp4"

    baixar_tiktok(link, nome)

    sair = input("\nDeseja baixar outro vídeo? (s/n): ").lower()
    if sair != "s":
        print("\nObrigado por usar o TikTok Downloader! 🤍")
        break
