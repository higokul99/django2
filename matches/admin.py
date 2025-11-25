from django.contrib import admin
from .models import Match, PlayerPerformance

@admin.register(PlayerPerformance)
class PlayerPerformanceAdmin(admin.ModelAdmin):
    list_display = ('player', 'match', 'runs_scored', 'wickets_taken', 'strike_rate_display', 'bowling_economy_display')
    list_filter = ('match', 'player')
    search_fields = ('player__user__username',)

    @admin.display(description='Strike Rate')
    def strike_rate_display(self, obj):
        return f"{obj.strike_rate:.2f}"

    @admin.display(description='Bowling Economy')
    def bowling_economy_display(self, obj):
        return f"{obj.bowling_economy:.2f}"

admin.site.register(Match)
