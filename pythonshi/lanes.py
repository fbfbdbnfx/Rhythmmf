
class lane():
	def __init__(self, timings,key):
		self.timings = timings
		self.key = key
		self.hit_notes = []
		self.misses=0
	def remove_missed(self, game_time):
		if not self.timings:
			return False
		if game_time - self.timings[0] > 0.15:
			self.timings.remove(self.timings[0])
			return True
		return False
	def remove_scored(self, game_time):
		if not self.timings:
			return False
		if abs(game_time - self.timings[0]) <= 0.15:
			self.timings.remove(self.timings[0])
			return True
		return False
