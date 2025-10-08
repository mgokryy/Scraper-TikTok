import csv
import asyncio
from TikTokApi import TikTokApi

TIKTOK_USERNAME = "hugodecrypte"
OUTPUT_CSV = "tiktok_videos.csv"
MAX_VIDEOS = 20  # Limite stricte

async def scrape_tiktok(username, max_videos=20):
    print(f"Récupération des vidéos de @{username} (limite: {max_videos})")
    
    async with TikTokApi() as api:
        try:
            await api.create_sessions(
                num_sessions=1,
                sleep_after=5,
                headless=True,
                override_browser_args=[
                    "--disable-blink-features=AutomationControlled",
                    "--no-sandbox",
                    "--disable-setuid-sandbox"
                ]
            )

            user = api.user(username)
            videos_data = []
            video_count = 0

            print("Récupération des vidéos en cours...")

            # Récupérer les vidéos avec une limite stricte
            async for video in user.videos(count=max_videos):
                # Vérifier si on a atteint la limite
                if video_count >= max_videos:
                    print(f"\nLimite de {max_videos} vidéos atteinte, arrêt du scraping.")
                    break
                
                try:
                    video_info = video.as_dict
                    video_url = f"https://www.tiktok.com/@{username}/video/{video_info['id']}"
                    description = video_info.get('desc', '')
                    stats = video_info.get('stats', {})

                    data = {
                        "url": video_url,
                        "description": description,
                        "thumbnail": video_info.get("video", {}).get("cover", ""),
                        "views": stats.get('playCount', 0),
                        "likes": stats.get('diggCount', 0),
                        "comments": stats.get('commentCount', 0)

                    }

                    videos_data.append(data)
                    video_count += 1

                    print(f"Vidéo {video_count}: {description[:50]}... ({data['views']:,} vues)")

                except Exception as e:
                    print(f"Erreur sur une vidéo : {e}")
                    continue

            print(f"\n{len(videos_data)} vidéos récupérées")
            return videos_data

        except Exception as e:
            print(f"Erreur : {e}")
            import traceback
            traceback.print_exc()
            return []

def save_to_csv(data, filename):
    if not data:
        print("Pas de données à sauvegarder")
        return
    
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"{len(data)} vidéos sauvegardées dans {filename}")

if __name__ == "__main__":
    print("Démarrage du scraper TikTok avec TikTokApi...\n")
    scraped_data = asyncio.run(scrape_tiktok(TIKTOK_USERNAME, MAX_VIDEOS))
    
    if scraped_data:
        save_to_csv(scraped_data, OUTPUT_CSV)
    else:
        print("Aucune donnée récupérée")