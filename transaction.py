from datetime import datetime

class Transaction():
	def __init__(self, date: datetime, description: str, amount: float, category: str = None):
		self.date = date
		self.description = description
		self.amount = amount
		self.category = category

	def __repr__(self):
		return f"( date={self.date} desc={self.description[:10]}) amt={self.amount} cat={self.category} )"

	def __lt__(self, other):
	        return self.date < other.date
