---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: FastAF Agentic Access
  operation_count: 59
  slug: fastaf-agentic-access
  summary_line: 59 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Account API from FastAF — 6 operation(s) for account.
  name: FastAF Account API
  phrasing_intents:
  - id: getUsage
    intent: Check my credit balance and usage
    question: How many credits do I have left on my account?
  - id: listRequests
    intent: List recent API requests
    question: What did my API key call recently?
  - id: getDailyUsage
    intent: See daily usage by endpoint
    question: How many credits did I use each day over the last 90 days?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys does my account have?
  - id: createApiKey
    intent: Create an API key
    question: How do I get a new API key for my account?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I disable an old API key?
  - id: createCheckout
    intent: Buy a credit pack
    question: How do I add more credits to my account?
  phrasing_ops: 7
  slug: fastaf-account-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Ai API from FastAF — 2 operation(s) for ai.
  name: FastAF AI API
  phrasing_intents:
  - id: getAi
    intent: Ask a question with Google AI Mode
    question: Can I ask a question and get Google's AI answer with cited links?
  - id: postAi
    intent: Ask a question with Google AI Mode (POST)
    question: Can I send a Google AI Mode question in a JSON body?
  - id: x402GetAi
    intent: Ask a question with Google AI Mode over x402
    question: Can I pay per call for Google AI Mode with x402?
  phrasing_ops: 3
  slug: fastaf-ai-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Amazon API from FastAF — 1 operation(s) for amazon.
  name: FastAF Amazon API
  phrasing_intents:
  - id: getAmazon
    intent: Get Amazon product or search results
    question: How do I get product details for an ASIN from Amazon?
  - id: postAmazon
    intent: Post Amazon search or product results
    question: Can I send an Amazon search as a POST body instead of query parameters?
  phrasing_ops: 2
  slug: fastaf-amazon-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The billing API from FastAF — 1 operation(s) for billing.
  name: FastAF Billing API
  phrasing_intents:
  - id: x402TopUp
    intent: Buy a credit pack for my API key
    question: How do I buy a credit pack for the account behind my API key?
  phrasing_ops: 1
  slug: fastaf-billing-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Ebay API from FastAF — 1 operation(s) for ebay.
  name: FastAF eBay API
  phrasing_intents:
  - id: getEbay
    intent: Get eBay search results or one item
    question: How do I scrape the price and seller of an eBay item?
  - id: postEbay
    intent: Post an eBay search URL and get results
    question: Can I send an eBay search URL in a POST body and get the results?
  phrasing_ops: 2
  slug: fastaf-ebay-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The ecommerce API from FastAF — 4 operation(s) for ecommerce.
  name: FastAF Ecommerce API
  phrasing_intents:
  - id: x402GetAmazon
    intent: Get Amazon product or search results
    question: How do I get product details for an ASIN from Amazon?
  - id: x402GetShopping
    intent: Get Google Shopping results
    question: How do I get shopping results for a product?
  - id: x402GetWalmart
    intent: Get Walmart search results
    question: How do I get Walmart search results from a search URL?
  - id: x402GetEbay
    intent: Get eBay search results or item details
    question: How do I get eBay search results from a search URL?
  phrasing_ops: 4
  slug: fastaf-ecommerce-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Jobs API from FastAF — 2 operation(s) for jobs.
  name: FastAF Jobs API
  phrasing_intents:
  - id: getJobs
    intent: Search Google Jobs listings
    question: What software engineering jobs are listed on Google Jobs for a given location?
  - id: postJobs
    intent: Search Google Jobs with a POST body
    question: Is there a POST version of the Google Jobs search that takes the query in the request body?
  - id: x402GetJobs
    intent: Pay-per-use Google Jobs search
    question: Can I pay for a Google Jobs search by sending a payment header and retrying?
  phrasing_ops: 3
  slug: fastaf-jobs-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Maps API from FastAF — 2 operation(s) for maps.
  name: FastAF Maps API
  phrasing_intents:
  - id: getMaps
    intent: Search Google Maps places
    question: How do I find restaurants near a location with FastAF Maps?
  - id: postMaps
    intent: Search Google Maps with a POST body
    question: Can I send a Maps search in a JSON body instead of query parameters?
  - id: x402GetMaps
    intent: Pay-per-use Google Maps search
    question: Can I pay for a Maps search by sending a PAYMENT-REQUIRED header?
  phrasing_ops: 3
  slug: fastaf-maps-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The News API from FastAF — 2 operation(s) for news.
  name: FastAF News API
  phrasing_intents:
  - id: getNews
    intent: Search Google News with query parameters
    question: How do I search Google News for a keyword and get the results back as JSON?
  - id: postNews
    intent: Search Google News with a POST body
    question: Can I send a Google News search as a JSON body instead of query parameters?
  - id: x402GetNews
    intent: Pay-per-use Google News search
    question: How do I pay for a Google News search by the credit and sign the payment header?
  phrasing_ops: 3
  slug: fastaf-news-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The real-estate API from FastAF — 1 operation(s) for real-estate.
  name: FastAF Real Estate API
  phrasing_intents:
  - id: x402GetZillow
    intent: Get Zillow listings from a search URL
    question: How do I pull home listings from a Zillow search URL?
  phrasing_ops: 1
  slug: fastaf-real-estate-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The research API from FastAF — 1 operation(s) for research.
  name: FastAF Research API
  phrasing_intents:
  - id: x402GetScholar
    intent: Search Google Scholar
    question: How do I find scholarly articles on a topic with Google Scholar?
  phrasing_ops: 1
  slug: fastaf-research-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Scholar API from FastAF — 1 operation(s) for scholar.
  name: FastAF Scholar API
  phrasing_intents:
  - id: getScholar
    intent: Search Google Scholar results
    question: How do I find scholarly articles about a topic on Google Scholar?
  - id: postScholar
    intent: Search Google Scholar with a POST body
    question: Can I send a Scholar search in a JSON body instead of query parameters?
  phrasing_ops: 2
  slug: fastaf-scholar-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Scrape API from FastAF — 1 operation(s) for scrape.
  name: FastAF Scrape API
  phrasing_intents:
  - id: getScrape
    intent: Scrape a public web page
    question: How do I get the HTML of a public web page?
  - id: postScrape
    intent: Scrape a public web page with a POST body
    question: Can I POST a URL to scrape a page instead of using query parameters?
  phrasing_ops: 2
  slug: fastaf-scrape-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Screenshot API from FastAF — 1 operation(s) for screenshot.
  name: FastAF Screenshot API
  phrasing_intents:
  - id: getScreenshot
    intent: Take a screenshot of a web page
    question: How do I capture a PNG screenshot of a public web page?
  - id: postScreenshot
    intent: Take a screenshot of a web page via POST
    question: Can I POST a URL to capture a screenshot instead of using query parameters?
  phrasing_ops: 2
  slug: fastaf-screenshot-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The screenshots API from FastAF — 1 operation(s) for screenshots.
  name: FastAF Screenshots API
  phrasing_intents:
  - id: x402GetScreenshot
    intent: Take a screenshot of a web page
    question: How do I capture a PNG screenshot of a public web page?
  phrasing_ops: 1
  slug: fastaf-screenshots-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The search API from FastAF — 1 operation(s) for search.
  name: FastAF Search API
  phrasing_intents:
  - id: x402GetSerp
    intent: Get Google search results as JSON
    question: How do I get live Google search results with title, link and snippet?
  phrasing_ops: 1
  slug: fastaf-search-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Serp API from FastAF — 1 operation(s) for serp.
  name: FastAF Serp API
  phrasing_intents:
  - id: getSerp
    intent: Get Google search results as JSON
    question: Can I get Google's organic search results with titles, links and snippets?
  - id: postSerp
    intent: Search Google with a POST body
    question: Can I send a Google search in a JSON body instead of query parameters?
  phrasing_ops: 2
  slug: fastaf-serp-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Shopping API from FastAF — 1 operation(s) for shopping.
  name: FastAF Shopping API
  phrasing_intents:
  - id: getShopping
    intent: Search Google Shopping results
    question: How do I find the cheapest running shoes in the US?
  - id: postShopping
    intent: Search Google Shopping with a POST body
    question: Can I send a Google Shopping search in a JSON body instead of query parameters?
  phrasing_ops: 2
  slug: fastaf-shopping-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Signup API from FastAF — 3 operation(s) for signup.
  name: FastAF Signup API
  phrasing_intents:
  - id: signupWithEmail
    intent: Start a free email-confirmed signup
    question: How do I get a free API key without a credit card?
  - id: confirmEmailLink
    intent: Confirm the signup email link
    question: What happens when I click the confirmation link in my email?
  - id: retiredAgentSignup
    intent: Use the retired agent signup endpoint
    question: Does the older v1 agent signup endpoint still create accounts?
  phrasing_ops: 3
  slug: fastaf-signup-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The social API from FastAF — 2 operation(s) for social.
  name: FastAF Social API
  phrasing_intents:
  - id: x402GetLinkedin
    intent: Get a public LinkedIn profile
    question: Can I pull a public LinkedIn profile by slug without logging in?
  - id: x402GetX
    intent: Get a public X profile
    question: Can I fetch a public X profile by username?
  phrasing_ops: 2
  slug: fastaf-social-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The video API from FastAF — 1 operation(s) for video.
  name: FastAF Video API
  phrasing_intents:
  - id: x402GetYoutube
    intent: Get a YouTube video transcript or search
    question: How do I get the transcript of a YouTube video by its ID?
  phrasing_ops: 1
  slug: fastaf-video-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Walmart API from FastAF — 1 operation(s) for walmart.
  name: FastAF Walmart API
  phrasing_intents:
  - id: getWalmart
    intent: Get Walmart search results from a URL
    question: How do I get the product results from a Walmart search URL?
  - id: postWalmart
    intent: Post a Walmart search URL and get results
    question: Can I POST a Walmart search URL and get the product results back?
  phrasing_ops: 2
  slug: fastaf-walmart-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The web-scraping API from FastAF — 1 operation(s) for web-scraping.
  name: FastAF Web Scraping API
  phrasing_intents:
  - id: x402GetScrape
    intent: Scrape a public web page
    question: How do I get the HTML of a public page with FastAF?
  phrasing_ops: 1
  slug: fastaf-web-scraping-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The X API from FastAF — 1 operation(s) for x.
  name: FastAF X API
  phrasing_intents:
  - id: getX
    intent: Get a public X profile
    question: How many followers does a public X profile have?
  - id: postX
    intent: Look up a public X profile
    question: Can I look up a Twitter profile by username with a POST request?
  phrasing_ops: 2
  slug: fastaf-x-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Youtube API from FastAF — 1 operation(s) for youtube.
  name: FastAF YouTube API
  phrasing_intents:
  - id: getYoutube
    intent: Get a YouTube transcript or search results
    question: How do I get the transcript of a YouTube video by its ID?
  - id: postYoutube
    intent: Post a YouTube transcript or search request
    question: Can I send a YouTube search as a JSON body instead of query parameters?
  phrasing_ops: 2
  slug: fastaf-youtube-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Zillow API from FastAF — 1 operation(s) for zillow.
  name: FastAF Zillow API
  phrasing_intents:
  - id: getZillow
    intent: Get Zillow listings from a search URL
    question: How do I scrape the homes listed on a Zillow search page?
  - id: postZillow
    intent: Post a Zillow search URL for listings
    question: Can I send a Zillow search URL in a POST body to get listings?
  phrasing_ops: 2
  slug: fastaf-zillow-api
- baseURL: https://api.fastaf.co
  baseurl_source: declared
  description: The Linked In API from FastAF — 1 operation(s) for linked in.
  name: FastAF Linked In API
  phrasing_intents:
  - id: getLinkedin
    intent: Get a public LinkedIn profile
    question: How do I get a public person's LinkedIn profile by slug?
  - id: postLinkedin
    intent: Get a public LinkedIn profile via POST
    question: Can I fetch a public LinkedIn profile with a POST body instead of a query string?
  phrasing_ops: 2
  slug: fastaf-linked-in-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/fastaf/capabilities/fastaf-capability-edges.yml
  title: FastAF Business Capability Map
  type: CapabilityMap
  url: capabilities/fastaf-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastaf/agentic-access/fastaf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastaf-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fastaf/plans/fastaf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastaf-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fastaf/rules/fastaf-rules.yml
  title: ''
  type: Spectral
  url: rules/fastaf-rules.yml
- group: design
  href: https://artifacts.apis.io/fastaf/json-ld/fastaf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fastaf-context.jsonld
- group: design
  href: https://artifacts.apis.io/fastaf/vocabulary/fastaf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastaf-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fastaf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fastaf/data-model/fastaf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fastaf-data-model.yml
- group: design
  href: https://artifacts.apis.io/fastaf/conventions/fastaf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fastaf-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fastaf/authentication/fastaf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastaf-authentication.yml
- group: design
  href: https://artifacts.apis.io/fastaf/errors/fastaf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastaf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastaf/conformance/fastaf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastaf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastaf/llms/fastaf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastaf-llms.txt
- group: other
  href: https://artifacts.apis.io/fastaf/a2a/fastaf-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fastaf-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fastaf/mcp/fastaf-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fastaf-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fastaf/well-known/fastaf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastaf-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastaf/hosts/fastaf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastaf-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastaf/vendors/fastaf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastaf-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://fastaf.co/signup/
- group: auth
  href: https://artifacts.apis.io/fastaf/security/fastaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastaf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastaf.co
- group: docs
  title: ''
  type: Documentation
  url: https://fastaf.co/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.fastaf.co/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://fastaf.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://fastaf.co/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastaf.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastaf.co/privacy/
- group: commercial
  href: https://artifacts.apis.io/fastaf/terms/fastaf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastaf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fastaf/privacy/fastaf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fastaf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fastaf/eligibility/fastaf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fastaf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fastaf/ai-preferences/fastaf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fastaf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fastaf/data-license/fastaf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fastaf-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fastaf.co/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fastaf.co/openapi.json
  - status: null
    url: https://api.fastaf.co/openapi.json
  - status: 401
    url: https://api.fastaf.co/mcp
  - status: 401
    url: https://api.fastaf.co/v1/graphql
  - status: 200
    url: https://fastaf.co
  reason: partner-login
  state: gated
created: '2026-10-24'
description: FastAF provides web scraping and SERP APIs designed for developers and AI agents. Their platform offers a suite of endpoints covering Amazon product data, Google search results, Google Maps, news, shopping, LinkedIn, YouTube, job listings, and more. Users can sign up for a free tier with two successful calls per account, and the service includes detailed documentation, pricing plans, and a dashboard for managing API keys. FastAF emphasizes easy integration with curl, JavaScript, and Python examples, and supports multiple languages for international users.
finops:
- has_sources: true
  method: derived
  name: FastAF Finops
  primary_unit: ''
  service_category: ''
  slug: fastaf-finops
  template: true
image: https://fastaf.co/_astro/og.D07nbNKl_1Cdovp.png
json_schemas:
- name: ApiKey
  property_count: 6
  slug: fastaf-api-key
- name: CreatedApiKey
  property_count: 8
  slug: fastaf-created-api-key
- name: RequestLogEntry
  property_count: 6
  slug: fastaf-request-log-entry
- name: UsageDay
  property_count: 5
  slug: fastaf-usage-day
jsonld:
- class_count: 5
  name: Fastaf Context
  property_count: 15
  slug: fastaf-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fastaf.co requiring an API key.
  name: FastAF MCP Server
  slug: fastaf-mcp-yml
modified: '2026-10-24'
name: FastAF
nav: Providers
network: true
overview: 'FastAF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Account API, AI API, Amazon API, and 24 more. Tagged areas include Web Scraping, SERP, Developer Tools, and AI Integration.


  The FastAF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FastAF''s developer surface includes authentication, signup flow, documentation, API reference, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: FastAF Plans Pricing
  plan_count: 6
  slug: fastaf-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: FastAF API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: fastaf-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.4
  coverage:
    artifact_dirs: 38
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 32.0
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fastaf/fastaf-2026-11-03T131852.png
security:
- kind: authentication
  name: FastAF Authentication
  slug: fastaf-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FastAF Domain Security
  slug: fastaf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: fastaf-manage-account
  slug: fastaf-manage-account
  url: https://artifacts.apis.io/fastaf/skills/fastaf-manage-account.md
- name: fastaf-signup-email
  slug: fastaf-signup-email
  url: https://artifacts.apis.io/fastaf/skills/fastaf-signup-email.md
slug: fastaf
tags:
- Web Scraping
- SERP
- Developer Tools
- AI Integration
website: https://fastaf.co
---
