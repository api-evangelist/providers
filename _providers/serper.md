---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Serper Agentic Access
  operation_count: 15
  slug: serper-agentic-access
  summary_line: 15 operations · 13 acting
api_count: 2
apis:
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Search autocomplete suggestions
  name: Serper Autocomplete API
  phrasing_intents:
  - id: autocomplete
    intent: Get Google search autocomplete suggestions
    question: What autocomplete suggestions does Google show for a search term?
  phrasing_ops: 1
  slug: serper-autocomplete-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Image search results
  name: Serper Images API
  phrasing_intents:
  - id: imageSearch
    intent: Search Google Images
    question: How do I find images for a keyword?
  phrasing_ops: 1
  slug: serper-images-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Google Lens reverse image search from an image URL. Exposed to every playground user; costs 3 credits per query.
  name: Serper Lens API
  phrasing_intents:
  - id: lensSearch
    intent: Reverse image search with Google Lens
    question: How do I find what a product image is on Google Lens?
  phrasing_ops: 1
  slug: serper-lens-api
- baseURL: https://api.serper.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Canonical Google geo-target lookup for the location parameter used by every Serper search endpoint, plus a service health check. The only Serper surface that answers unauthenticated.
  name: Serper Locations API
  phrasing_intents:
  - id: listLocations
    intent: Look up a supported location
    question: What canonical location value should I pass for a city in the UK?
  - id: getHealth
    intent: Check the service health
    question: Is the Serper location service up?
  phrasing_ops: 2
  slug: serper-locations-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Maps and location search
  name: Serper Maps API
  phrasing_intents:
  - id: mapsSearch
    intent: Search local businesses and places on Google Maps
    question: How do I find restaurants or shops near a location?
  phrasing_ops: 1
  slug: serper-maps-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: News search results
  name: Serper News API
  phrasing_intents:
  - id: newsSearch
    intent: Search Google News
    question: How do I get the latest news articles on a topic?
  phrasing_ops: 1
  slug: serper-news-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Patent search results
  name: Serper Patents API
  phrasing_intents:
  - id: patentsSearch
    intent: Search Google Patents
    question: Which patents match a keyword search?
  phrasing_ops: 1
  slug: serper-patents-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Local business and place search
  name: Serper Places API
  phrasing_intents:
  - id: placesSearch
    intent: Search local places
    question: How do I find restaurants or businesses near a location?
  phrasing_ops: 1
  slug: serper-places-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Google place reviews by cid, fid or placeId, cursor-paginated with nextPageToken. The only Serper endpoint that uses cursor pagination and the only one where mini-batch is unsupported.
  name: Serper Reviews API
  phrasing_intents:
  - id: placeReviews
    intent: Get Google reviews for a place
    question: How do I pull Google reviews for a place by its place ID?
  phrasing_ops: 1
  slug: serper-reviews-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Academic publication search
  name: Serper Scholar API
  phrasing_intents:
  - id: scholarSearch
    intent: Search Google Scholar for academic papers
    question: How do I find scholarly articles on a given topic?
  phrasing_ops: 1
  slug: serper-scholar-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Web search results
  name: Serper Search API
  phrasing_intents:
  - id: webSearch
    intent: Search Google results
    question: How do I get Google's top organic results for a keyword?
  phrasing_ops: 1
  slug: serper-search-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Product and shopping search results
  name: Serper Shopping API
  phrasing_intents:
  - id: shoppingSearch
    intent: Search Google Shopping for products
    question: How do I find products matching a search term on Google Shopping?
  phrasing_ops: 1
  slug: serper-shopping-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Video search results
  name: Serper Videos API
  phrasing_intents:
  - id: videoSearch
    intent: Search Google for videos
    question: How do I find videos on a given topic from Google?
  phrasing_ops: 1
  slug: serper-videos-api
- baseURL: https://google.serper.dev
  baseurl_source: declared
  description: Webpage content extraction
  name: Serper Scrape API
  phrasing_intents:
  - id: scrapeWebpage
    intent: Extract the contents of a webpage
    question: How do I pull the text and links out of a webpage?
  phrasing_ops: 1
  slug: serper-scrape-api
artifact_total: 44
collections:
- collection_type: open
  name: Serper Google Search Autocomplete API
  slug: open-serper-autocomplete-api
- collection_type: open
  name: Serper Google Search Autocomplete Images API
  slug: open-serper-images-api
- collection_type: open
  name: Serper Google Search Autocomplete Maps API
  slug: open-serper-maps-api
- collection_type: open
  name: Serper Google Search Autocomplete News API
  slug: open-serper-news-api
- collection_type: open
  name: Serper Google Search Autocomplete Patents API
  slug: open-serper-patents-api
- collection_type: open
  name: Serper Google Search Autocomplete Places API
  slug: open-serper-places-api
- collection_type: open
  name: Serper Google Search Autocomplete Scholar API
  slug: open-serper-scholar-api
- collection_type: open
  name: Serper Google Autocomplete Search API
  slug: open-serper-search-api
- collection_type: open
  name: Serper Google Search Autocomplete Shopping API
  slug: open-serper-shopping-api
- collection_type: open
  name: Serper Google Search Autocomplete Videos API
  slug: open-serper-videos-api
common:
- group: other
  href: https://artifacts.apis.io/serper/capabilities/serper-capability-edges.yml
  title: Serper Business Capability Map
  type: CapabilityMap
  url: capabilities/serper-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/serper/overlays/serper-webpage-scrape-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/serper-webpage-scrape-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/serper/agentic-access/serper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serper-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/serper/security/serper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serper-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/serper/authentication/serper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serper-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://serper.dev
- group: docs
  title: ''
  type: Documentation
  url: https://serper.dev
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Serper-API
- group: other
  title: ''
  type: X
  url: https://x.com/serperapi
- group: commercial
  title: ''
  type: Pricing
  url: https://serper.dev/#pricing
- group: commercial
  href: https://artifacts.apis.io/serper/plans/serper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serper-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/serper/rate-limits/serper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serper-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/serper/finops/serper-finops.yml
  title: ''
  type: FinOps
  url: finops/serper-finops.yml
- group: build
  href: https://artifacts.apis.io/serper/packages/serper-packages.yml
  title: ''
  type: Packages
  url: packages/serper-packages.yml
- group: agent
  href: https://artifacts.apis.io/serper/well-known/serper-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/serper-well-known.yml
- group: agent
  href: https://artifacts.apis.io/serper/mcp/serper-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/serper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/serper/llms/serper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serper-llms.txt
- group: design
  href: https://artifacts.apis.io/serper/conformance/serper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serper-conformance.yml
- group: design
  href: https://artifacts.apis.io/serper/errors/serper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serper/lifecycle/serper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serper-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://serper.betteruptime.com
- group: design
  href: https://artifacts.apis.io/serper/conventions/serper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serper-conventions.yml
- group: design
  href: https://artifacts.apis.io/serper/data-model/serper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serper-data-model.yml
- group: agent
  href: https://artifacts.apis.io/serper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://serper.dev/playground
- group: docs
  title: ''
  type: APIReference
  url: https://serper.dev/playground
- group: other
  title: ''
  type: Playground
  url: https://serper.dev/playground
- group: start
  title: ''
  type: GettingStarted
  url: https://serper.dev/signup
- group: start
  title: ''
  type: SignUp
  url: https://serper.dev/signup
- group: start
  title: ''
  type: Login
  url: https://serper.dev/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@serper.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serper.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serper.dev/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://serper.dev/cookies
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@serper/list/articles-3f700b49cbc4
- group: commercial
  href: https://artifacts.apis.io/serper/terms/serper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/serper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/serper/privacy/serper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/serper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/serper/eligibility/serper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/serper-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/serper/data-license/serper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/serper-data-license.yml
created: '2026-06-13'
description: Serper is the world's fastest and most affordable Google Search API, delivering real-time SERP data in 1-2 seconds via a simple REST interface. It supports web search, images, news, maps, places, videos, shopping, scholar, patents, and autocomplete — all returned as structured JSON. Widely used in AI agents, LLM pipelines, and SEO tooling, Serper uses a credit-based model with 2,500 free queries and volume pricing down to $0.30 per 1,000 requests.
examples:
- key_count: 2
  name: Serper Autocomplete Example
  slug: serper-autocomplete-example
- key_count: 2
  name: Serper Image Search Example
  slug: serper-image-search-example
- key_count: 2
  name: Serper News Search Example
  slug: serper-news-search-example
- key_count: 2
  name: Serper Scholar Search Example
  slug: serper-scholar-search-example
- key_count: 2
  name: Serper Shopping Search Example
  slug: serper-shopping-search-example
- key_count: 2
  name: Serper Web Search Example
  slug: serper-web-search-example
finops:
- has_sources: true
  method: derived
  name: Serper Finops
  primary_unit: queries
  service_category: ''
  slug: serper-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/serper.png
json_schemas:
- name: Serper Search Request
  property_count: 8
  slug: serper-search-request
- name: Serper Search Response
  property_count: 6
  slug: serper-search-response
jsonld:
- class_count: 53
  name: Serper Context
  property_count: 30
  slug: serper-context
layout: provider
modified: '2026-08-13'
name: Serper
nav: Providers
network: true
overview: 'Serper publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Autocomplete API, Images API, Lens API, and 11 more. Tagged areas include Search, SERP, Google Search, Artificial Intelligence, and LLM.


  The Serper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Serper''s developer surface includes authentication, documentation, pricing, API reference, getting-started guide, signup flow, support, and 32 more developer resources.'
plans:
- name: Serper Plans Pricing
  plan_count: 5
  slug: serper-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: Serper Rate Limits
  slug: serper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Serper — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: serper-jsonschema-spectral-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.26
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.3
    catalog_earned_first_party: 24.0
    catalog_gap: 36.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 14.4
    contract_quality: 57.6
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 28.6
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/serper/serper-2026-06-20T193723.png
security:
- kind: authentication
  name: Serper Authentication
  slug: serper-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Serper Domain Security
  slug: serper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: serper-local-business-lookup
  slug: serper-local-business-lookup
  url: https://artifacts.apis.io/serper/skills/serper-local-business-lookup.md
- name: serper-serp-monitoring
  slug: serper-serp-monitoring
  url: https://artifacts.apis.io/serper/skills/serper-serp-monitoring.md
- name: serper-visual-product-lookup
  slug: serper-visual-product-lookup
  url: https://artifacts.apis.io/serper/skills/serper-visual-product-lookup.md
- name: serper-web-research
  slug: serper-web-research
  url: https://artifacts.apis.io/serper/skills/serper-web-research.md
slug: serper
tags:
- Search
- SERP
- Google Search
- Artificial Intelligence
- LLM
- SEO
- Image
- News
- Maps
- Shopping
- Reviews
- Lens
- Web Scraping
- Web Search
- Agents
- Patents
- Scholar
- Autocomplete
- Places
- Video
website: https://serper.dev
---
