import random
import time
import os
from itertools import cycle
from concurrent.futures import ThreadPoolExecutor, wait
from curl_cffi import requests
from colorama import Fore, init

init(autoreset=True)

COOKIES_FILE = 'cookies.txt'
PROXIES_FILE = 'proxies.txt'
OUTPUT_FILE = 'output/cookies.txt'

if not os.path.exists('output'):
    os.makedirs('output')

BIO_WORDS = [
    "apple", "banana", "cherry", "date", "elderberry", "fig", "grape", "honeydew", "ice", "jelly",
    "kite", "lemon", "mango", "nectarine", "orange", "pear", "quince", "raspberry", "strawberry", "tangerine",
    "unicorn", "vanilla", "watermelon", "xylophone", "yellow", "zebra", "ocean", "mountain", "river", "forest",
    "valley", "canyon", "desert", "island", "beach", "sky", "cloud", "rain", "storm", "snow",
    "wind", "sun", "moon", "star", "planet", "galaxy", "universe", "comet", "asteroid", "meteor",
    "dog", "cat", "bird", "fish", "horse", "cow", "pig", "sheep", "goat", "chicken",
    "duck", "goose", "turkey", "lion", "tiger", "bear", "elephant", "giraffe", "monkey", "zebra",
    "kangaroo", "koala", "panda", "wolf", "fox", "rabbit", "squirrel", "mouse", "rat", "bat",
    "whale", "dolphin", "shark", "octopus", "jellyfish", "crab", "lobster", "shrimp", "snail", "slug",
    "ant", "bee", "butterfly", "moth", "spider", "scorpion", "snake", "lizard", "turtle", "frog",
    "toad", "salamander", "crocodile", "alligator", "dinosaur", "dragon", "monster", "ghost", "vampire", "werewolf",
    "zombie", "witch", "wizard", "fairy", "elf", "dwarf", "goblin", "orc", "troll", "giant",
    "robot", "alien", "spaceship", "rocket", "astronaut", "doctor", "nurse", "teacher", "student", "police",
    "firefighter", "soldier", "pilot", "driver", "chef", "baker", "farmer", "fisherman", "hunter", "artist",
    "writer", "musician", "actor", "dancer", "singer", "painter", "sculptor", "architect", "engineer", "scientist",
    "mathematician", "historian", "philosopher", "king", "queen", "prince", "princess", "duke", "duchess", "knight",
    "castle", "palace", "mansion", "house", "cottage", "hut", "tent", "building", "tower", "bridge",
    "road", "street", "highway", "path", "trail", "park", "garden", "field", "meadow", "swamp",
    "city", "town", "village", "country", "state", "province", "continent", "world", "earth", "map",
    "compass", "north", "south", "east", "west", "up", "down", "left", "right", "forward",
    "backward", "fast", "slow", "hard", "soft", "rough", "smooth", "hot", "cold", "warm",
    "cool", "wet", "dry", "bright", "dark", "light", "heavy", "big", "small", "tall",
    "short", "long", "wide", "narrow", "thick", "thin", "strong", "weak", "loud", "quiet",
    "happy", "sad", "angry", "scared", "brave", "calm", "excited", "bored", "tired", "energetic",
    "good", "bad", "evil", "kind", "cruel", "smart", "stupid", "funny", "serious", "crazy",
    "sane", "rich", "poor", "healthy", "sick", "young", "old", "new", "ancient", "modern",
    "beautiful", "ugly", "pretty", "handsome", "cute", "lovely", "clean", "dirty", "messy", "neat",
    "red", "blue", "green", "yellow", "purple", "orange", "black", "white", "gray", "brown",
    "pink", "gold", "silver", "bronze", "copper", "iron", "steel", "wood", "stone", "brick",
    "glass", "plastic", "rubber", "leather", "cotton", "wool", "silk", "velvet", "denim", "linen",
    "paper", "cardboard", "ink", "paint", "pencil", "pen", "brush", "canvas", "book", "magazine",
    "newspaper", "letter", "email", "phone", "computer", "laptop", "tablet", "screen", "keyboard", "mouse",
    "camera", "video", "photo", "picture", "image", "sound", "music", "noise", "voice", "song",
    "dance", "game", "sport", "ball", "bat", "stick", "net", "goal", "score", "win",
    "lose", "draw", "team", "player", "coach", "referee", "fan", "stadium", "arena", "gym",
    "run", "walk", "jump", "hop", "skip", "swim", "fly", "climb", "crawl", "drive",
    "ride", "sail", "row", "dive", "surf", "ski", "skate", "sled", "slide", "swing",
    "eat", "drink", "sleep", "wake", "dream", "think", "feel", "see", "hear", "smell",
    "taste", "touch", "hold", "carry", "push", "pull", "lift", "drop", "throw", "catch",
    "hit", "kick", "punch", "slap", "bite", "scratch", "cut", "break", "fix", "build",
    "create", "destroy", "open", "close", "lock", "unlock", "hide", "seek", "find", "lose",
    "buy", "sell", "pay", "cost", "price", "money", "cash", "coin", "bill", "check",
    "credit", "debit", "bank", "store", "shop", "market", "mall", "online", "internet", "web",
    "site", "page", "link", "click", "tap", "swipe", "scroll", "type", "text", "chat",
    "call", "speak", "talk", "listen", "watch", "read", "write", "learn", "teach", "study",
    "work", "play", "rest", "relax", "wait", "hurry", "stop", "go", "start", "finish",
    "begin", "end", "complete", "continue", "pause", "resume", "repeat", "change", "stay", "leave",
    "arrive", "depart", "return", "move", "stay", "live", "die", "born", "grow", "shrink",
    "rise", "fall", "stand", "sit", "lie", "kneel", "bow", "wave", "smile", "frown",
    "laugh", "cry", "shout", "whisper", "scream", "moan", "groan", "sigh", "gasp", "yawn",
    "sneeze", "cough", "hiccup", "burp", "blink", "wink", "nod", "shake", "shrug", "point",
    "clap", "snap", "stomp", "march", "tiptoe", "sneak", "rush", "dash", "sprint", "jog",
    "hike", "trek", "travel", "journey", "voyage", "trip", "tour", "visit", "explore", "discover",
    "invent", "design", "plan", "organize", "manage", "lead", "follow", "serve", "help", "assist",
    "support", "guide", "direct", "control", "rule", "govern", "protect", "defend", "attack", "fight",
    "war", "peace", "love", "hate", "like", "dislike", "want", "need", "wish", "hope",
    "believe", "doubt", "trust", "suspect", "know", "guess", "wonder", "ask", "answer", "question",
    "mystery", "magic", "power", "energy", "force", "spirit", "soul", "mind", "body", "heart",
    "blood", "bone", "skin", "muscle", "nerve", "brain", "eye", "ear", "nose", "mouth",
    "lip", "tooth", "tongue", "hand", "finger", "thumb", "fist", "arm", "shoulder", "chest",
    "back", "leg", "foot", "toe", "knee", "ankle", "heel", "shadow", "shade", "light",
    "reflection", "mirror", "glass", "window", "door", "wall", "floor", "ceiling", "roof", "room"
]

ALL_COLORS = [
    364, 217, 359, 18, 125, 361, 192, 351, 352, 5, 153, 1007, 101, 1025, 
    330, 135, 305, 11, 1026, 321, 107, 310, 317, 29, 105, 24, 334, 199, 
    1002, 1001
]

SKIN_TONES = [364, 217, 359, 18, 125, 361, 192, 351, 352, 5, 153]

FREE_HAIRS = [376548738, 376524487, 553859542, 86498048, 63690008]
FREE_SHIRTS = [144076358, 398635081, 607785314, 398633581, 144076358, 3670737444, 382537702, 4047884046, 4047886060, 398634295, 382538059]
FREE_PANTS = [382537569, 382537806, 398633812, 382538503, 6984763785, 144076760]
FREE_SHOES = [894, 382537950]

def get_proxies():
    try:
        with open(PROXIES_FILE, 'r') as f:
            proxies = [line.strip() for line in f if line.strip()]
        if not proxies:
            return None
        return cycle(proxies)
    except FileNotFoundError:
        return None

proxy_pool = get_proxies()

def get_random_color():
    if random.randint(1, 40) == 1:
        return random.choice(ALL_COLORS)
    return random.choice(SKIN_TONES)

def get_random_bio():
    length = random.randint(3, 15)
    return " ".join(random.sample(BIO_WORDS, length))

def get_base_headers():
    return {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'origin': 'https://www.roblox.com',
        'referer': 'https://www.roblox.com/',
        'sec-ch-ua': '"Brave";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36'
    }

def get_csrf_token(session):
    try:
        resp = session.post("https://auth.roblox.com/v2/logout")
        if "x-csrf-token" in resp.headers:
            return resp.headers["x-csrf-token"]
    except:
        pass
    return None

def get_user_id(session):
    try:
        r = session.get("https://users.roblox.com/v1/users/authenticated")
        if r.status_code == 200:
            return r.json().get("id")
    except:
        pass
    return None

def buy_free_item(session, user_id, asset_id):
    try:
        url = f"https://catalog.roblox.com/v1/catalog/items/{asset_id}/details?itemType=asset"
        r = session.get(url)
        if r.status_code != 200:
            return False
            
        data = r.json()
        prod_id = data.get("productId")
        seller = data.get("creatorTargetId")
        
        if not prod_id:
            return False

        buy_url = f"https://economy.roblox.com/v1/purchases/products/{prod_id}"
        payload = {
            "expectedCurrency": 1,
            "expectedPrice": 0,
            "expectedSellerId": seller
        }
        
        resp = session.post(buy_url, json=payload)
        
        if resp.status_code == 200 or "AlreadyOwned" in resp.text:
            return True
        return False
    except:
        return False

def humanize_avatar(cookie):
    start = time.time()
    
    proxy = next(proxy_pool) if proxy_pool else None
    proxies = {"http": proxy, "https": proxy} if proxy else None
    
    s = requests.Session(impersonate="chrome120")
    s.proxies = proxies
    s.cookies.set(".ROBLOSECURITY", cookie, domain=".roblox.com")
    s.headers.update(get_base_headers())

    try:
        uid = get_user_id(s)
        if not uid:
            return

        token = get_csrf_token(s)
        if not token:
            return
            
        s.headers["x-csrf-token"] = token

        scales = {
            "height": round(random.uniform(0.95, 1.05), 2),
            "width": round(random.uniform(0.70, 1.00), 2),
            "head": 1,
            "proportion": 0,
            "bodyType": round(random.uniform(0, 0.99), 2)
        }
        headers = get_base_headers()
        headers.update({
            "content-type": "application/json;charset=UTF-8",
            "x-csrf-token": token
        })
        
        s.post('https://avatar.roblox.com/v1/avatar/set-scales', json=scales, headers=headers)

        color_id = get_random_color()
        colors = {
            "headColorId": color_id,
            "torsoColorId": color_id,
            "rightArmColorId": color_id,
            "leftArmColorId": color_id,
            "rightLegColorId": color_id,
            "leftLegColorId": color_id
        }
        s.post('https://avatar.roblox.com/v1/avatar/set-body-colors', json=colors, headers=headers)

        if random.randint(1, 10) == 1:
            form_h = get_base_headers()
            form_h.update({
                "content-type": "application/x-www-form-urlencoded",
                "x-csrf-token": token
            })
            s.post('https://users.roblox.com/v1/description', data={'description': get_random_bio()}, headers=form_h)

        hair = random.choice(FREE_HAIRS)
        shirt = random.choice(FREE_SHIRTS)
        pants = random.choice(FREE_PANTS)
        shoes = random.choice(FREE_SHOES)
        
        items = [hair, shirt, pants, shoes]

        with ThreadPoolExecutor(max_workers=4) as ex:
            futures = [ex.submit(buy_free_item, s, uid, item) for item in items]
            wait(futures)

        av_resp = s.get("https://avatar.roblox.com/v1/avatar")
        if av_resp.status_code == 200:
            assets = av_resp.json().get("assets", [])
            keep = [17, 27, 28, 29, 30, 31, 48, 49, 50, 51, 52, 53, 54, 55, 56, 61, 78]

            final = []
            for a in assets:
                if a.get("assetType", {}).get("id") in keep:
                    final.append({"id": a.get("id")})

            for item_id in items:
                final.append({"id": item_id})

            url = "https://avatar.roblox.com/v2/avatar/set-wearing-assets"
            r = s.post(url, json={"assets": final}, headers=headers)
            
            if r.status_code == 200:
                elapsed = round(time.time() - start, 2)
                print(f"{Fore.BLUE}[HUMANIZED] {uid} | {elapsed}s")
                
                with open(OUTPUT_FILE, 'a') as f:
                    f.write(f"{cookie}\n")

    except:
        pass

def main():
    try:
        with open(COOKIES_FILE, 'r') as f:
            cookies = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Please create '{COOKIES_FILE}'.")
        return

    if not cookies:
        print("No cookies found.")
        return

    with ThreadPoolExecutor(max_workers=200) as ex:
        ex.map(humanize_avatar, cookies)

if __name__ == "__main__":
    main()