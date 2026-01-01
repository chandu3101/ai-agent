DOMAIN_PLATFORM_MAP = {
    "e-commerce": ["shopify", "woocommerce", "magento"],
    "movies": ["imdb", "pvr", "bookmyshow"],
    "code": ["github", "gitlab", "bitbucket"],
    "tv": ["imdb", "flixpatrol", "justwatch"],
    "books": ["goodreads", "openlibrary", "google_books"],
    "travel": ["skyscanner", "expedia", "booking_com", "irctc", "ixigo", "confirmtkt"]
}

def suggest_platforms(domain: str) -> list:
    return DOMAIN_PLATFORM_MAP.get(domain, [])