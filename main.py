import banner, message, url_regex
import time
import gemini_check

score = 0

messages = ["Initializing Phikill.....", "Loading all modules", "System ready", "Ready to find Phishing or not!"]

for mess in messages:
    print(mess)
    time.sleep(0.5)

banner.show()

print("==============Find Phishing or not!==============")
print("==============Ready when you are!================")


print("Enter text: ")
text = input()
while len(text) == 0:
    print("Enter valid data:  ")
    text=input()

message.show()

# checks for urgency using a list of pre-defined words
phis_data = (
    "urgent",
    "immediately",
    "immediate action",
    "act now",
    "asap",
    "right away",
    "within 24 hours",
    "within 48 hours",
    "limited time",
    "expires today",
    "final notice",
    "last chance",
    "time sensitive",
    "respond now",
    "fast",
    "quick response",
    "don't delay",
    "take action now",
    "account will be closed",
    "account suspended",
    "verify immediately",
    "confirm now",
    "security alert",
    "unusual activity detected",
    "payment required immediately",
    "account will be suspended",
    "account will be closed",
    "action required",
    "immediate action required",
    "failure to comply",
    "legal action",
    "unauthorized access",
    "security alert",
    "fraud detected"
)

print("=============CHECKING FOR SENSE OF URGENCY=============")
data_t = []
for data in phis_data:
    if (data.lower()) in text.lower():
        data_t.append(data)
data_t_len = len(data_t)

if (data_t_len >= 2):
    print("Sense of fake urgency.")
    print("It includes the following words:", tuple(data_t))
    print("That is total of "+ str(data_t_len) + " words.")
else:
    print("No sense of fake urgency.")


# url_regex using url_regex.py
print("=============CHECKING FOR URL\'S=============")

url = url_regex.regex(text)

if url:
    print("URL found.")
    if len(url) > 0:
        print("-", url)

else:
    print("No URL found.")

# Money/Reward bait
too_good_offer_words = [
    "free money",
    "guaranteed",
    "100'%' guaranteed",
    "instant cash",
    "quick money",
    "easy money",
    "no risk",
    "risk free",
    "double your money",
    "earn daily",
    "get paid today",
    "limited investment",
    "high returns",
    "assured returns"
]

print("=============CHECKING FOR MONEY/REWARD BAIT=============")



data_mrb = []
for datas in too_good_offer_words:
    if (datas.lower() in text.lower()):
        data_mrb.append(datas)

if len(data_mrb) > 0:
    print("It contains Money/Reward bait: ")
    print(data_mrb)
else:
    print("No Money/Reward bait.")

# Free / giveaway bait

print("=============CHECKING FOR FREE/GIVEAWAY BAIT=============")


giveaway_words = [
    "free gift",
    "free reward",
    "you have won",
    "winner",
    "congratulations",
    "claim now",
    "claim your prize",
    "exclusive reward",
    "lucky winner",
    "selected user"
]

data_gw = []

for datas1 in giveaway_words:
    if datas1.lower() in text.lower():
        data_gw.append(datas1)

if len(data_gw) > 0:
    print("It contains text related to giveaway: ")
    print(data_gw)

else:
    print("No text related to giveaway.")

# Financial/account bait

financial_lure_words = [
    "cashback",
    "refund",
    "bonus",
    "reward points",
    "credit alert",
    "wallet credit",
    "pending payout",
    "unclaimed money"
]

print("=============CHECKING FOR FINANCIAL/ACCOUNT BAIT=============")

data_fab = []
for datas2 in financial_lure_words:
    if datas2.lower() in text.lower():
        data_fab.append(datas2)

if len(data_fab) > 0:
    print("Text related to financial/account bait found.")
    print(data_fab)

else:
    print("No text related to financial/account bait found.")


# credential harvesting keywords

credential_words = [
    "login",
    "log in",
    "sign in",
    "signin",
    "username",
    "user id",
    "password",
    "passcode",
    "one time password",
    "otp",
    "verification code",
    "security code",
    "authentication",
    "2fa",
    "two factor",
    "reset password",
    "update password",
    "confirm password"
]

print("=============CHECKING FOR CREDENTIAL HARVESTING=============")

data_cw = []

for datas3 in credential_words:
    if datas3.lower() in text.lower():
        data_cw.append(datas3)

if len(data_cw) > 0:
    print("Text related to credential harvesting found: ")
    print(data_cw)
else:
    print("Text related to credential harvesting not found.")

# Payment bait

payment_words = [
    "credit card",
    "debit card",
    "card number",
    "cvv",
    "cvc",
    "expiry date",
    "expiration date",
    "billing details",
    "payment details",
    "bank details",
    "account number",
    "ifsc",
    "upi",
    "upi id",
    "net banking"
]

print("=============CHECKING FOR payment bait =============".upper())

data_pw = []
for datas4 in payment_words:
    if datas4.lower() in text.lower():
        data_pw.append(datas4)

if len(data_pw) > 0:
    print("Text related to payment bait found: ")
    print(data_pw)
else:
    print("Text related to payment bait not found.")

# Account verification bait

verification_words = [
    "verify your account",
    "account verification",
    "kyc update",
    "update kyc",
    "confirm your identity",
    "identity verification",
    "account suspended",
    "account blocked",
    "unusual activity",
    "suspicious activity",
    "secure your account"
]


print("=============checking for account verification bait=============".upper())

data_vw = []

for datas5 in verification_words:
    if datas5.lower() in text.lower():
        data_vw.append(datas5)

if len(data_vw) > 0:
    print("Text related to account verification found: ")
    print(data_vw)

else:
    print("Text related to account verification not found.")

# Score system 

print("=============the final score is=============".upper())
score = len(data_t) * 2 + len(data_mrb) * 3 + len(data_gw) * 2 + len(data_cw) * 4 + len(data_pw) * 4 + len(data_vw) * 3

print("The score is: " + str(score))

if score >= 15:
    print("High risk phishing".upper())
    print("Off to consultation with Google Gemini".upper())
elif score >= 8:
    print("Medium risk phishing".upper())
    print("Off to consultation with Google Gemini".upper())
else:
    print("Low risk phishing, take risk if you trust the sender".upper())

if score >=8:
    print("=============GEMINI ANALYSIS=============")
    gemini_result = gemini_check.analyze_text(text)
    print(gemini_result)