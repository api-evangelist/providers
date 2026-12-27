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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: everydata.io Agentic Access
  operation_count: 243
  slug: everydata-io-agentic-access
  summary_line: 243 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: The Account API from everydata.io, for account.
  name: everydata.io Account API
  slug: everydata-io-account-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Stays from airbnb.com (`/abn`, beta): search by location with optional dates and guests (price for the stay, rating, bedrooms/beds/bathrooms, property type, neighbourhood, coordinates as Airbnb publis'
  name: everydata.io Airbnb API
  slug: everydata-io-airbnb-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Products from alternate.de (`/alt`): keyword search with brand, price, strike price, rating and availability, and product details with RRP, shipping cost, delivery window, EAN, manufacturer part numbe'
  name: everydata.io Alternate API
  slug: everydata-io-alternate-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details, search, offers, sellers, best sellers, and deals for all Amazon marketplaces (`/amz`). Realtime, no database in between. Comparable to the Product Advertising API, in a more condensed
  name: everydata.io Amazon API
  slug: everydata-io-amazon-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Apple App Store app details (incl. rating histogram, in-app purchases, ads flag), keyword search, customer reviews with developer responses and developer apps for every storefront (`/aps`). Field name
  name: everydata.io App Store API
  slug: everydata-io-app-store-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details, reviews and keyword search from asos.com marketplaces (`/aso`).
  name: everydata.io Asos API
  slug: everydata-io-asos-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Used and new car listings from autoscout24.de, .at and .it (`/asc`): search by make, model, price, year, mileage, fuel and distance with total result counts, and full listing details with the AutoScou'
  name: everydata.io Auto Scout24 API
  slug: everydata-io-autoscout24-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Luxury watch listings from chrono24.de, .at, .ch, .com, .co.uk, .fr, .it and .es (`/c24`): keyword search with price, condition and sort filters (price, shipping, seller type, country, sponsored flag)'
  name: everydata.io Chrono24 API
  slug: everydata-io-chrono24-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: The Dataset API from everydata.io, for dataset.
  name: everydata.io Dataset API
  slug: everydata-io-dataset-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Spanish real estate from fotocasa.es (`/fct`): listings for sale or to rent in a city, district, neighbourhood or province, filtered by property type, price, rooms, bathrooms and surface (30 per page,'
  name: everydata.io Fotocasa API
  slug: everydata-io-fotocasa-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Freelance project search and project details from freelance.de (`/frl`), field names shared with freelancermap (`/fmp`). Project data only – no contact persons or freelancer profiles.
  name: everydata.io Freelance.de API
  slug: everydata-io-freelance-de-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Freelance project search (keyword, city, remote share, category, contract type, facets) and project details from freelancermap.de / freelancermap.com (`/fmp`). Company names only – no contact-person d
  name: everydata.io Freelancermap API
  slug: everydata-io-freelancermap-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Price comparison from geizhals.de, .at and .eu (`/gzh`): keyword search with best price and offer counts, product details with the offers of all merchants (price, shipping, total price, availability, '
  name: everydata.io Geizhals API
  slug: everydata-io-geizhals-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Android app details, keyword search, reviews (token paging, without user names) and developer app lists from the Google Play Store (`/gpl`); app field names shared with the Apple App Store API (`/aps`
  name: everydata.io Google Play API
  slug: everydata-io-google-play-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'HORNBACH home-improvement shop (`/hbh`, hornbach.de and hornbach.at): keyword search with price, strike price, rating, brand, online and in-store availability and seller, and product details with EANs'
  name: everydata.io Hornbach API
  slug: everydata-io-hornbach-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Price comparison from idealo.de (`/idl`, beta): keyword search with lowest price, offer counts, rating, key features, energy label and category, and product details with the offers of the listed shops'
  name: everydata.io Idealo API
  slug: everydata-io-idealo-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Austrian real-estate listings from immobilienscout24.at (`/isa`): search by place (city, district, federal state or zip), rent/buy, property type, price, rooms and living space with sorting and paging'
  name: everydata.io ImmoScout24 AT API
  slug: everydata-io-immoscout24-at-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details, reviews and keyword search from kaufland.de (`/kfl`).
  name: everydata.io Kaufland API
  slug: everydata-io-kaufland-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Classified ads from kleinanzeigen.de (`/kla`): keyword/category search with location, radius, price, seller-type and ad-type filters, ad details and the category tree. No seller names, user ids or con'
  name: everydata.io Kleinanzeigen API
  slug: everydata-io-kleinanzeigen-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details (title, manufacturer, price, rating), reviews and search from lidl.de (`/ldl`).
  name: everydata.io Lidl API
  slug: everydata-io-lidl-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Product details, keyword search and reviews from MediaMarkt and Saturn (`/mms`): mediamarkt.de, saturn.de and the MediaMarkt shops in Austria, Switzerland, the Netherlands, Belgium, Spain, Poland, Hun'
  name: everydata.io Media Markt API
  slug: everydata-io-mediamarkt-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Spanish groceries from tienda.mercadona.es (`/mcd`): keyword search, product details (EAN, price in EUR, unit price, previous price, ingredients, allergens, origin, suppliers, storage instructions, im'
  name: everydata.io Mercadona API
  slug: everydata-io-mercadona-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Products from mindfactory.de (`/mfd`): keyword search with price, stock status and units sold, and product details with stock and delivery time, rating, EAN, manufacturer part number, technical data a'
  name: everydata.io Mindfactory API
  slug: everydata-io-mindfactory-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'OBI home-improvement shop (`/obi`, obi.de and obi.at): keyword search with price, RRP, rating, brand and online availability, and product details with EAN, shipping cost, delivery estimate, reserve & '
  name: everydata.io OBI API
  slug: everydata-io-obi-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'US local classifieds from offerup.com (`/ofu`): listing search by keyword around a US zip code or coordinates within a radius of up to 80 miles, with price range, condition, category and sorting (~50 '
  name: everydata.io Offer Up API
  slug: everydata-io-offerup-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details, keyword search and reviews from the German shop otto.de (`/ott`).
  name: everydata.io Otto API
  slug: everydata-io-otto-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'US resale fashion from poshmark.com (`/psh`): listing search by keyword, department, category, brand, size, color, condition, price range and availability (48 per page, sorting by relevance, newest, p'
  name: everydata.io Poshmark API
  slug: everydata-io-poshmark-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Electronics and components from reichelt.de (`/rch`): keyword search with manufacturer, price, availability and key attributes, and product details with EAN, manufacturer part number, technical data, '
  name: everydata.io Reichelt API
  slug: everydata-io-reichelt-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'UK property listings from rightmove.co.uk (`/rmv`, beta): search for sale or to rent by place name or location id with price, bedrooms and sorting, and property details with price, size, tenure, counc'
  name: everydata.io Rightmove API
  slug: everydata-io-rightmove-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Low-cost SEO data (`/seo`, beta) with DataForSEO v3 paths and field names below the `/seo` prefix: organic results of DuckDuckGo, Google Autocomplete, multi-source keyword suggestions and long-tail id'
  name: everydata.io SEO Data API
  slug: everydata-io-seo-data-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: The Status API from everydata.io, for status.
  name: everydata.io Status API
  slug: everydata-io-status-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Steam store (`/stm`): keyword search and game / app details from the store''s public JSON – price, original price and discount in the currency of the chosen store country (default de = EUR), free-to-pl'
  name: everydata.io Steam API
  slug: everydata-io-steam-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Job search (keyword, location/radius, home office, working hours, facets) and job details from stepstone.de, stepstone.at, stepstone.be and stepstone.nl (`/stp`), field names shared with the job-board
  name: everydata.io Stepstone API
  slug: everydata-io-stepstone-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Food delivery data from swiggy.com (`/swg`, India): restaurants that deliver to a location (coordinates or one of 50+ cities), with a keyword search for dishes, cuisines or restaurant names, rating, c'
  name: everydata.io Swiggy API
  slug: everydata-io-swiggy-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Trading cards, sealed products and supplies from the TCGplayer marketplace (`/tcg`, US): keyword search with product line, set, rarity, lowest / market / median price and listing counts, product detai'
  name: everydata.io TC Gplayer API
  slug: everydata-io-tcgplayer-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'UK groceries from tesco.com (`/tsc`): keyword search with price in GBP, unit price, Clubcard price and promotions (multi-buys, meal deals with validity dates), availability, category path, rating, EAN'
  name: everydata.io Tesco API
  slug: everydata-io-tesco-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details, keyword search and reviews from the Thomann music shops (thomann.de and all country shops, `/thm`).
  name: everydata.io Thomann API
  slug: everydata-io-thomann-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Wine data from vivino.com (`/vvn`): wine search by keyword, wine type, origin country, grape, region, minimum rating and price range (24 vintages per page with average rating, number of ratings, best '
  name: everydata.io Vivino API
  slug: everydata-io-vivino-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details, reviews and keyword search for walmart.com / walmart.ca (`/wlm`).
  name: everydata.io Walmart API
  slug: everydata-io-walmart-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Classified, real-estate and car ads from willhaben.at, Austria''s largest marketplace (`/wlh`): keyword/category search across the marketplace, real-estate (rent/buy) and vehicle search areas with loca'
  name: everydata.io Willhaben API
  slug: everydata-io-willhaben-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Stock, market, screener, calendar and news data from Yahoo Finance (`/yho`). Responses keep the Yahoo JSON structure. Operations Yahoo no longer offers publicly return HTTP 501.
  name: everydata.io Yahoo Finance API
  slug: everydata-io-yahoo-finance-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Video, channel, playlist, comment and community post data with cursor-based pagination (`/ytb`).
  name: everydata.io YouTube API
  slug: everydata-io-youtube-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: Product details and keyword search for all Zalando country shops (`/zal`).
  name: everydata.io Zalando API
  slug: everydata-io-zalando-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Real estate data from zillow.com: property search (location, coordinates, polygon, address, MLS, URL), property details, photos, price/tax history, Zestimate, schools, similar homes, rent estimate and'
  name: everydata.io Zillow API
  slug: everydata-io-zillow-api
- baseURL: https://api.everydata.io
  baseurl_source: declared
  description: 'Restaurants from zomato.com (`/zmt`, India): search a city, optionally around a locality and by cuisine, for dining out, delivery or nightlife (rating, dining and delivery ratings with review counts, '
  name: everydata.io Zomato API
  slug: everydata-io-zomato-api
artifact_total: 58
common:
- group: agent
  href: https://artifacts.apis.io/everydata-io/agentic-access/everydata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everydata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/everydata-io/rate-limits/everydata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everydata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/everydata-io/plans/everydata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everydata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/everydata-io/rules/everydata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/everydata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/everydata-io/json-ld/everydata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everydata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/everydata-io/vocabulary/everydata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everydata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everydata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everydata-io/data-model/everydata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everydata-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/everydata-io/conventions/everydata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everydata-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/everydata-io/lifecycle/everydata-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/everydata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everydata-io/lifecycle/everydata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/everydata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everydata-io/errors/everydata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everydata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everydata-io/conformance/everydata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everydata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/everydata-io/overlays/everydata-io-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everydata-io-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/everydata-io/llms/everydata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everydata-io-llms.txt
- group: build
  href: https://artifacts.apis.io/everydata-io/mcp/everydata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/everydata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/everydata-io/mcp/everydata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everydata-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/everydata-io/well-known/everydata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everydata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/everydata-io/hosts/everydata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/everydata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/everydata-io/vendors/everydata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/everydata-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/everydata-io/authentication/everydata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everydata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everydata-io/security/everydata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everydata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everydata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://everydata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://everydata.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://everydata.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://everydata.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://everydata.io/signup
- group: start
  title: ''
  type: Login
  url: https://everydata.io/login
- group: operate
  title: ''
  type: StatusPage
  url: https://everydata.io/status
- group: operate
  title: ''
  type: Support
  url: https://everydata.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everydata.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everydata.io/legal/privacy
created: '2026-12-25'
description: everydata.io is a managed web scraping API and dataset service, operated from Germany, that returns realtime structured JSON from large marketplaces and listing sites such as Amazon, Walmart, Otto, Zalando, Zillow, ImmoScout24, Yahoo Finance, YouTube and freelancermap. Each request fetches the live page at call time. Data is available through a REST API with API keys, as bulk dataset jobs, or directly inside AI assistants such as Claude, Codex and ChatGPT through an MCP server. A free plan includes monthly requests with no credit card. The legal operator named in the imprint is Julian Wagner, Schmitten, Germany.
image: https://everydata.io/en/opengraph-image-ds8rmm
json_schemas:
- name: JobIn
  property_count: 2
  slug: everydata-io-job-in
jsonld:
- class_count: 3
  name: Everydata Io Context
  property_count: 7
  slug: everydata-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.everydata.io over streamable HTTP requiring OAuth; 31 tools listed.
  name: everydata.io MCP server
  slug: everydata-io-mcp-server
modified: '2026-12-25'
name: everydata.io
nav: Providers
network: true
overview: 'everydata.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Account API, Airbnb API, Alternate API, and 42 more. Tagged areas include Company, Web Scraping, Data Extraction, E-Commerce Data, and Real Estate Data.


  The everydata.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  everydata.io''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: everydata.io Plans Pricing
  plan_count: 9
  slug: everydata-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 8
  name: everydata.io Rate Limits
  slug: everydata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: everydata.io API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 13
  slug: everydata-io-rules
score:
  band: strong
  composite: 55.7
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
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.67
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 45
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: everydata.io Authentication
  slug: everydata-io-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: everydata.io Domain Security
  slug: everydata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: amazon-product-research
  slug: everydata-io-amazon-product-research
  url: https://artifacts.apis.io/everydata-io/skills/everydata-io-amazon-product-research.md
- name: check-quota-before-calls
  slug: everydata-io-check-quota-before-calls
  url: https://artifacts.apis.io/everydata-io/skills/everydata-io-check-quota-before-calls.md
- name: run-a-bulk-dataset-job
  slug: everydata-io-run-a-bulk-dataset-job
  url: https://artifacts.apis.io/everydata-io/skills/everydata-io-run-a-bulk-dataset-job.md
- name: zillow-property-lookup
  slug: everydata-io-zillow-property-lookup
  url: https://artifacts.apis.io/everydata-io/skills/everydata-io-zillow-property-lookup.md
slug: everydata-io
tags:
- Company
- Web Scraping
- Data Extraction
- E-Commerce Data
- Real Estate Data
- Datasets
- MCP
- AI Agents
website: https://everydata.io/
---
