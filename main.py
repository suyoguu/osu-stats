from ossapi import Ossapi

CLIENT_ID = "65748"
CLIENT_SECRET = "WtrQOgwdlvmZoKWSTTpl1thGsXSU1fhmbaQ0J3NS"

api = Ossapi(CLIENT_ID, CLIENT_SECRET)

user = api.user("suyogu")
print(f"User: {user.username}, Global Rank: {user.statistics.global_rank}, Country Rank: {user.statistics.country_rank}")