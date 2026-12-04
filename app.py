# =============================================
# Spectrify - AI Assisted Brand Identity Creation
# =============================================

print("=" * 45)
print("Welcome to Spectrify!")
print("AI-Assisted Brand Identity Creation")
print("=" * 45)

print()
print("Your creative brand identity journey starts here.")
print("Let's turn your ideas into a unique brand identity!")

print("\nLet's start creating your brand identity!")

# STEP 1: Collect brand information

brand_name = input("What is your brand name? ")
industry = input("What industry is your brand in? ")

brand_values = input(
    "What are your brand values? "
    "(e.g. innovative, sustainable, trustworthy): "
)

brand_personality = input(
    "How would you describe your brand personality? "
    "(e.g. bold, friendly, premium): "
)

target_audience = input("Who is your target audience? ")

# STEP 2: Display the brand profile

print("\n" + "=" * 45)
print("YOUR BRAND PROFILE")
print("=" * 45)

print("Brand name:", brand_name)
print("Industry:", industry)
print("Brand values:", brand_values)
print("Brand personality:", brand_personality)
print("Target audience:", target_audience)

# STEP 3: Generate a basic brand description
brand_description = (
    f"{brand_name} is a brand in the {industry} industry. "
    f"It is built around the values of {brand_values} "
    f"and has a {brand_personality} personality. "
    f"The brand aims to connect with {target_audience}."
)

# STEP 4: Display the brand description

print("\n" + "=" * 45)
print("YOUR BRAND IDENTITY")
print("=" * 45)

print(brand_description)

print("\nThank you for using Spectrify!")