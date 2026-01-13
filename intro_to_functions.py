# items=['sql','123','python']
# result = list(filter(lambda x: x.isalpha(), items))
# print(result)
##############################################################
# products=[
# {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},{'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock':
# False}]
# in_stock_products=list(filter(lambda product:product['instock']== True, products))
# print(in_stock_products)
############################################################################################
# def calculate_sum(start, end):
#     total = 0
#     for i in range(start, end + 1):
#         total += i
#     return(total)
# result=calculate_sum(1,3)
# print(result)
#########################################################################################
# course = [
#     {'title': 'Ancient Civilizations', 'genre': 'history'},
#     {'title': 'Corporate Finance', 'genre': 'commerce'},
#     {'title': 'Modern World History', 'genre': 'history'}
# ]

# history_courses = list(filter(lambda c: c['genre'] == 'history', course))

# for c in history_courses:
#     print(c)
#####################################################################################
# emails = [
#     "user1@gmail.com",
#     "offer@spam.com",
#     "admin@company.org",
#     "promo@ads.net",
#     "info@spam.com"
# ]

# blacklist = ["spam.com", "ads.net"]


# spam_emails = list(
#     filter(lambda email: email.split("@")[1] in blacklist, emails)
# )

# print("Spam Emails:")
# for email in spam_emails:
#     print(email)
###################################################################################
# price = [100, 50, 200, 75]

# discounted_prices = list(map(lambda p: p * 0.8, price))

# print("Discounted Prices:", discounted_prices)
############################################################################
# def remove_at_idx(lst, idx):
#     if idx < 0 or idx >= len(lst):
#         return lst[:]  

#     return lst[:idx] + lst[idx + 1:]
################################################################
# text = input("Enter a string: ")

# cleaned_text = "".join(
#     ch if ch.isalnum() else "#" for ch in text
# )

# print("Cleaned string:", cleaned_text)
###############################################################
