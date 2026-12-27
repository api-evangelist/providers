---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Angel numbers API with meanings for 111, 222, 333, 444, 555, 666, 777, 888, 999, 1111, and 75+ sequences covering every common family. Each reading breaks down into spiritual, love, career, money, and
  name: RoxyAPI Angel Numbers API
  phrasing_intents:
  - id: listAngelNumbers
    intent: List the angel number catalog
    question: What does the full angel number catalog include?
  - id: getAngelNumber
    intent: Get the meaning of an angel number
    question: What does the number 111 mean spiritually and in love?
  - id: analyzeNumberSequence
    intent: Analyze any number sequence for angel meaning
    question: What does a number sequence I saw on a receipt mean?
  - id: getDailyAngelNumber
    intent: Get the angel number of the day
    question: What angel number is the number of the day?
  phrasing_ops: 4
  slug: roxyapi-angel-numbers-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'The most complete biorhythm API: 10 cycle types across 3 primary (physical, emotional, intellectual), 4 secondary (intuitive, aesthetic, awareness, spiritual), and 3 composite (passion, mastery, wisdo'
  name: RoxyAPI Biorhythm API
  phrasing_intents:
  - id: getReading
    intent: Get a complete biorhythm reading for a date
    question: What are my physical, emotional and intellectual cycles on a given day?
  - id: getForecast
    intent: Forecast biorhythm cycles for a date range
    question: What are my best and worst days for the next month?
  - id: getCriticalDays
    intent: Find zero-crossing critical days in a range
    question: When are the critical days in my biorhythm cycles?
  - id: calculateBioCompatibility
    intent: Compare biorhythm alignment between two people
    question: How aligned are two people's biorhythm cycles?
  - id: getPhases
    intent: Get current biorhythm phase for a date
    question: Which phase is each of my biorhythm cycles in today?
  - id: getDailyBiorhythm
    intent: Get a seeded daily biorhythm reading
    question: What is my biorhythm of the day with a consistent seed?
  phrasing_ops: 6
  slug: roxyapi-biorhythm-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Calculate BaZi Four Pillars charts, Chinese zodiac signs, and the Chinese lunisolar calendar from any birth moment: year, month, day and hour pillars with hidden stems, Na Yin and Ten God relations, l'
  name: RoxyAPI Chinese Astrology API
  phrasing_intents:
  - id: generateBaziChart
    intent: Build a Four Pillars of Destiny chart
    question: How do I get the full BaZi chart from a birth time?
  - id: calculateLuckPillars
    intent: Calculate the ten-year luck pillars
    question: What ten-year luck pillars does a person walk through after birth?
  - id: calculateDayMasterStrength
    intent: Assess how strong the Day Master is
    question: Is the Day Master in my BaZi chart supported by the other pillars?
  - id: calculateBaziCompatibility
    intent: Compare two BaZi charts for compatibility
    question: How compatible are two people's BaZi charts pillar by pillar?
  - id: calculateAnnualForecast
    intent: Read one year against a natal BaZi chart
    question: What does the annual pillar say for a given year in a person's chart?
  - id: listZodiacAnimals
    intent: List the 12 Chinese zodiac animals
    question: What are the twelve Chinese zodiac animals in order?
  - id: getZodiacAnimal
    intent: Get a zodiac animal's full profile
    question: What are the strengths and weaknesses of a given zodiac animal?
  - id: calculateZodiacAnimal
    intent: Find the zodiac animal for a birth date
    question: Which zodiac animal and Five Element phase does a birth year fall under?
  phrasing_ops: 16
  slug: roxyapi-chinese-astrology-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Crystal healing API covering the most popular and widely-searched healing crystals and gemstones, from Amethyst and Rose Quartz to Moldavite and Selenite, each with its spiritual, emotional, and physi
  name: RoxyAPI Crystals and Healing Stones API
  phrasing_intents:
  - id: getCrystalsByZodiac
    intent: List crystals for a zodiac sign
    question: Which crystals are good for my zodiac sign?
  - id: getCrystalsByChakra
    intent: List crystals for a chakra
    question: What crystals open or balance a particular chakra?
  - id: getCrystalsByElement
    intent: List crystals for an element
    question: Which crystals are associated with a given natural element?
  - id: getBirthstones
    intent: Get the birthstone for a month
    question: What is the birthstone for my birth month?
  - id: searchCrystals
    intent: Search crystals by keyword
    question: What crystals match a keyword like peace or protection?
  - id: getCrystalPairings
    intent: Get crystals that pair with one
    question: Which stones go well with amethyst for a crystal grid?
  - id: getDailyCrystal
    intent: Get the crystal of the day
    question: What is the crystal of the day?
  - id: getRandomCrystal
    intent: Get a random crystal
    question: Can I get a random healing crystal for discovery?
  phrasing_ops: 12
  slug: roxyapi-crystals-and-healing-stones-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Dream interpretation API with a 2,000+ symbol dream dictionary and psychological meanings covering animals, objects, emotions, people, scenarios, and abstract concepts. Decode dreams about falling, fl
  name: RoxyAPI Dreams API
  phrasing_intents:
  - id: searchDreamSymbols
    intent: Search dream symbols and meanings
    question: What does a snake dream mean according to the dream dictionary?
  - id: getRandomSymbols
    intent: Get random dream symbols
    question: Can I get a random dream symbol with its interpretation?
  - id: getSymbolLetterCounts
    intent: Count dream symbols per letter
    question: How many dream symbols start with each letter of the alphabet?
  - id: getDreamSymbol
    intent: Get a dream symbol's interpretation
    question: What does a dream about flying mean psychologically?
  - id: getDailyDreamSymbol
    intent: Get today's dream symbol of the day
    question: What dream symbol is revealed each day for reflection?
  phrasing_ops: 5
  slug: roxyapi-dreams-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Compute classical feng shui from one API: Xuan Kong flying star natal charts for any of the nine periods and 24 mountains, Kua numbers and the full Eight Mansions map of favourable and unfavourable di'
  name: RoxyAPI Feng Shui API
  phrasing_intents:
  - id: calculateKuaNumber
    intent: Calculate a person's Kua number
    question: How do I find a person's Kua number from their birth date and sex?
  - id: getKuaNumber
    intent: Look up a Kua number's reference chart
    question: What trigram and life group does Kua number 3 have?
  - id: generateEightMansions
    intent: Build an Eight Mansions map for a person
    question: How do I get the Eight Mansions map for a person's Kua number?
  - id: generateFlyingStarChart
    intent: Cast a Xuan Kong flying star natal chart
    question: How do I cast the flying star natal chart for a building?
  - id: getAnnualFlyingStars
    intent: Get the annual flying star plate
    question: Which star occupies each palace in the annual flying star plate?
  - id: getMonthlyFlyingStars
    intent: Get the monthly flying star plate
    question: Which star is in each palace this month?
  - id: listFlyingStars
    intent: List the nine flying stars
    question: What does each of the nine flying stars mean?
  - id: getAnnualAfflictions
    intent: Get the annual feng shui afflictions
    question: Where are Tai Sui and the Three Killings this year?
  phrasing_ops: 11
  slug: roxyapi-feng-shui-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Forecast API that merges upcoming transit aspects, sign ingresses, retrograde stations, new and full moons, biorhythm critical days, and Vimshottari dasha changes into one time-ordered forecast for a '
  name: RoxyAPI Forecast API
  phrasing_intents:
  - id: generateTimeline
    intent: Build a cross-domain forecast timeline
    question: How do I merge transits, ingresses and dasha changes into one time-ordered forecast?
  - id: forecastTransits
    intent: Forecast western astrology events
    question: How do I get every transit-to-natal aspect and moon phase for a chart?
  - id: findSignificantDates
    intent: Find the most significant forecast dates
    question: Which dates mark genuine turning points in a person's life?
  - id: generateDigest
    intent: Summarize a forecast into windows
    question: Can I get a pre-summarized 24-hour, 7-day and 30-day forecast digest?
  - id: forecastSolarReturn
    intent: Cast a solar return chart for the birthday
    question: What will be my planetary positions and Midheaven for my next birthday?
  phrasing_ops: 5
  slug: roxyapi-forecast-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Generate the full Human Design bodygraph from a birth moment: type, strategy, inner authority, profile, definition, incarnation cross, the nine centers, defined channels, and all 26 gate activations, '
  name: RoxyAPI Human Design API
  phrasing_intents:
  - id: generateBodygraph
    intent: Generate a full Human Design bodygraph
    question: How do I get a complete Human Design chart with all nine centers and channels?
  - id: calculateConnection
    intent: Calculate a Human Design connection chart
    question: How do I overlay two people's Human Design charts to see how they connect?
  - id: calculatePenta
    intent: Calculate a Human Design Penta for a group
    question: How do I find the Penta gate roles in a small group of three to five people?
  - id: generateTransit
    intent: Overlay current planetary transits on a natal chart
    question: Which planetary transits are completing channels on my natal chart right now?
  - id: calculateType
    intent: Calculate energy type, authority and profile
    question: What energy type, aura strategy and inner authority does a birth moment give?
  - id: calculateGates
    intent: List the 26 gate activations at birth
    question: Which of the 26 Human Design gates were activated at my birth?
  - id: getGate
    intent: Look up a Human Design gate by number
    question: What does a specific Human Design gate number mean?
  - id: calculateChannels
    intent: Calculate the defined Human Design channels
    question: Which Human Design channels are defined by my activated gates?
  phrasing_ops: 12
  slug: roxyapi-human-design-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: I-Ching oracle API with all 64 hexagrams, 384 changing lines, 8 trigrams, and modern interpretations for love, career, and decision-making. Cast readings with the authentic three-coin method, get a da
  name: RoxyAPI I Ching API
  phrasing_intents:
  - id: getDailyHexagram
    intent: Get the daily I-Ching hexagram
    question: What hexagram does the I-Ching give me today for guidance?
  - id: castDailyReading
    intent: Cast a full daily I-Ching reading
    question: Can I see changing lines when I cast the I-Ching for the day?
  - id: listHexagrams
    intent: List all 64 I-Ching hexagrams
    question: What are the 64 hexagrams of the I-Ching in King Wen order?
  - id: getRandomHexagram
    intent: Get a random I-Ching hexagram
    question: Can I get a random hexagram for a daily oracle prompt?
  - id: lookupHexagram
    intent: Find an I-Ching hexagram by its lines
    question: Which hexagram has a given binary line pattern?
  - id: getHexagram
    intent: Get an I-Ching hexagram by number
    question: What does hexagram 24, Return, say?
  - id: castReading
    intent: Cast an I-Ching reading with changing lines
    question: How do I cast an I-Ching reading by tossing three coins virtually?
  - id: listTrigrams
    intent: List all 8 trigrams
    question: What are the eight trigrams of the I-Ching?
  phrasing_ops: 9
  slug: roxyapi-i-ching-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: List the response languages accepted by the `lang` query parameter on every i18n-aware endpoint. Use to populate language pickers, validate user input, or auto-detect available locales in agent integr
  name: RoxyAPI Languages API
  phrasing_intents:
  - id: getFieldLabels
    intent: Get API field labels in a language
    question: How do I translate every API field name and option into Turkish?
  - id: listLanguages
    intent: List supported response languages
    question: Which languages can I request API responses in?
  phrasing_ops: 2
  slug: roxyapi-languages-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Location and timezone API with city search and geocoding across 235,000+ cities in 240+ countries, returning latitude, longitude, IANA timezone, and DST-aware UTC offset. Coverage goes down to towns o
  name: RoxyAPI Location and Timezone API
  phrasing_intents:
  - id: searchCities
    intent: Find a city and its timezone
    question: How do I get coordinates and timezone for a city name?
  - id: listCountries
    intent: List countries with city coverage
    question: Which countries have searchable cities in the geocoding database?
  - id: getCitiesByCountry
    intent: List a country's cities by population
    question: What are the largest cities in a given country?
  phrasing_ops: 3
  slug: roxyapi-location-and-timezone-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Numerology API to calculate life path, expression, soul urge, personality, and maturity numbers, with Pinnacle and Challenge life-phase timing, Hidden Passion, Subconscious Self, and Cornerstone and C
  name: RoxyAPI Numerology API
  phrasing_intents:
  - id: calculateLifePath
    intent: Calculate a Life Path number from a birth date
    question: What is my Life Path number in numerology?
  - id: calculateExpression
    intent: Calculate an Expression number from a full name
    question: What is my Expression number from my full birth name?
  - id: calculateBridgeNumbers
    intent: Calculate the four Bridge numbers from name and birth date
    question: How do I find the gap between my Life Path and Expression numbers?
  - id: calculateSoulUrge
    intent: Calculate a Soul Urge number from a full name
    question: What is my Soul Urge number from the vowels in my name?
  - id: calculatePersonality
    intent: Calculate a Personality number from a full name
    question: What does my Personality number say about how I come across to others?
  - id: calculateBirthDay
    intent: Calculate a Birth Day number from a day of the month
    question: What does my Birth Day number reveal about the talents I was born with?
  - id: calculateMaturity
    intent: Calculate a Maturity number from Life Path and Expression
    question: What will I grow into in the second half of life?
  - id: analyzeKarmicLessons
    intent: Analyze missing numbers in a full name
    question: Which numerology numbers am I missing in my name?
  phrasing_ops: 20
  slug: roxyapi-numerology-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Tarot reading API with the complete 78-card Rider-Waite-Smith deck and card meanings for love, career, health, and spiritual growth. Celtic Cross, three-card, love, career, yes/no oracle, daily card, '
  name: RoxyAPI Tarot API
  phrasing_intents:
  - id: listCards
    intent: List the Rider-Waite-Smith tarot deck
    question: What are all 78 Rider-Waite-Smith tarot cards?
  - id: getCard
    intent: Get a tarot card's meaning
    question: What does The Magician card mean when drawn upright?
  - id: drawCards
    intent: Draw a random tarot spread
    question: Can I draw a random spread of 10 cards with reversals allowed?
  - id: getDailyCard
    intent: Get the card of the day
    question: What is today's card of the day?
  - id: castYesNo
    intent: Get a yes, no or maybe answer
    question: Is this a good time to ask for a raise?
  - id: castThreeCard
    intent: Do a past, present, future spread
    question: What does the past, present and future spread reveal about a relationship?
  - id: castCelticCross
    intent: Do a Celtic Cross spread
    question: What does the Celtic Cross spread show about a career change?
  - id: castLoveSpread
    intent: Do a five-card love spread
    question: How is my partner feeling about our relationship right now?
  phrasing_ops: 10
  slug: roxyapi-tarot-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Monitor your API usage, check rate limits, and track request consumption. Get detailed usage breakdowns by endpoint, current month statistics, and recommendations for plan upgrades when approaching li
  name: RoxyAPI Usage API
  phrasing_intents:
  - id: getUsageStats
    intent: Check current API quota and billing status
    question: How many requests have I used this billing month and how many remain?
  phrasing_ops: 1
  slug: roxyapi-usage-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Vedic astrology (Jyotish) and KP API for kundli generation with 15 divisional charts (D1-D60), Ashtakoot Gun Milan kundli matching, Vimshottari Dasha predictions, dosha detection with remedies, a 301-
  name: RoxyAPI Vedic Astrology API
  phrasing_intents:
  - id: generateBirthChart
    intent: Calculate a natal birth chart
    question: How do I get the full Vedic birth chart with all planets and nakshatras?
  - id: generateNavamsa
    intent: Calculate a Navamsa chart
    question: How do I get the Navamsa chart for marriage compatibility?
  - id: generateDivisionalChart
    intent: Calculate a divisional chart
    question: How do I get a D2 Hora or D4 Chaturthamsa chart?
  - id: calculateGunMilan
    intent: Calculate Ashtakoot compatibility
    question: How do I get a 36-point Gun Milan compatibility score for two people?
  - id: calculateDashakoot
    intent: Calculate ten porutham match
    question: How do I get a ten porutham match for South Indian kundli matching?
  - id: calculatePapasamyam
    intent: Compare malefic affliction between two charts
    question: How do I compare malefic points between two birth charts?
  - id: getPlanetPositions
    intent: Get simplified planetary positions
    question: Where are the planets today in the sidereal zodiac?
  - id: getMonthlyEphemeris
    intent: Get daily planetary positions for a month
    question: Where were the planets each day last month?
  phrasing_ops: 58
  slug: roxyapi-vedic-astrology-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Western astrology API for natal birth charts, daily, weekly, monthly, and yearly horoscopes with unique content per sign and the dated sky events behind every reading, synastry compatibility scores, c
  name: RoxyAPI Western Astrology API
  phrasing_intents:
  - id: listZodiacSigns
    intent: List all zodiac signs with elements and dates
    question: What are the 12 zodiac signs with their elements and date ranges?
  - id: getZodiacSign
    intent: Get a zodiac sign's personality and traits
    question: What are the personality traits of Aries?
  - id: listPlanetMeanings
    intent: List all planet meanings and keywords
    question: What do the Sun, Moon and Mercury mean in astrology?
  - id: getPlanetMeaning
    intent: Get a planet's interpretation and keywords
    question: What does Mercury mean in a birth chart?
  - id: generateNatalChart
    intent: Calculate a birth chart with houses and aspects
    question: How do I generate a complete Western birth chart from a birth date and time?
  - id: getPlanetaryPositions
    intent: Get planetary positions for a date and time
    question: Where are the planets right now in the zodiac?
  - id: getMonthlyTropicalEphemeris
    intent: Get a month's daily planetary positions
    question: What were the daily planetary positions for last month?
  - id: getCurrentMoonPhase
    intent: Get the current moon phase and zodiac sign
    question: What is the moon phase today and how much is it illuminated?
  phrasing_ops: 39
  slug: roxyapi-western-astrology-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: Ayurveda API for dosha profiles, the dinacharya daily routine and the ritucharya seasonal regimen, with a verse cited on every value. Read the vata, pitta and kapha constitution from a verified sidere
  name: RoxyAPI Ayurveda API
  phrasing_intents:
  - id: calculateAyurvedicConstitution
    intent: Read a person's Ayurvedic constitution from a birth chart
    question: What are my vata, pitta and kapha shares from my birth chart?
  - id: getDinacharyaSchedule
    intent: Compute the daily Ayurvedic routine for a place
    question: When does the brahma muhurta start and end for today?
  - id: getRitucharya
    intent: Resolve the Ayurvedic season for a date
    question: Which Ayurvedic season is it today?
  - id: getDailyAyurvedaReading
    intent: Get a daily Ayurveda reading for a place
    question: What are today's dosha periods and the brahma muhurta for a city?
  - id: listDoshas
    intent: List the three Ayurvedic doshas
    question: What are the qualities, seats and sub-doshas of vata, pitta and kapha?
  - id: getDosha
    intent: Get one Ayurvedic dosha
    question: What are the elements and qualities of vata?
  - id: listRasas
    intent: List the six Ayurvedic tastes
    question: Which tastes lower and raise each dosha?
  - id: listGunas
    intent: List the twenty Ayurvedic qualities
    question: Which qualities belong to each dosha?
  phrasing_ops: 8
  slug: roxyapi-ayurveda-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Kabbalah API for gematria, the 72 names, the Tree of Life and the Hebrew birthday. Score a Hebrew word or a Latin name across 11 rabbinic ciphers with the per letter breakdown, every candidate Hebrew '
  name: RoxyAPI Kabbalah API
  phrasing_intents:
  - id: calculateGematria
    intent: Score a name or word by gematria ciphers
    question: How do I score a Latin name across the rabbinic gematria ciphers?
  - id: listGematriaCiphers
    intent: List the gematria ciphers
    question: Which gematria ciphers does the API compute?
  - id: generateNameProfile
    intent: Score a name on the Tree of Life
    question: How do I score a name across the rabbinic ciphers and place it on the Tree of Life?
  - id: generateBirthProfile
    intent: Get a Hebrew birthday and birth angel
    question: What is the Hebrew birthday for a birth date and time?
  - id: listShemNames
    intent: List the 72 names of God
    question: What are the 72 names of God derived from Exodus?
  - id: getShemName
    intent: Get one of God's 72 names
    question: What is the Shem HaMephorash name at a given index?
  - id: getTreeOfLife
    intent: Get the Tree of Life structure
    question: What do the ten sephirot and 22 paths look like?
  - id: getSephirah
    intent: Get one sephirah with its paths
    question: What does a single sephirah hold and which paths touch it?
  phrasing_ops: 12
  slug: roxyapi-kabbalah-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Calculate Mayan astrology day signs, the Tzolkin sacred round, the Haab year, the full Long Count and the Aztec tonalpohualli from any date: day sign and coefficient, trecena, Calendar Round, Lord of '
  name: RoxyAPI Mesoamerican Astrology API
  phrasing_intents:
  - id: calculateTzolkin
    intent: Get a Mayan day sign for a date
    question: What is my Mayan Tzolkin day sign for a given date?
  - id: generateMayanChart
    intent: Generate a full Mayan birth chart
    question: What are my full Mayan signs, Long Count and Year Bearer?
  - id: convertLongCount
    intent: Convert between Gregorian and Long Count
    question: How do I turn a Gregorian date into a Long Count?
  - id: getDailyMayanReading
    intent: Get today's Mayan energy reading
    question: What is today's Mayan Tzolkin sign and trecena?
  - id: getMonthlyTzolkinCalendar
    intent: Show a month's Mayan calendar grid
    question: What is the Mayan calendar for every day of this month?
  - id: calculateMayanCompatibility
    intent: Compare two Mayan signs for compatibility
    question: How compatible are two people's Mayan signs?
  - id: listMayanDaySigns
    intent: List the 20 Mayan day signs
    question: What are the twenty Mayan day signs in order?
  - id: getMayanDaySign
    intent: Get a Mayan day sign's profile
    question: What does a particular Mayan day sign mean?
  phrasing_ops: 18
  slug: roxyapi-mesoamerican-astrology-api
- baseURL: https://roxyapi.com/api/v2
  baseurl_source: declared
  description: 'Vastu Shastra API for directional home and plot analysis: entrance padas with the classical effect of each of the 32 perimeter positions, the Vastu Purusha Mandala projected over a real plot on the 81'
  name: RoxyAPI Vastu API
  phrasing_intents:
  - id: calculateEntrancePada
    intent: Find the Vastu pada for a main door
    question: Which of the 32 perimeter padas does my front door fall on?
  - id: generateMandala
    intent: Generate the Vastu Purusha Mandala
    question: Which devata holds each square of the 81-pada or 64-pada grid?
  - id: calculatePlotAnalysis
    intent: Assess a plot's Vastu shape and ground level
    question: Is my plot's shape and proportion Vastu-compliant?
  - id: calculateAyadi
    intent: Calculate Ayadi shadvarga for a building
    question: What are the Ayadi shadvarga remainders for my building's length and breadth?
  - id: calculateRoomCompliance
    intent: Check room placement against Vastu directions
    question: Which quarters should my kitchen be in according to Vastu?
  - id: findGrihaPraveshDates
    intent: Find auspicious house-warming dates
    question: When is the next auspicious day to move into my new house?
  - id: listDikpalaDirections
    intent: List the eight Vastu directions and dikpalas
    question: Who rules each of the eight Vastu directions?
  - id: getDikpalaDirection
    intent: Look up one Vastu direction
    question: What does the chapter place on the east side of the plot?
  phrasing_ops: 10
  slug: roxyapi-vastu-api
artifact_total: 35
common:
- group: company
  title: ''
  type: Website
  url: https://roxyapi.com
- group: auth
  href: https://artifacts.apis.io/roxyapi/security/roxyapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roxyapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roxyapi/security/roxyapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roxyapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/roxyapi/authentication/roxyapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roxyapi-authentication.yml
- group: other
  href: https://artifacts.apis.io/roxyapi/a2a/roxyapi-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/roxyapi-a2a.yml
- group: build
  href: https://artifacts.apis.io/roxyapi/packages/roxyapi-packages.yml
  title: ''
  type: Packages
  url: packages/roxyapi-packages.yml
- group: build
  href: https://artifacts.apis.io/roxyapi/packages/roxyapi-packages.yml
  title: ''
  type: SDKs
  url: packages/roxyapi-packages.yml
- group: agent
  href: https://artifacts.apis.io/roxyapi/well-known/roxyapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roxyapi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/roxyapi/well-known/roxyapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roxyapi-security.txt
- group: agent
  href: https://artifacts.apis.io/roxyapi/mcp/roxyapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roxyapi-mcp.yml
- group: build
  href: https://artifacts.apis.io/roxyapi/mcp/roxyapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/roxyapi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/roxyapi/llms/roxyapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roxyapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/roxyapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/roxyapi/overlays/roxyapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/roxyapi-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/roxyapi/conformance/roxyapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roxyapi-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://roxyapi.com/policy/dpa
- group: design
  href: https://artifacts.apis.io/roxyapi/errors/roxyapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roxyapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roxyapi/lifecycle/roxyapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/roxyapi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/T0kPZKlAjf
- group: operate
  href: https://artifacts.apis.io/roxyapi/changelog/roxyapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roxyapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/roxyapi/conventions/roxyapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roxyapi-conventions.yml
- group: start
  href: https://artifacts.apis.io/roxyapi/sandbox/roxyapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/roxyapi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/roxyapi/components/roxyapi-components.yml
  title: ''
  type: Components
  url: components/roxyapi-components.yml
- group: commercial
  href: https://artifacts.apis.io/roxyapi/plans/roxyapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roxyapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roxyapi/rate-limits/roxyapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roxyapi-rate-limits.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/RoxyAPI/.github/blob/main/SECURITY.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roxyapi.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://roxyapi.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://roxyapi.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://roxyapi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://roxyapi.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RoxyAPI
- group: commercial
  title: ''
  type: Pricing
  url: https://roxyapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://roxyapi.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roxyapi.com/policy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roxyapi.com/policy/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/roxylabs-7113570/roxyapi
- group: other
  title: ''
  type: APIsJSON
  url: https://roxyapi.com/apis.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://roxyapi.com/api/v2/openapi.json
- group: commercial
  title: ''
  type: License
  url: https://roxyapi.com/policy/license
- group: commercial
  href: https://artifacts.apis.io/roxyapi/terms/roxyapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roxyapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roxyapi/privacy/roxyapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roxyapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roxyapi/compliance/roxyapi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/roxyapi-compliance.yml
- group: other
  href: https://artifacts.apis.io/roxyapi/eligibility/roxyapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roxyapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roxyapi/ai-preferences/roxyapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roxyapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roxyapi/data-license/roxyapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roxyapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/roxyapi/agent-plugin
created: '2026-07-09'
description: Multi-domain spiritual intelligence API exposing 261 operations across 18 domains (Western Astrology, Vedic Astrology, Forecast, Human Design, Chinese Astrology, Feng Shui, Mesoamerican Astrology, Vastu, Numerology, Kabbalah, Tarot, Biorhythm, Ayurveda, I-Ching, Crystals, Dreams, Angel Numbers, Location/Timezone) plus platform usage and language operations, under a single API key. Commercial hosted API sold on monthly plans. Powered by the proprietary Roxy Ephemeris engine verified against NASA JPL Horizons DE441. Offers a live OpenAPI 3.1 contract regenerated on every deploy, 19 remote MCP servers (18 per-domain plus a keyless docs server), llms.txt, an AGENTS.md agent playbook, an APIs.json index listing 19 APIs, an RFC 9727 api-catalog, typed SDKs in five languages, and drop-in UI components.
finops:
- has_sources: true
  method: derived
  name: RoxyAPI Finops
  primary_unit: subscription billed yearly
  service_category: ''
  slug: roxyapi-finops
  template: false
image: https://roxyapi.com/logo.png
layout: provider
mcp_servers:
- description: ''
  name: RoxyAPI MCP Server
  slug: ayurveda
- description: ''
  name: RoxyAPI MCP Server
  slug: kabbalah
- description: ''
  name: RoxyAPI MCP Server
  slug: mesoamerican-astrology
- description: ''
  name: RoxyAPI MCP Server
  slug: vastu
- description: 'RoxyAPI ships 19 first-party remote MCP servers over Streamable HTTP: one per intelligence domain at https://roxyapi.com/mcp/{domain} (18 servers, 258 tools total, one per REST endpoint, X-API-Key sec'
  name: RoxyAPI MCP Server
  slug: roxyapi
modified: '2026-10-05'
name: RoxyAPI
nav: Providers
network: true
overview: 'RoxyAPI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Angel Numbers API, Biorhythm API, Chinese Astrology API, and 17 more. Tagged areas include Astrology, Vedic Astrology, Numerology, Tarot, and Human Design.


  The RoxyAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  RoxyAPI''s developer surface includes authentication, changelog, sandbox, API reference, getting-started guide, support, engineering blog, and 40 more developer resources.'
plans:
- name: RoxyAPI Plans Pricing
  plan_count: 7
  slug: roxyapi-plans-pricing
- name: RoxyAPI Price Estimates
  plan_count: 0
  slug: roxyapi-price-estimates
random_paper: 20
rate_limits:
- limit_count: 4
  name: RoxyAPI Rate Limits
  slug: roxyapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: RoxyAPI API Rules
  rule_count: 77
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 9
  slug: roxyapi-rules
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.79
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 61.0
    developer_ergonomics: 79.1
    discoverability: 70.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 70.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/roxyapi/roxyapi-2026-09-02T154145.png
security:
- kind: authentication
  name: RoxyAPI Authentication
  slug: roxyapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RoxyAPI Domain Security
  slug: roxyapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RoxyAPI Vulnerability Disclosure
  slug: roxyapi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Build a complete multi-domain birth profile
  slug: roxyapi-birth-profile
  url: https://artifacts.apis.io/roxyapi/skills/roxyapi-birth-profile.md
- name: Generate a personal forecast timeline
  slug: roxyapi-forecast-timeline
  url: https://artifacts.apis.io/roxyapi/skills/roxyapi-forecast-timeline.md
slug: roxyapi
tags:
- Astrology
- Vedic Astrology
- Numerology
- Tarot
- Human Design
- Forecast
- Biorhythm
- iching
- Crystals
- Dreams
- Angel Numbers
- Location
- Mesoamerican Astrology
- Vastu
- Kabbalah
- Ayurveda
- Spiritual
- Wellness
- MCP Server
- OpenAPI
- llms.txt
- Agent-Native
- A2A
website: https://roxyapi.com
---
