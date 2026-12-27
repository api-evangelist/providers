---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: API League Agentic Access
  operation_count: 55
  slug: api-league-agentic-access
  summary_line: 55 operations
api_count: 13
apis:
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Art API from API League — 4 operation(s) for art.
  name: API League Art API
  phrasing_intents:
  - id: randomPoemAPI
    intent: Get a random poem by famous authors
    question: Can I get a random poem by a famous author?
  - id: imageToAsciiArtByURLAPI
    intent: Convert an image to ASCII art
    question: How do I turn a photo into text-based ASCII art?
  - id: artSearchAPI
    intent: Search artworks by style, material or origin
    question: Can I search artworks by style or subject?
  - id: retrieveArtworkById
    intent: Get one artwork by id
    question: How do I look up a single artwork by its id?
  phrasing_ops: 4
  slug: api-league-art-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Books API from API League — 2 operation(s) for books.
  name: API League Books API
  phrasing_intents:
  - id: searchBooksAPI
    intent: Search the book catalog
    question: How do I find books on a given ISBN?
  - id: findSimilarBooksAPI
    intent: Find books similar to one
    question: How do I recommend books similar to a reader's favorite?
  phrasing_ops: 2
  slug: api-league-books-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Food API from API League — 4 operation(s) for food.
  name: API League Food API
  phrasing_intents:
  - id: searchDrinksAPI
    intent: Search drinks by name, ingredients or nutrition
    question: Can I find drinks served in a coupe glass?
  - id: searchRecipesAPI
    intent: Search recipes by ingredients, diet or nutrition
    question: Can I find recipes that use truffles but not mushrooms?
  - id: retrieveRecipeInformationAPI
    intent: Get detailed information about a recipe
    question: What are the ingredients and amounts in a recipe?
  - id: computeNutritionAPI
    intent: Compute nutrition for a recipe from its ingredients
    question: What are the total calories and sugar in a recipe made from these ingredients?
  phrasing_ops: 4
  slug: api-league-food-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Games API from API League — 3 operation(s) for games.
  name: API League Games API
  phrasing_intents:
  - id: searchGamesAPI
    intent: Search the video game database
    question: How do I find every game released on a given platform?
  - id: retrieveGameById
    intent: Get a game's details by ID
    question: What are the release date, developer and platforms of a specific game?
  - id: findSimilarGamesAPI
    intent: Find games similar to one
    question: Can I get AI-recommended games similar to a given title?
  phrasing_ops: 3
  slug: api-league-games-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Humor API from API League — 6 operation(s) for humor.
  name: API League Humor API
  phrasing_intents:
  - id: searchJokesAPI
    intent: Search the joke database
    question: How do I find a joke about cats that's rated above 0.8?
  - id: randomJokeAPI
    intent: Get a random joke
    question: Can I get one random joke that isn't rated below 0.7?
  - id: searchMemesAPI
    intent: Search the meme library
    question: Can I find videos as well as images in the meme database?
  - id: randomMemeAPI
    intent: Get a random meme
    question: Can I get a random meme that's less than a week old?
  - id: searchGifsAPI
    intent: Search the GIF database
    question: How do I find a GIF for a reaction like 'facepalm'?
  - id: generateNonsenseWordAPI
    intent: Generate a funny nonsense word
    question: Can I get a made-up word that sounds funny?
  phrasing_ops: 6
  slug: api-league-humor-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Knowledge API from API League — 5 operation(s) for knowledge.
  name: API League Knowledge API
  phrasing_intents:
  - id: randomTriviaAPI
    intent: Get a random trivia fact
    question: Can I get a random trivia fact under a certain number of characters?
  - id: randomLifeHackAPI
    intent: Get a random life hack
    question: Can I get a quick life hack to save time or money?
  - id: randomAffirmationAPI
    intent: Get a random affirmation
    question: Can I get a confidence-boosting affirmation?
  - id: randomQuoteAPI
    intent: Get a random quote
    question: Can I get a random quote between a minimum and maximum length?
  - id: randomRiddleAPI
    intent: Get a random riddle
    question: Can I get a hard riddle to test my brain?
  phrasing_ops: 5
  slug: api-league-knowledge-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Math API from API League — 1 operation(s) for math.
  name: API League Math API
  phrasing_intents:
  - id: convertUnitsAPI
    intent: Convert a quantity from one unit to another
    question: How do I convert a length from meters to feet?
  phrasing_ops: 1
  slug: api-league-math-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Media API from API League — 6 operation(s) for media.
  name: API League Media API
  phrasing_intents:
  - id: screenshotAPI
    intent: Take a screenshot of a web page
    question: How do I capture a screenshot of a web page at a specific width and height?
  - id: searchRoyaltyFreeImagesAPI
    intent: Search royalty free images
    question: How do I find royalty free images for a given topic?
  - id: searchIconsAPI
    intent: Search icons
    question: How do I search for icons by keyword?
  - id: rescaleImageAPI
    intent: Resize an image to a size
    question: How do I resize an image to a specific width and height?
  - id: detectMainImageColorAPI
    intent: Detect the main color of an image
    question: What is the dominant color in an image?
  - id: vectorSearchAPI
    intent: Search vector icons
    question: How do I search vector icons by keyword?
  phrasing_ops: 6
  slug: api-league-media-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The News API from API League — 3 operation(s) for news.
  name: API League News API
  phrasing_intents:
  - id: searchNewsAPI
    intent: Search news articles by text, date and location
    question: How do I find news articles about a given text published in a certain country?
  - id: topNewsAPI
    intent: Get the top news for a country and date
    question: What are the top stories in a country today?
  - id: extractNewsAPI
    intent: Extract a news article from a website
    question: How do I pull the title, text and author out of a news article on a website?
  phrasing_ops: 3
  slug: api-league-news-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Storage API from API League — 2 operation(s) for storage.
  name: API League Storage API
  phrasing_intents:
  - id: readKeyValueFromStoreAPI
    intent: Read a value from the key-value store
    question: How do I read a stored value back by its key?
  - id: storeKeyValueGETAPI
    intent: Store a value in the key-value store
    question: How do I store a value in the key-value store?
  phrasing_ops: 2
  slug: api-league-storage-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Text API from API League — 13 operation(s) for text.
  name: API League Text API
  phrasing_intents:
  - id: correctSpellingAPI
    intent: Correct spelling mistakes in text
    question: How do I fix typos in a sentence?
  - id: detectLanguageAPI
    intent: Detect the language of text
    question: Which language is a piece of text written in?
  - id: detectSentimentAPI
    intent: Detect sentiment of text
    question: Is a piece of text positive or negative overall?
  - id: scoreTextAPI
    intent: Score readability, skimmability and style
    question: How readable and skimmable is a text, and how long does it take to read?
  - id: scoreReadabilityAPI
    intent: Score a text's readability
    question: How easy is a text to read based on sentence and word length?
  - id: extractDatesAPI
    intent: Extract dates from text
    question: What dates are mentioned in a document?
  - id: detectGenderByNameAPI
    intent: Guess a name's gender
    question: Is a given name more likely to be male or female?
  - id: listWordSynonymsAPI
    intent: List synonyms of a word
    question: What words mean the same as a given word?
  phrasing_ops: 13
  slug: api-league-text-api
- baseURL: https://api.apileague.com
  baseurl_source: declared
  description: The Web API from API League — 6 operation(s) for web.
  name: API League Web API
  phrasing_intents:
  - id: extractContentFromAWebPageAPI
    intent: Extract the main content of a web page
    question: How do I pull the headline and body text out of a news article?
  - id: extractPublishDateAPI
    intent: Get the publish date of an article
    question: When was this blog post or news article published?
  - id: extractAuthorsAPI
    intent: Extract the authors of an article
    question: Who wrote this blog post or news article?
  - id: searchWebAPI
    intent: Search the web for a query
    question: How do I search the web for a term and get results back?
  - id: retrievePageRankAPI
    intent: Get a domain's page rank
    question: What is the page rank of a domain?
  - id: verifyEmailAddressAPI
    intent: Check whether an email address is valid
    question: Is this email address disposable or from a free provider?
  phrasing_ops: 6
  slug: api-league-web-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/api-league/agentic-access/api-league-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-league-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/api-league/authentication/api-league-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-league-authentication.yml
- group: auth
  href: https://artifacts.apis.io/api-league/security/api-league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-league-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apileague.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apileague.com/apis/
- group: docs
  title: ''
  type: Documentation
  url: https://apileague.com/apis/
- group: docs
  title: ''
  type: APIReference
  url: https://apileague.com/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://apileague.com/docs/quick-start/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/QudH9DTNzx
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/QudH9DTNzx
- group: company
  title: ''
  type: Blog
  url: https://apileague.com/articles/
- group: commercial
  title: ''
  type: Pricing
  url: https://apileague.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://apileague.com/console/
- group: start
  title: ''
  type: Login
  url: https://apileague.com/console/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apileague.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apileague.com/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ddsky
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ddsky/api-league-clients
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/spoonacular-api/workspace/api-league/collection/7431899-68556c9b-453c-4759-bd5e-4f783b0117e8
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apileague.com/
- group: start
  title: ''
  type: Sandbox
  url: https://apileague.com/playground/
- group: build
  href: https://artifacts.apis.io/api-league/packages/api-league-packages.yml
  title: ''
  type: Packages
  url: packages/api-league-packages.yml
- group: build
  href: https://artifacts.apis.io/api-league/packages/api-league-packages.yml
  title: ''
  type: SDKs
  url: packages/api-league-packages.yml
- group: agent
  href: https://artifacts.apis.io/api-league/llms/api-league-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-league-llms.txt
- group: agent
  href: https://artifacts.apis.io/api-league/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/api-league/conventions/api-league-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-league-conventions.yml
- group: design
  href: https://artifacts.apis.io/api-league/errors/api-league-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-league-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-league/lifecycle/api-league-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/api-league-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/api-league/conformance/api-league-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-league-conformance.yml
- group: design
  href: https://artifacts.apis.io/api-league/data-model/api-league-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-league-data-model.yml
- group: other
  href: https://artifacts.apis.io/api-league/overlays/api-league-text-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/api-league-text-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/api-league/rate-limits/api-league-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-league-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-league/plans/api-league-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-league-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/api-league/finops/api-league-finops.yml
  title: ''
  type: FinOps
  url: finops/api-league-finops.yml
- group: commercial
  href: https://artifacts.apis.io/api-league/terms/api-league-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/api-league-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/api-league/privacy/api-league-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/api-league-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/api-league/eligibility/api-league-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/api-league-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/api-league/ai-preferences/api-league-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/api-league-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/api-league/data-license/api-league-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/api-league-data-license.yml
created: '2025-03-01'
description: API League is a single-key hub of 55 read-only HTTP APIs spanning twelve categories — Books, News, Humor, Food, Knowledge, Games, Art, Web, Text, Media, Math and Storage — operated by skycraft GmbH of Dresden, Germany, which has been shipping developer APIs since 2015. Every operation is an HTTP GET against https://api.apileague.com, authenticated with one API key passed as an api-key query parameter or an x-api-key header, and described by a published OpenAPI 3.0 contract (v1.9.0) that carries an operationId, a summary, a tag and a worked response example on all 55 operations. Billing is metered in tokens per day rather than requests per month, and every response returns X-API-Quota-Request, X-API-Quota-Used and X-API-Quota-Left so a consumer can read its remaining budget at runtime. Client libraries are generated for 21 languages from that contract, though only the JavaScript client is published to a package registry. Pricing is fully self-serve across four tiers from a free
  50-token-per-day plan to $199/mo, with a 99.9% uptime target and a public status page.
features:
- description: Access to over 60 best-in-class APIs across books, news, humor, food, knowledge, art, web, text, and media categories.
  name: 60+ APIs
- description: Official SDKs available in 21 programming languages including Java, JavaScript, Python, Go, and C#.
  name: SDKs in 21 Languages
- description: Ready-to-use Postman collections for testing and exploring all available APIs.
  name: Postman Collections
- description: Multi-language code examples for every API endpoint.
  name: Code Examples
- description: Free API key signup allowing immediate access to the platform without upfront payment.
  name: Free API Key
- description: Built-in AI chat assistant to help developers navigate the API catalog.
  name: AI Chat Assistant
finops:
- has_sources: true
  method: derived
  name: API League Finops
  primary_unit: tokens/day
  service_category: ''
  slug: api-league-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-league.png
layout: provider
modified: '2026-09-02'
name: API League
nav: Providers
network: true
overview: 'API League publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Art API, Books API, Food API, and 9 more. Tagged areas include API Marketplace, Books, Developer Tools, Food, and Humor.


  The API League catalog on APIs.io includes 1 Spectral governance ruleset.


  API League''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: API League Plans Pricing
  plan_count: 4
  slug: api-league-plans-pricing
- name: API League Price Estimates
  plan_count: 0
  slug: api-league-price-estimates
random_paper: 26
rate_limits:
- limit_count: 12
  name: API League Rate Limits
  slug: api-league-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: API League API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: api-league-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 60.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.31
  coverage:
    artifact_dirs: 37
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/api-league/api-league-2026-06-20T172214.png
security:
- kind: authentication
  name: API League Authentication
  slug: api-league-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: API League Domain Security
  slug: api-league-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 7
skills:
- name: Call an API League endpoint correctly
  slug: api-league-getting-started
  url: https://artifacts.apis.io/api-league/skills/api-league-getting-started.md
- name: Use the API League key-value store safely
  slug: api-league-key-value-store
  url: https://artifacts.apis.io/api-league/skills/api-league-key-value-store.md
- name: Search, screenshot and process images
  slug: api-league-media-and-images
  url: https://artifacts.apis.io/api-league/skills/api-league-media-and-images.md
- name: Research a news topic and extract the article
  slug: api-league-news-and-content
  url: https://artifacts.apis.io/api-league/skills/api-league-news-and-content.md
- name: Find a recipe and compute its nutrition
  slug: api-league-recipes-and-nutrition
  url: https://artifacts.apis.io/api-league/skills/api-league-recipes-and-nutrition.md
- name: Analyze a body of text
  slug: api-league-text-analysis
  url: https://artifacts.apis.io/api-league/skills/api-league-text-analysis.md
- name: Search the web and extract a page
  slug: api-league-web-extraction
  url: https://artifacts.apis.io/api-league/skills/api-league-web-extraction.md
slug: api-league
tags:
- API Marketplace
- Books
- Developer Tools
- Food
- Humor
- News
- SDK
- Text Processing
use_cases:
- description: Build news aggregators, book discovery apps, and article readers using News and Books APIs.
  name: Content Applications
- description: Integrate recipe search, nutrition data, and drink recommendations into food applications.
  name: Food and Recipe Platforms
- description: Add sentiment analysis, language detection, readability scoring, and entity extraction to applications.
  name: Text Analysis
- description: Integrate jokes, memes, GIFs, trivia, and humor APIs into games and social applications.
  name: Entertainment Apps
- description: Add screenshot capture, image search, color detection, and vector search to media workflows.
  name: Media Processing
- description: Embed quotes, trivia, life hacks, affirmations, and riddles into productivity and wellness apps.
  name: Knowledge Products
website: https://apileague.com
---
