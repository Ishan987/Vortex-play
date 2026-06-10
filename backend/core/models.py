from django.db import models

class EpicGameCache(models.Model):
    epic_id = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    background_image = models.URLField(max_length=500, null=True, blank=True)
    original_price = models.FloatField(default=0.0)
    discount_price = models.FloatField(default=0.0)
    genres = models.CharField(max_length=255, blank=True, default="Action, Adventure")
    rating = models.FloatField(default=4.5)
    metacritic = models.IntegerField(default=80, null=True, blank=True)
    seller_name = models.CharField(max_length=255, blank=True, default="")
    expiry_date = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.title

class BlockchainTransaction(models.Model):
    wallet_address = models.CharField(max_length=100)
    tx_hash = models.CharField(max_length=66, unique=True)
    amount = models.FloatField()
    tx_type = models.CharField(max_length=20) # e.g. "MINT", "REWARD", "TRANSFER", "NFT_BUY"
    timestamp = models.DateTimeField(auto_now_add=True)
    description = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.tx_type} - {self.amount} VTX ({self.tx_hash[:10]}...)"

class TelemetryLog(models.Model):
    session_id = models.CharField(max_length=100, db_index=True)
    ping = models.FloatField()
    fps = models.FloatField()
    packet_loss = models.FloatField()
    fraud_score = models.FloatField(default=0.0)
    fraud_detected = models.BooleanField(default=False)
    fraud_reason = models.CharField(max_length=255, blank=True, default="")
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Telemetry {self.session_id} - Ping: {self.ping}ms - Fraud: {self.fraud_detected}"
