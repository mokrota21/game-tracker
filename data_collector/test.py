import requests
import time

# # 1. Get initial app list from SteamSpy
# response = requests.get('https://steamspy.com/api.php?request=all')
# apps = response.json()

# # 2. Filter/sample 1000 games by genre and date
# # (implement your selection logic)

# 3. For each appid, get details with rate limiting

selected_appids = [256290]
for appid in selected_appids:
    url = f'https://store.steampowered.com/api/appdetails?appids={appid}'
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        if data[str(appid)]['success']:
            screenshots = data[str(appid)]['data'].get('screenshots', [])
            # Download screenshot URLs
            for screenshot in screenshots:
                with open(f'{appid}_{screenshot["id"]}.jpg', 'wb') as f:
                    f.write(requests.get(screenshot['path_full']).content)
    
    time.sleep(2)  # Rate limiting: ~30 requests/minute