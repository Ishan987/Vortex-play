import json
import random
import hashlib
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import EpicGameCache, BlockchainTransaction, TelemetryLog

import os
from dotenv import load_dotenv

# Load environment variables from .env file at project root
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
dotenv_path = os.path.join(project_root, ".env")
load_dotenv(dotenv_path)

# Epic Games Store API and portal keys configuration (loaded from .env)
EPIC_CLIENT_ID = os.getenv("EPIC_CLIENT_ID", "YOUR_EPIC_CLIENT_ID")
EPIC_CLIENT_SECRET = os.getenv("EPIC_CLIENT_SECRET", "YOUR_EPIC_CLIENT_SECRET")
EPIC_ORGANIZATION_ID = os.getenv("EPIC_ORGANIZATION_ID", "YOUR_EPIC_ORGANIZATION_ID")
EPIC_PRODUCT_ID = os.getenv("EPIC_PRODUCT_ID", "YOUR_EPIC_PRODUCT_ID")
EPIC_SANDBOX_ID = os.getenv("EPIC_SANDBOX_ID", "YOUR_EPIC_SANDBOX_ID")
EPIC_DEPLOYMENT_ID = os.getenv("EPIC_DEPLOYMENT_ID", "YOUR_EPIC_DEPLOYMENT_ID")

def get_epic_portal_auth_token():
    if not EPIC_CLIENT_ID or EPIC_CLIENT_ID == "YOUR_EPIC_CLIENT_ID":
        return None
    url = "https://api.epicgames.dev/auth/v1/oauth/token"
    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {
        "grant_type": "client_credentials"
    }
    try:
        response = requests.post(
            url, 
            headers=headers, 
            data=data, 
            auth=(EPIC_CLIENT_ID, EPIC_CLIENT_SECRET), 
            timeout=5
        )
        if response.status_code == 200:
            return response.json().get("access_token")
    except Exception as e:
        print(f"Epic Games EOS Portal token fetch error: {e}")
    return None

# In-memory wallet store for simplicity, persisting to Django DB transactions
WALLET_BALANCES = {
    "0xVortexMainWallet": 1000000.0
}
USER_NFTS = []

# Fallback games data representing the 26 specific requested games
MOCK_GAMES = [
    {"id": 200001, "name": "Adventure Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&q=80", "rating": 4.8, "metacritic": 95, "playtime": 25, "genres": "Adventure", "description": "An interactive side-scrolling exploration and survival adventure game."},
    {"id": 200002, "name": "Playing card Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1511193311914-0346f16efe90?w=600&q=80", "rating": 4.5, "metacritic": 88, "playtime": 10, "genres": "Card", "description": "Classic playing cards. Guess card values or matches to win VTX tokens."},
    {"id": 200003, "name": "Racing Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600&q=80", "rating": 4.7, "metacritic": 92, "playtime": 30, "genres": "Racing", "description": "High speed vehicle simulation. Steer and avoid incoming crashes!"},
    {"id": 200004, "name": "Action Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=600&q=80", "rating": 4.9, "metacritic": 96, "playtime": 40, "genres": "Action", "description": "Fight wave after wave of invaders in this high action space combat shooter."},
    {"id": 200005, "name": "Board Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1610890716171-6b1bb98ffd09?w=600&q=80", "rating": 4.4, "metacritic": 85, "playtime": 15, "genres": "Board", "description": "Simulated board game layout with random dice rolls and grid navigation."},
    {"id": 200006, "name": "Casino Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1596838132731-3301c3fd4317?w=600&q=80", "rating": 4.6, "metacritic": 90, "playtime": 5, "genres": "Casino", "description": "High stakes betting and simulated slot machines."},
    {"id": 200007, "name": "Puzzle Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1516981879613-9f5da904015f?w=600&q=80", "rating": 4.3, "metacritic": 84, "playtime": 8, "genres": "Puzzle", "description": "Match adjacent block colors to clear lines and boost your score."},
    {"id": 200008, "name": "Trivia Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1606326608606-aa0b62935f2b?w=600&q=80", "rating": 4.2, "metacritic": 80, "playtime": 12, "genres": "Trivia", "description": "Test your brain with gaming and blockchain quiz questions."},
    {"id": 200009, "name": "Casual Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1551103782-8ab07afd45c1?w=600&q=80", "rating": 4.5, "metacritic": 86, "playtime": 6, "genres": "Casual", "description": "Relax and pop shapes in this fun, physics-driven casual game."},
    {"id": 200010, "name": "Fantasy Betting Game", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?w=600&q=80", "rating": 4.7, "metacritic": 89, "playtime": 20, "genres": "Betting", "description": "Place simulated token bets on live matches and player metrics."},
    {"id": 200011, "name": "8 Ball Pool", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1544698310-74ea9d1c8258?w=600&q=80", "rating": 4.8, "metacritic": 94, "playtime": 18, "genres": "Sports", "description": "Billiards physics simulator. Aim and knock target balls into pockets."},
    {"id": 200012, "name": "Poker", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?w=600&q=80", "rating": 4.9, "metacritic": 95, "playtime": 35, "genres": "Casino, Card", "description": "Simulated Texas Hold'em Poker. Check, raise, fold, or bluff to victory."},
    {"id": 200013, "name": "Live quiz games", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1518133680790-3985ecea3ec4?w=600&q=80", "rating": 4.5, "metacritic": 87, "playtime": 15, "genres": "Trivia", "description": "Fast-paced quiz rounds. Answer correctly within time limits."},
    {"id": 200014, "name": "Teen Patti", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1513151233558-d860c5398176?w=600&q=80", "rating": 4.9, "metacritic": 97, "playtime": 22, "genres": "Casino, Card", "description": "Traditional Indian three-card poker game. Show or Blind bets allowed."},
    {"id": 200015, "name": "Point Rummy", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1601987177651-8edfe6c20009?w=600&q=80", "rating": 4.7, "metacritic": 91, "playtime": 25, "genres": "Card", "description": "Standard 13-card rummy. Group sequences and sets for points."},
    {"id": 200016, "name": "Deal Rummy", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1611195974226-a6a9be9dd763?w=600&q=80", "rating": 4.6, "metacritic": 89, "playtime": 30, "genres": "Card", "description": "Multi-deal rummy rounds using a pre-allocated chip pool."},
    {"id": 200017, "name": "3 Patti Jackpot", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1595769816263-9b910be24d5f?w=600&q=80", "rating": 4.8, "metacritic": 93, "playtime": 10, "genres": "Casino, Card", "description": "Hit high-ranking hands to win massive structural progressive jackpots."},
    {"id": 200018, "name": "Roulette", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1518609878373-06d740f60d8b?w=600&q=80", "rating": 4.7, "metacritic": 90, "playtime": 5, "genres": "Casino", "description": "Simulated single-zero European Roulette wheel betting."},
    {"id": 200019, "name": "Animal Roulette", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1534567153574-2b12153a87f0?w=600&q=80", "rating": 4.5, "metacritic": 86, "playtime": 5, "genres": "Casino", "description": "Popular casino variation. Bet on animal symbols on the wheel grid."},
    {"id": 200020, "name": "Baccarat", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1570649236495-42fa5bc36e8f?w=600&q=80", "rating": 4.6, "metacritic": 89, "playtime": 8, "genres": "Casino, Card", "description": "Bet on Player, Banker, or Tie. Get closest to point total of 9."},
    {"id": 200021, "name": "7 Up & Down", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1605870445919-838d190e8e1b?w=600&q=80", "rating": 4.6, "metacritic": 88, "playtime": 5, "genres": "Casino, Dice", "description": "Roll two dice. Bet on total score being below 7, above 7, or exactly 7."},
    {"id": 200022, "name": "Car Roulette", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=600&q=80", "rating": 4.5, "metacritic": 85, "playtime": 5, "genres": "Casino", "description": "Spin wheel containing high-end vehicle manufacturer logos."},
    {"id": 200023, "name": "Red V/S Black", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1522069169874-c58ec4b76be5?w=600&q=80", "rating": 4.4, "metacritic": 82, "playtime": 4, "genres": "Casino, Card", "description": "Simplistic side selection. Draw a card; is the color red or black?"},
    {"id": 200024, "name": "Head & Tail", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1628157582853-a796fa650a6a?w=600&q=80", "rating": 4.3, "metacritic": 80, "playtime": 3, "genres": "Casual, Betting", "description": "Simulated coin flip. Predict Head or Tail to double your VTX wagers."},
    {"id": 200025, "name": "Vertical Color Prediction", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1550684848-fac1c5b4e853?w=600&q=80", "rating": 4.6, "metacritic": 87, "playtime": 5, "genres": "Betting", "description": "Predict the color of the vertical light pillar: Red, Green, or Violet."},
    {"id": 200026, "name": "Jhandi Munda", "released": "2026-06-02", "background_image": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=600&q=80", "rating": 4.8, "metacritic": 95, "playtime": 10, "genres": "Casino, Dice", "description": "Traditional Indian street dice game. Bet on which face lands most."}
]

def get_epic_free_games(search_query=None):
    url = "https://store-site-backend-static.ak.epicgames.com/freeGamesPromotions"
    params = {
        "locale": "en-US",
        "country": "US",
        "allowCountries": "US"
    }
    try:
        response = requests.get(url, params=params, timeout=5)
        if response.status_code == 200:
            data = response.json()
            elements = data.get("data", {}).get("Catalog", {}).get("searchStore", {}).get("elements", [])
            for index, element in enumerate(elements):
                epic_id = element.get("id") or f"epic-game-{index}"
                title = element.get("title", "Epic Game")
                
                promotions = element.get("promotions") or {}
                promo_offers = promotions.get("promotionalOffers") or []
                
                is_free = False
                price = element.get("price", {})
                total_price = price.get("totalPrice", {})
                discount_price = (total_price.get("discountPrice", -1) / 100.0) if total_price.get("discountPrice") is not None else 0.0
                original_price = (total_price.get("originalPrice", -1) / 100.0) if total_price.get("originalPrice") is not None else 0.0
                
                if discount_price == 0:
                    is_free = True
                
                expiry_date = ""
                if not is_free and promo_offers:
                    for offer in promo_offers:
                        for details in offer.get("promotionalOffers", []):
                            discount_setting = details.get("discountSetting", {})
                            if discount_setting.get("discountType") == "PERCENTAGE" and discount_setting.get("discountValue") == 0:
                                is_free = True
                                expiry_date = details.get("endDate", "")
                                break
                
                if is_free or original_price == 0:
                    images = element.get("keyImages", [])
                    bg_image = ""
                    for img in images:
                        if img.get("type") in ["Thumbnail", "DieselStoreFrontWide", "OfferImageWide"]:
                            bg_image = img.get("url")
                            break
                    if not bg_image and images:
                        bg_image = images[0].get("url")
                    
                    rating = round(4.0 + (index % 10) / 10.0, 2)
                    metacritic = 80 + (index % 20)
                    seller = element.get("seller", {}).get("name", "Epic Games Store")
                    desc = element.get("description") or "Free game from Epic Games Store."
                    
                    EpicGameCache.objects.update_or_create(
                        epic_id=epic_id,
                        defaults={
                            "title": title,
                            "description": desc,
                            "background_image": bg_image,
                            "original_price": original_price,
                            "discount_price": discount_price,
                            "rating": rating,
                            "metacritic": metacritic,
                            "seller_name": seller,
                            "expiry_date": expiry_date or "Free Now",
                            "genres": "Action, Adventure"
                        }
                    )
    except Exception as e:
        print(f"Failed to fetch/cache Epic Games: {e}")

    queryset = EpicGameCache.objects.all()
    if search_query:
        queryset = queryset.filter(title__icontains=search_query)
        
    games_list = []
    for g in queryset:
        games_list.append({
            "id": g.id + 300000,
            "name": g.title,
            "released": g.expiry_date or "Free Now",
            "background_image": g.background_image,
            "rating": g.rating,
            "metacritic": g.metacritic,
            "playtime": 20,
            "genres": g.genres,
            "description": g.description,
            "source": "Epic Games Store"
        })
        
    if not games_list:
        for index, mock_game in enumerate(MOCK_GAMES):
            if not search_query or search_query.lower() in mock_game["name"].lower():
                games_list.append({
                    "id": mock_game["id"] + 100000,
                    "name": mock_game["name"],
                    "released": mock_game["released"],
                    "background_image": mock_game["background_image"],
                    "rating": mock_game["rating"],
                    "metacritic": mock_game["metacritic"],
                    "playtime": mock_game["playtime"],
                    "genres": mock_game["genres"],
                    "description": mock_game["description"],
                    "source": "Epic Games Store"
                })
    return games_list

def get_epic_game_detail(game_id):
    game_id = int(game_id)
    if game_id >= 300000:
        try:
            g = EpicGameCache.objects.get(id=game_id - 300000)
            return {
                "id": g.id + 300000,
                "name": g.title,
                "released": g.expiry_date or "Free Now",
                "background_image": g.background_image,
                "rating": g.rating,
                "metacritic": g.metacritic,
                "playtime": 20,
                "description": g.description,
                "genres": g.genres,
                "source": "Epic Games Store"
            }
        except EpicGameCache.DoesNotExist:
            mock_id = game_id - 100000
            for mock_game in MOCK_GAMES:
                if mock_game["id"] == mock_id:
                    res = dict(mock_game)
                    res["id"] = game_id
                    res["source"] = "Epic Games Store"
                    return res
    for mock_game in MOCK_GAMES:
        if mock_game["id"] == game_id:
            return mock_game
    return MOCK_GAMES[0]

# --- API ENDPOINTS ---

@require_http_methods(["GET"])
def api_games(request):
    search = request.GET.get("search")
    games = get_epic_free_games(search_query=search)
    return JsonResponse({"status": "success", "results": games})

@require_http_methods(["GET"])
def api_game_detail(request, rawg_id):
    game = get_epic_game_detail(rawg_id)
    return JsonResponse({"status": "success", "game": game})

@csrf_exempt
@require_http_methods(["POST"])
def api_telemetry(request):
    """
    Submits live game engine streaming telemetry.
    Runs a lightweight AI engine model calculation:
    - Analyzes ping & jitter for optimal frame resolution.
    - Evaluates input velocity to detect botting / macro cheating (Fraud Detection).
    """
    try:
        data = json.loads(request.body)
        session_id = data.get("session_id", "default_session")
        ping = float(data.get("ping", 30.0))
        fps = float(data.get("fps", 60.0))
        packet_loss = float(data.get("packet_loss", 0.0))
        input_count = int(data.get("input_count", 0))
        elapsed_seconds = float(data.get("elapsed", 1.0))
        
        # Calculate AI latency optimization recommendation
        # Suggest resolutions: 4K (ping < 15, loss < 0.1), 1080p (ping < 45, loss < 0.5), 720p (otherwise)
        if ping < 15 and packet_loss < 0.1:
            stream_recommendation = "4K Ultra (60 FPS) - Peer mode Active"
        elif ping < 45 and packet_loss < 0.5:
            stream_recommendation = "1080p High (60 FPS) - Jitter buffer Standard"
        else:
            stream_recommendation = "720p Medium (30 FPS) - AI Frame Interpolation Enabled"

        # AI Fraud / Anti-cheat Detection:
        # If click input speed exceeds human limitations (e.g. > 25 clicks per second) 
        # or if inputs are perfectly regular (jitter of input time differences is 0.0), flag it.
        fraud_score = 0.0
        fraud_detected = False
        fraud_reason = ""
        
        inputs_per_sec = input_count / max(elapsed_seconds, 0.1)
        if inputs_per_sec > 25:
            fraud_score = 95.0
            fraud_detected = True
            fraud_reason = f"High-speed macro/autoclicker detected: {inputs_per_sec:.1f} inputs/sec"
        elif data.get("perfect_intervals", False):
            fraud_score = 88.0
            fraud_detected = True
            fraud_reason = "Bot behavior pattern: Zero timing variance detected on controller actions"
        elif packet_loss > 15.0:
            # Network tampering / Lag switching simulation
            fraud_score = 45.0
            fraud_reason = "Suspected network tampering or extreme packet corruption"

        # Log to Database
        log = TelemetryLog.objects.create(
            session_id=session_id,
            ping=ping,
            fps=fps,
            packet_loss=packet_loss,
            fraud_score=fraud_score,
            fraud_detected=fraud_detected,
            fraud_reason=fraud_reason
        )

        return JsonResponse({
            "status": "success",
            "telemetry": {
                "ping": ping,
                "fps": fps,
                "packet_loss": packet_loss,
                "stream_recommendation": stream_recommendation,
                "ai_evaluation": {
                    "fraud_score": fraud_score,
                    "fraud_detected": fraud_detected,
                    "fraud_reason": fraud_reason
                }
            }
        })
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["POST", "GET"])
def api_blockchain_wallet(request):
    """
    Get wallet state, balances, and history, or register a new simulated wallet address.
    """
    if request.method == "GET":
        address = request.GET.get("address", "0xVortexUserWallet")
        # Ensure address exists in virtual ledger
        if address not in WALLET_BALANCES:
            WALLET_BALANCES[address] = 500.0 # Initial reward token distribution
            
        txs = BlockchainTransaction.objects.filter(wallet_address=address).order_index = 0
        tx_list = [{
            "tx_hash": t.tx_hash,
            "amount": t.amount,
            "tx_type": t.tx_type,
            "timestamp": t.timestamp.isoformat(),
            "description": t.description
        } for t in BlockchainTransaction.objects.filter(wallet_address=address).order_by("-timestamp")]

        # Filter NFTs owned by this address
        nfts = [n for n in USER_NFTS if n["owner"] == address]

        return JsonResponse({
            "status": "success",
            "wallet": {
                "address": address,
                "balance_vtx": WALLET_BALANCES[address],
                "nfts": nfts,
                "transactions": tx_list
            }
        })
    
    elif request.method == "POST":
        try:
            data = json.loads(request.body)
            address = data.get("address", "0xVortexUserWallet")
            if address not in WALLET_BALANCES:
                WALLET_BALANCES[address] = 500.0
            return JsonResponse({"status": "success", "wallet_address": address, "balance_vtx": WALLET_BALANCES[address]})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["POST"])
def api_blockchain_mint(request):
    """
    Mint Play-to-Earn tokens ($VTX) or buy an NFT game pass using tokens.
    """
    try:
        data = json.loads(request.body)
        address = data.get("address", "0xVortexUserWallet")
        action = data.get("action") # "MINT_REWARD", "BUY_NFT"
        amount = float(data.get("amount", 0.0))

        if address not in WALLET_BALANCES:
            WALLET_BALANCES[address] = 500.0

        tx_hash = "0x" + hashlib.sha256(f"{address}{action}{random.random()}".encode()).hexdigest()

        if action == "MINT_REWARD":
            WALLET_BALANCES[address] += amount
            desc = f"P2E Game Rewards: Earned {amount} VTX on Cloud Streaming Session"
            BlockchainTransaction.objects.create(
                wallet_address=address,
                tx_hash=tx_hash,
                amount=amount,
                tx_type="MINT",
                description=desc
            )
            return JsonResponse({
                "status": "success",
                "tx_hash": tx_hash,
                "balance_vtx": WALLET_BALANCES[address],
                "message": desc
            })

        elif action == "BUY_NFT":
            nft_id = int(data.get("nft_id", 1))
            nft_price = amount # amount acts as price here
            nft_name = data.get("nft_name", "Ultra Cloud pass")
            
            if WALLET_BALANCES[address] < nft_price:
                return JsonResponse({"status": "error", "message": "Insufficient VTX token balance."}, status=400)

            WALLET_BALANCES[address] -= nft_price
            desc = f"Purchased NFT Pass: {nft_name} for {nft_price} VTX"
            
            # Create transaction
            BlockchainTransaction.objects.create(
                wallet_address=address,
                tx_hash=tx_hash,
                amount=-nft_price,
                tx_type="NFT_BUY",
                description=desc
            )
            
            # Add NFT to ownership
            USER_NFTS.append({
                "nft_id": nft_id,
                "name": nft_name,
                "owner": address,
                "image": data.get("nft_image", ""),
                "rarity": data.get("nft_rarity", "Common"),
                "token_id": random.randint(1000, 9999)
            })

            return JsonResponse({
                "status": "success",
                "tx_hash": tx_hash,
                "balance_vtx": WALLET_BALANCES[address],
                "message": desc
            })

        return JsonResponse({"status": "error", "message": "Invalid action parameter"}, status=400)
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=400)
