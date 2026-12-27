---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rakuten Agentic Access
  operation_count: 3
  slug: rakuten-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Keyword and parameter search across all Rakuten Ichiba marketplace items, returning item titles, prices, images, shop information, and ranking signals.
  name: Rakuten Ichiba Item Search API
  slug: ichiba-item-search
- description: Returns the hierarchical genre tree used to categorize items across Rakuten Ichiba, enabling category navigation and browse-based product discovery.
  name: Rakuten Ichiba Genre Search API
  slug: ichiba-genre-search
- description: Returns tags associated with a genre, supporting faceted navigation and refinement of Ichiba item browse.
  name: Rakuten Ichiba Tag Search API
  slug: ichiba-tag-search
- description: Returns top-ranked items across Rakuten Ichiba by genre, age, and gender, used for trend and bestseller displays.
  name: Rakuten Ichiba Ranking API
  slug: ichiba-item-ranking
- description: Price Navi (Product Search) returns aggregated product records with multi-shop price comparisons, ratings, and review metadata for Ichiba.
  name: Rakuten Item Price Navi API
  slug: ichiba-product-search
- description: Unified search across all Rakuten Books catalogs (books, CDs, DVDs, games, software, magazines), returning normalized product records and Rakuten Books shop information.
  name: Rakuten Books Total Search API
  slug: books-total-search
- description: Search Rakuten Books for Japanese-language and translated books by title, author, ISBN, publisher, and other metadata.
  name: Rakuten Books Book Search API
  slug: books-book-search
- description: Search Rakuten Books CD catalog by title, artist, label, and release date.
  name: Rakuten Books CD Search API
  slug: books-cd-search
- description: Search Rakuten Books DVD and Blu-ray catalog including movies, TV, anime, and live performances.
  name: Rakuten Books DVD / Blu-ray Search API
  slug: books-dvd-search
- description: Search Rakuten Books foreign-language books catalog (mostly English-language).
  name: Rakuten Books Foreign Book Search API
  slug: books-foreign-search
- description: Search Rakuten Books magazine catalog by title, publisher, and issue date.
  name: Rakuten Books Magazine Search API
  slug: books-magazine-search
- description: Search Rakuten Books video game catalog across major consoles and platforms.
  name: Rakuten Books Game Search API
  slug: books-game-search
- description: Search Rakuten Books PC software catalog.
  name: Rakuten Books Software Search API
  slug: books-software-search
- description: Returns the genre tree for Rakuten Books, used for browse and navigation across the unified Books catalog.
  name: Rakuten Books Genre Search API
  slug: books-genre-search
- description: Search Rakuten Kobo's eBook catalog for digital reading content across Japanese and international titles.
  name: Rakuten Kobo eBook Search API
  slug: kobo-ebook-search
- description: Returns the Kobo eBook genre hierarchy for browse and filter.
  name: Rakuten Kobo Genre Search API
  slug: kobo-genre-search
- description: Lightweight keyword and area search over Rakuten Travel's Japanese hotel inventory, returning hotel name, location, and basic descriptors.
  name: Rakuten Travel Simple Hotel Search API
  slug: travel-simple-hotel-search
- description: Returns full hotel detail records including amenities, addresses, images, and access information for one or more Rakuten Travel hotels by hotel number.
  name: Rakuten Travel Hotel Detail Search API
  slug: travel-hotel-detail-search
- description: Searches for hotels with vacancy for given check-in and check-out dates, party composition, and budget filters.
  name: Rakuten Travel Vacant Hotel Search API
  slug: travel-vacant-hotel-search
- description: Returns Rakuten Travel's hierarchical Japanese area classification (prefecture / region / detail), used to scope hotel searches and build location filters.
  name: Rakuten Travel Area Class API
  slug: travel-get-area-class
- description: Full-text keyword search across Rakuten Travel hotel inventory, with filters for area, price, and rating.
  name: Rakuten Travel Keyword Hotel Search API
  slug: travel-keyword-hotel-search
- description: Returns the list of hotel chains available on Rakuten Travel, used to scope searches to a specific brand.
  name: Rakuten Travel Hotel Chain List API
  slug: travel-hotel-chain-list
- description: Returns top-ranked Rakuten Travel hotels by area and category for trend, bestseller, and recommendation displays.
  name: Rakuten Travel Hotel Ranking API
  slug: travel-hotel-ranking
- description: Returns the Rakuten Recipe category hierarchy (large, medium, small) used for browse navigation of user-submitted Japanese recipes.
  name: Rakuten Recipe Category List API
  slug: recipe-category-list
- description: Returns top-ranked recipes within a Rakuten Recipe category, with images, ingredients, and recipe URLs.
  name: Rakuten Recipe Category Ranking API
  slug: recipe-category-ranking
- description: Search Rakuten GORA Japanese golf courses by name, area, and facility attributes.
  name: Rakuten GORA Golf Course Search API
  slug: gora-golf-course-search
- description: Returns full golf course detail records on Rakuten GORA including holes, yardage, fees, access, and amenities.
  name: Rakuten GORA Golf Course Detail API
  slug: gora-golf-course-detail
- description: Search Rakuten GORA tee-time plans by course, date, party size, and budget — used to surface bookable golf rounds.
  name: Rakuten GORA Golf Plan Search API
  slug: gora-plan-search
- description: Rakuten Pay is Rakuten's e-money / QR payment service for Japan, integrated by merchants directly or via PSPs. The merchant API handles order creation, payment authorization, capture, refunds, and rec
  name: Rakuten Pay Merchant API
  slug: rakuten-pay
- description: RMS (Rakuten Merchant Server) is the operational API for Rakuten Ichiba sellers, covering item management, order management, shipping, inventory, and customer messaging. Access is restricted to approv
  name: Rakuten RMS (Merchant Server) API
  slug: rms
- baseURL: https://app.rakuten.co.jp
  baseurl_source: declared
  description: The Ichibagt API from Rakuten — 1 operation(s) for ichibagt.
  name: Rakuten Ichibagt API
  slug: rakuten-ichibagt-api
- baseURL: https://app.rakuten.co.jp
  baseurl_source: declared
  description: The Ichibams API from Rakuten — 1 operation(s) for ichibams.
  name: Rakuten Ichibams API
  slug: rakuten-ichibams-api
- baseURL: https://app.rakuten.co.jp
  baseurl_source: declared
  description: The Ichibaranking API from Rakuten — 1 operation(s) for ichibaranking.
  name: Rakuten Ichibaranking API
  slug: rakuten-ichibaranking-api
artifact_total: 48
collections:
- collection_type: open
  name: Rakuten Web Services Ichibagt API
  slug: open-rakuten-ichibagt-api
- collection_type: open
  name: Rakuten Web Services Ichibagt Ichibams API
  slug: open-rakuten-ichibams-api
- collection_type: open
  name: Rakuten Web Services Ichibagt Ichibaranking API
  slug: open-rakuten-ichibaranking-api
- collection_type: open
  name: Rakuten Web Services API
  slug: open-rakuten
common:
- group: design
  href: https://artifacts.apis.io/rakuten/rules/rakuten-rules.yml
  title: ''
  type: Spectral
  url: rules/rakuten-rules.yml
- group: design
  href: https://artifacts.apis.io/rakuten/json-ld/rakuten-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rakuten-context.jsonld
- group: design
  href: https://artifacts.apis.io/rakuten/vocabulary/rakuten-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rakuten-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rakuten/data-model/rakuten-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rakuten-data-model.yml
- group: design
  href: https://artifacts.apis.io/rakuten/conformance/rakuten-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rakuten-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rakuten/llms/rakuten-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rakuten-llms.txt
- group: other
  href: https://artifacts.apis.io/rakuten/hosts/rakuten-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rakuten-hosts.yml
- group: build
  href: https://artifacts.apis.io/rakuten/integrations/rakuten-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rakuten-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rakuten/vendors/rakuten-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rakuten-vendors.yml
- group: build
  href: https://artifacts.apis.io/rakuten/packages/rakuten-packages.yml
  title: ''
  type: SDKs
  url: packages/rakuten-packages.yml
- group: build
  href: https://artifacts.apis.io/rakuten/packages/rakuten-packages.yml
  title: ''
  type: Packages
  url: packages/rakuten-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.rakuten.com/terms_and_conditions
- group: operate
  title: ''
  type: Support
  url: https://api.rakuten.com/help
- group: auth
  title: ''
  type: Security
  url: https://global.rakuten.com/corp/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.rakuten.com/privacy_policy
- group: other
  title: ''
  type: Leadership
  url: https://global.rakuten.com/corp/about/team/01.html
- group: start
  title: ''
  type: GettingStarted
  url: https://api.rakuten.com/welcome.htm
- group: other
  href: https://artifacts.apis.io/rakuten/capabilities/rakuten-capability-edges.yml
  title: Rakuten Business Capability Map
  type: CapabilityMap
  url: capabilities/rakuten-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/rakuten/plans/rakuten-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rakuten-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rakuten/rate-limits/rakuten-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rakuten-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rakuten/finops/rakuten-finops.yml
  title: ''
  type: FinOps
  url: finops/rakuten-finops.yml
- group: agent
  href: https://artifacts.apis.io/rakuten/agentic-access/rakuten-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rakuten-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rakuten/security/rakuten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rakuten-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rakuten/authentication/rakuten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rakuten-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://global.rakuten.com/corp/
- group: company
  title: ''
  type: ConsumerWebsite
  url: https://www.rakuten.co.jp/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://webservice.rakuten.co.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://webservice.rakuten.co.jp/documentation
- group: other
  title: ''
  type: APIList
  url: https://webservice.rakuten.co.jp/documentation
- group: start
  title: ''
  type: Signup
  url: https://webservice.rakuten.co.jp/app/create
- group: other
  title: ''
  type: RMS
  url: https://webservice.rms.rakuten.co.jp/
- group: other
  title: ''
  type: RakutenPay
  url: https://pay.rakuten.co.jp/business/
- group: company
  title: ''
  type: InvestorRelations
  url: https://global.rakuten.com/corp/investors/
- group: company
  title: ''
  type: News
  url: https://global.rakuten.com/corp/news/
- group: other
  title: ''
  type: Sustainability
  url: https://global.rakuten.com/corp/sustainability/
- group: company
  title: ''
  type: Careers
  url: https://global.rakuten.com/corp/careers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rakutentech
- group: company
  title: ''
  type: TechBlog
  url: https://engineering.rakuten.today/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rakuten/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rakutentech/sorify
coverage:
  checked: '2026-12-10'
  detail: Developer portal provides HTML documentation but no ...
  evidence:
  - status: 200
    url: https://developers.rakuten.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: Rakuten Group is a Japan-headquartered internet conglomerate spanning e-commerce (Rakuten Ichiba), fintech (Rakuten Bank, Rakuten Card, Rakuten Securities), digital content (Rakuten Books, Kobo, Viki), travel (Rakuten Travel), telecom (Rakuten Mobile, Rakuten Symphony), and advertising (Rakuten Advertising). Rakuten exposes a long-standing public developer platform — Rakuten Web Services (webservice.rakuten.co.jp) — that offers REST/JSON APIs for searching Ichiba items and genres, books, CDs, DVDs, games, software, magazines, Kobo eBooks, Rakuten Travel hotels (simple, detail, vacant, keyword), Rakuten Recipe, and Rakuten GORA golf courses. All RWS APIs use a Rakuten application ID for authentication and are read-only. Rakuten separately operates merchant-facing RMS (Rakuten Merchant Server) APIs and Rakuten Pay merchant APIs, which are partner-gated.
finops:
- has_sources: false
  method: generated
  name: Rakuten Finops
  primary_unit: ''
  service_category: API
  slug: rakuten-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rakuten.png
json_schemas:
- name: IchibaGenreSearchResponse
  property_count: 4
  slug: rakuten-ichiba-genre-search-response
- name: IchibaItemRankingResponse
  property_count: 3
  slug: rakuten-ichiba-item-ranking-response
- name: IchibaItemSearchResponse
  property_count: 7
  slug: rakuten-ichiba-item-search-response
jsonld:
- class_count: 6
  name: Rakuten Context
  property_count: 33
  slug: rakuten-context
layout: provider
modified: '2026-05-23'
name: Rakuten
nav: Providers
network: true
overview: 'Rakuten publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Ichibagt API, Ichibams API, Ichibaranking API, and 30 more. Tagged areas include E-Commerce, Travel, Books, Recipes, and Golf.


  The Rakuten catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rakuten''s developer surface includes support, getting-started guide, authentication, documentation, signup flow, product news, GitHub presence, and 33 more developer resources.'
plans:
- name: Rakuten Plans Pricing
  plan_count: 1
  slug: rakuten-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Rakuten Rate Limits
  slug: rakuten-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Rakuten API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: rakuten-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 20.4
      score: 22.2
      weight: 0.15
    base: 46.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 63.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 59.8
    discoverability: 69.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rakuten/rakuten-2026-06-20T192542.png
security:
- kind: authentication
  name: Rakuten Authentication
  slug: rakuten-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Rakuten Domain Security
  slug: rakuten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rakuten
tags:
- E-Commerce
- Travel
- Books
- Recipes
- Golf
- Japan
- Fintech
- Telecommunications
- Rakuten Web Services
website: https://global.rakuten.com/corp/
---
