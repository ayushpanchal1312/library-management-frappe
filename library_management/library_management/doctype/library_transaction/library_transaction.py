# Copyright (c) 2026, Ayush and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class LibraryTransaction(Document):
	def validate(self):
		self.validate_member_fine()
		self.validate_book_limit()
		self.validate_article_available()

	def validate_member_fine(self):
		member = frappe.get_doc(
			"Library Member",
			self.member
		)
		if member.total_unpaid_fines > 50:
			frappe.throw("Member has unpaid fines above $50")
	
	def validate_book_limit(self):
		issued_books = frappe.db.count(
			"Library Transaction",
			{
				"member":self.member,
				"status":"Issued"
			}
		)
		if issued_books >= 3:
			frappe.throw("Maximum 3 books allowed")
	
	def validate_article_available(self):
		article = frappe.get_doc(
			"Article",
			self.article
		)
		if article.status != "Available":
			frappe.throw(f"{article.name} is not avilable")
	
	def on_submit(self):
		article = frappe.get_doc(
			"Article",
			self.article
		)
		article.status = "Issued"
		article.save()
	
	def on_cancle(self):
		article = frappe.get_doc(
			"Article",
			self.article
		)
		article.status = "Available"
		article.save()
	
