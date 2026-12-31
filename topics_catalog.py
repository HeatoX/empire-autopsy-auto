"""Empire Autopsy (@EmpireAutopsy) — Curated Catalog of 40 Tier-1 Business, Tech & Wall Street Cases."""

from __future__ import annotations

from typing import Dict, List

EMPIRE_TOPICS: List[Dict[str, str]] = [
    # corporate_collapses (12)
    {
        "pillar": "corporate_collapses",
        "company": "Nokia",
        "title": "How Nokia Lost $250 Billion in Just 5 Years",
        "hook": "In 2007 Nokia controlled half the global phone market, then internal software denial erased nearly $250 billion in value.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Boeing",
        "title": "How Boeing Destroyed Its Own Engineering Empire",
        "hook": "After the 1997 McDonnell Douglas merger, cost-cutting replaced engineering rigor inside America's premier plane maker.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Enron",
        "title": "Inside Enron's $74 Billion Accounting Illusion",
        "hook": "Wall Street's most admired company hid billions in off-balance-sheet partnerships until a single analyst asked how it made money.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "WeWork",
        "title": "The $47 Billion Meltdown of WeWork",
        "hook": "How a commercial real estate subleasing company convinced SoftBank it was a tech unicorn worth $47 billion before collapsing.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Theranos",
        "title": "How Theranos Faked a $9 Billion Blood Testing Empire",
        "hook": "Behind the black turtlenecks and billionaire board stood secret Siemens machines running diluted blood samples.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "FTX",
        "title": "How FTX Evaporated $32 Billion in Seven Days",
        "hook": "A leaked balance sheet revealed billions in customer deposits quietly wired to a sister trading firm.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Lehman Brothers",
        "title": "The Final Weekend of Lehman Brothers",
        "hook": "After 158 years on Wall Street, $613 billion in debt and toxic mortgages ended with the largest bankruptcy in US history.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Blockbuster",
        "title": "Why Blockbuster Rejected Netflix for $50 Million",
        "hook": "Late fees generated $800 million a year, blinding executives to the streaming business model walking through their door.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "BlackBerry",
        "title": "How BlackBerry Went From Wall Street King to Zero",
        "hook": "Executives laughed at the keyboard-less iPhone while enterprise IT departments quietly prepared to switch.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Kodak",
        "title": "Kodak Invented the Digital Camera — Then Buried It",
        "hook": "To protect high-margin film sales, Kodak shelved the exact breakthrough that destroyed its century-old monopoly.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Sears",
        "title": "How Sears Built Amazon 100 Years Early — And Still Died",
        "hook": "Sears owned the catalog, logistics network, and credit card before hedge fund engineering starved every store.",
    },
    {
        "pillar": "corporate_collapses",
        "company": "Toys R Us",
        "title": "How a $6.6 Billion Buyout Killed Toys R Us",
        "hook": "The chain was still selling billions in toys, yet $400 million a year in leveraged buyout debt left zero room to adapt.",
    },
    # tech_monopolies (10)
    {
        "pillar": "tech_monopolies",
        "company": "Nvidia",
        "title": "How Nvidia Built a $3 Trillion AI Monopoly",
        "hook": "A 2006 software bet called CUDA locked an entire generation of researchers into Nvidia silicon years before ChatGPT existed.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "TSMC",
        "title": "Why TSMC Is the Most Important Company on Earth",
        "hook": "One Taiwanese foundry manufactures roughly 90 percent of the world's most advanced chips powering Apple, Nvidia, and defense systems.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "ASML",
        "title": "The One Machine Monopoly Nobody Can Copy: ASML",
        "hook": "Only one Dutch company can build extreme ultraviolet lithography machines costing $200 million apiece.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "Apple",
        "title": "How Apple Turned Services Into a $100 Billion Lock-In",
        "hook": "Hardware gets you inside the ecosystem, but high-margin subscriptions and App Store tolls quietly drive Apple's richest profits.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "Amazon AWS",
        "title": "The Hidden Server Business That Funds All of Amazon",
        "hook": "Retail grabs the headlines, while Amazon Web Services quietly generates the majority of the company's operating profit.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "Microsoft",
        "title": "How Microsoft Escaped Decline to Hit $3 Trillion",
        "hook": "Satya Nadella killed the Windows-first obsession and turned Azure cloud infrastructure into Wall Street's favorite profit machine.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "SpaceX",
        "title": "How SpaceX Crushed Rocket Costs With Reusability",
        "hook": "Landing orbital boosters transformed launch economics and handed one private company control of global satellite deployment.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "Google",
        "title": "How Google's Search Auction Prints $200 Billion a Year",
        "hook": "Behind a minimalist white box sits the most profitable automated ad-auction machine in corporate history.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "Stripe",
        "title": "How Stripe Built an Invisible Tax on the Internet",
        "hook": "Seven lines of developer code quietly displaced legacy banking friction across millions of online businesses.",
    },
    {
        "pillar": "tech_monopolies",
        "company": "Intel",
        "title": "How Intel Lost a 40-Year Silicon Crown in One Decade",
        "hook": "Delayed manufacturing nodes, passing on the iPhone chip, and missing AI left Intel trailing TSMC and Nvidia.",
    },
    # luxury_scarcity (10)
    {
        "pillar": "luxury_scarcity",
        "company": "Rolex",
        "title": "The Engineered Scarcity Machine Behind Rolex",
        "hook": "Rolex produces over a million watches a year, yet empty display cases keep waiting lists years long.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "Ferrari",
        "title": "Why Ferrari Refuses to Sell Cars to Half Its Buyers",
        "hook": "Capping production and requiring brand loyalty protects margins closer to a luxury fashion house than an automaker.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "Hermes",
        "title": "How the Hermès Birkin Beats the Stock Market",
        "hook": "You cannot simply walk in and buy a Birkin; the hidden purchase history game drives relentless secondary-market premiums.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "LVMH",
        "title": "How Bernard Arnault Bought the Entire Luxury World",
        "hook": "By keeping rival prestige houses separate while centralizing capital and real estate, LVMH became Europe's luxury fortress.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "De Beers",
        "title": "The Greatest Marketing Illusion Ever Sold: De Beers",
        "hook": "Diamonds were never rare enough to justify their price until a century of supply control and slogans rewired marriage customs.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "Red Bull",
        "title": "How Red Bull Built an Empire Without Making Drinks",
        "hook": "Outsourcing manufacturing freed billions to transform a bitter energy tonic into a global extreme-sports media machine.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "Costco",
        "title": "The $1.50 Hot Dog Secret Powering Costco's Billions",
        "hook": "Costco barely marks up groceries because nearly all its net income flows straight from annual membership renewals.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "McDonald's",
        "title": "Why McDonald's Is Secretly a $40 Billion Landlord",
        "hook": "The breakthrough wasn't faster burgers; it was buying the land underneath franchisees and collecting guaranteed rent.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "Zara",
        "title": "How Zara Weaponized a 14-Day Supply Chain",
        "hook": "Instead of forecasting fashion a year ahead, Zara manufactures small batches close to Europe and refreshes racks twice a week.",
    },
    {
        "pillar": "luxury_scarcity",
        "company": "Starbucks",
        "title": "How Starbucks Quietly Became a $1.6 Billion Bank",
        "hook": "Unspent gift cards and app balances give Starbucks interest-free capital bigger than many regional US banks.",
    },
    # wall_street_heists (8)
    {
        "pillar": "wall_street_heists",
        "company": "Barings Bank",
        "title": "How One Rogue Trader Killed a 233-Year-Old Bank",
        "hook": "Nick Leeson hid $1.3 billion in secret Account 88888 until the Kobe earthquake wiped out Britain's oldest merchant bank.",
    },
    {
        "pillar": "wall_street_heists",
        "company": "Bernie Madoff",
        "title": "Inside Bernie Madoff's $65 Billion 17th-Floor Machine",
        "hook": "For decades a former Nasdaq chairman printed smooth fake returns on old IBM hardware while regulators looked away.",
    },
    {
        "pillar": "wall_street_heists",
        "company": "GameStop",
        "title": "How Retail Traders Broke a $10 Billion Short Squeeze",
        "hook": "Hedge funds shorted over 140 percent of GameStop's float, triggering one of the most explosive market squeezes in history.",
    },
    {
        "pillar": "wall_street_heists",
        "company": "Archegos Capital",
        "title": "How Archegos Lost $20 Billion in 48 Hours",
        "hook": "Using secret swap contracts across six major banks, one family office built massive hidden leverage that unraveled in two days.",
    },
    {
        "pillar": "wall_street_heists",
        "company": "Wirecard",
        "title": "The Missing $2 Billion Fraud That Shook Germany",
        "hook": "Europe's fintech darling replaced Deutsche Bank in the DAX index before auditors discovered the cash never existed.",
    },
    {
        "pillar": "wall_street_heists",
        "company": "Long-Term Capital Management",
        "title": "How Two Nobel Laureates Nearly Crashed Wall Street",
        "hook": "Armed with extreme leverage and flawless math models, LTCM collapsed in 1998 when Russia defaulted and correlations broke.",
    },
    {
        "pillar": "wall_street_heists",
        "company": "Bank of England",
        "title": "How George Soros Broke the Bank of England in 1992",
        "hook": "A $10 billion bet against an overvalued British pound netted roughly $1 billion in profit on Black Wednesday.",
    },
    {
        "pillar": "wall_street_heists",
        "company": "Lehman Subprime",
        "title": "How the 2008 Subprime Machine Poisoned Global Finance",
        "hook": "Rating agencies stamped AAA seals on fragile mortgages, turning local defaults into a worldwide financial freeze.",
    },
]
