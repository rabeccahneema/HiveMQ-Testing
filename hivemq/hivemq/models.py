from django.db import models

class SensorData(models.Model):
    timestamp=models.DateTimeField(auto_now_add=True)
    temperature=models.FloatField()
    humidity=models.FloatField()

    def __str__(self):
        return f"SensorData at {self.timestamp}: Temp={self.temperature}, Humidity={self.humidity}"
    

