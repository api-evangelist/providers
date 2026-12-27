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
    agent_skills: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The New York Times Company Agentic Access
  operation_count: 27
  slug: new-york-times-company-agentic-access
  summary_line: 27 operations
api_count: 11
apis:
- baseURL: https://api.nytimes.com/svc/archive/v1
  baseurl_source: contract
  description: The Archive API from The New York Times Company — 1 operation(s) for archive.
  name: The New York Times Company Archive API
  slug: new-york-times-company-archive-api
- baseURL: https://api.nytimes.com/svc/news/v3
  baseurl_source: contract
  description: The Content API from The New York Times Company — 2 operation(s) for content.
  name: The New York Times Company Content API
  slug: new-york-times-company-content-api
- baseURL: https://api.nytimes.com/svc/news/v3
  baseurl_source: contract
  description: The Content.json API from The New York Times Company — 1 operation(s) for content.json.
  name: The New York Times Company Content.json API
  slug: new-york-times-company-content-json-api
- baseURL: http://api.nytimes.com/svc/semantic/v2/geocodes
  baseurl_source: contract
  description: The Events API from The New York Times Company — 1 operation(s) for events.
  name: The New York Times Company Events API
  slug: new-york-times-company-events-api
- baseURL: https://api.nytimes.com/svc/books/v3
  baseurl_source: contract
  description: The Lists API from The New York Times Company — 4 operation(s) for lists.
  name: The New York Times Company Lists API
  slug: new-york-times-company-lists-api
- baseURL: https://api.nytimes.com/svc/books/v3
  baseurl_source: contract
  description: The Lists.json API from The New York Times Company — 1 operation(s) for lists.json.
  name: The New York Times Company Lists.json API
  slug: new-york-times-company-lists-json-api
- baseURL: https://api.nytimes.com/svc/mostpopular/v2
  baseurl_source: contract
  description: The Most Popular API from The New York Times Company — 4 operation(s) for most popular.
  name: The New York Times Company Most Popular API
  slug: new-york-times-company-most-popular-api
- baseURL: https://api.nytimes.com/svc/movies/v2
  baseurl_source: contract
  description: The Movies API from The New York Times Company — 3 operation(s) for movies.
  name: The New York Times Company Movies API
  slug: new-york-times-company-movies-api
- baseURL: http://api.nytimes.com/svc/semantic/v2/concept
  baseurl_source: contract
  description: The Name API from The New York Times Company — 1 operation(s) for name.
  name: The New York Times Company Name API
  slug: new-york-times-company-name-api
- baseURL: https://api.nytimes.com/svc/books/v3
  baseurl_source: contract
  description: The Reviews.json API from The New York Times Company — 1 operation(s) for reviews.json.
  name: The New York Times Company Reviews.json API
  slug: new-york-times-company-reviews-json-api
- baseURL: https://api.nytimes.com/svc/search/v2
  baseurl_source: declared
  description: The Search API from The New York Times Company — 1 operation(s) for search.
  name: The New York Times Company Search API
  slug: new-york-times-company-search-api
- baseURL: http://api.nytimes.com/svc/semantic/v2/concept
  baseurl_source: contract
  description: The Search.json API from The New York Times Company — 1 operation(s) for search.json.
  name: The New York Times Company Search.json API
  slug: new-york-times-company-search-json-api
- baseURL: https://api.nytimes.com/svc/topstories/v2
  baseurl_source: contract
  description: The Stories API from The New York Times Company — 1 operation(s) for stories.
  name: The New York Times Company Stories API
  slug: new-york-times-company-stories-api
- baseURL: http://api.nytimes.com/svc/suggest/v1
  baseurl_source: contract
  description: The Timestags API from The New York Times Company — 1 operation(s) for timestags.
  name: The New York Times Company Timestags API
  slug: new-york-times-company-timestags-api
- baseURL: http://api.nytimes.com/svc/community/v3
  baseurl_source: contract
  description: The User Content API from The New York Times Company — 4 operation(s) for user content.
  name: The New York Times Company User Content API
  slug: new-york-times-company-user-content-api
artifact_total: 69
collections:
- collection_type: open
  name: Archive
  slug: open-archive-api
- collection_type: open
  name: Article Search
  slug: open-article-search-v2
- collection_type: open
  name: Books API
  slug: open-books-api
- collection_type: open
  name: Community API
  slug: open-community-api-v3
- collection_type: open
  name: Geographic API
  slug: open-geo-api-v2
- collection_type: open
  name: Most Popular
  slug: open-most-popular-api-v2
- collection_type: open
  name: Archive API
  slug: open-new-york-times-company-archive-api
- collection_type: open
  name: Archive Content API
  slug: open-new-york-times-company-content-api
- collection_type: open
  name: Archive Content.json API
  slug: open-new-york-times-company-content-json-api
- collection_type: open
  name: Archive Events API
  slug: open-new-york-times-company-events-api
- collection_type: open
  name: Archive Lists API
  slug: open-new-york-times-company-lists-api
- collection_type: open
  name: Archive Lists.json API
  slug: open-new-york-times-company-lists-json-api
- collection_type: open
  name: Archive Most Popular API
  slug: open-new-york-times-company-most-popular-api
- collection_type: open
  name: Archive Movies API
  slug: open-new-york-times-company-movies-api
- collection_type: open
  name: Archive Name API
  slug: open-new-york-times-company-name-api
- collection_type: open
  name: Archive Search API
  slug: open-new-york-times-company-search-api
- collection_type: open
  name: Archive Search.json API
  slug: open-new-york-times-company-search-json-api
- collection_type: open
  name: Archive Stories API
  slug: open-new-york-times-company-stories-api
- collection_type: open
  name: Archive Timestags API
  slug: open-new-york-times-company-timestags-api
- collection_type: open
  name: Archive User Content API
  slug: open-new-york-times-company-user-content-api
- collection_type: open
  name: Semantic API
  slug: open-semantic-api
- collection_type: open
  name: TimesTags API
  slug: open-times-tags-v3
- collection_type: open
  name: Times Newswire API
  slug: open-timeswire-v3
- collection_type: open
  name: Top Stories
  slug: open-top-stories-v2
common:
- group: design
  href: https://artifacts.apis.io/new-york-times-company/rules/new-york-times-rules.yml
  title: ''
  type: Spectral
  url: rules/new-york-times-rules.yml
- group: design
  href: https://artifacts.apis.io/new-york-times-company/rules/new-york-times-company-rules.yml
  title: ''
  type: Spectral
  url: rules/new-york-times-company-rules.yml
- group: design
  href: https://artifacts.apis.io/new-york-times-company/rules/new-york-times-company-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/new-york-times-company-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/new-york-times-company/json-ld/new-york-times-company-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/new-york-times-company-context.jsonld
- group: design
  href: https://artifacts.apis.io/new-york-times-company/data-model/new-york-times-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/new-york-times-company-data-model.yml
- group: auth
  href: https://artifacts.apis.io/new-york-times-company/security/new-york-times-company-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/new-york-times-company-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/new-york-times-company/errors/new-york-times-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/new-york-times-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/new-york-times-company/conformance/new-york-times-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/new-york-times-company-conformance.yml
- group: auth
  href: https://artifacts.apis.io/new-york-times-company/well-known/new-york-times-company-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/new-york-times-company-security.txt
- group: auth
  href: https://artifacts.apis.io/new-york-times-company/well-known/new-york-times-company-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/new-york-times-company-partners-security.txt
- group: agent
  href: https://artifacts.apis.io/new-york-times-company/well-known/new-york-times-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/new-york-times-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/new-york-times-company/hosts/new-york-times-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/new-york-times-company-hosts.yml
- group: build
  href: https://artifacts.apis.io/new-york-times-company/integrations/new-york-times-company-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/new-york-times-company-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/new-york-times-company/vendors/new-york-times-company-vendors.yml
  title: ''
  type: Vendors
  url: vendors/new-york-times-company-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.nytimes.com/
- group: commercial
  href: https://artifacts.apis.io/new-york-times-company/plans/new-york-times-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/new-york-times-company-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/new-york-times-company/capabilities/new-york-times-company-capability-edges.yml
  title: The New York Times Company Business Capability Map
  type: CapabilityMap
  url: capabilities/new-york-times-company-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/new-york-times-company/agentic-access/new-york-times-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/new-york-times-company-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/new-york-times-company/security/new-york-times-company-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/new-york-times-company-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/new-york-times-company/security/new-york-times-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-york-times-company-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/new-york-times-company/authentication/new-york-times-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/new-york-times-company-authentication.yml
- group: company
  title: ''
  type: AboutCompany
  url: https://www.nytco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nytimes.com/
- group: other
  title: ''
  type: APIs
  url: https://developer.nytimes.com/apis
- group: start
  title: ''
  type: Signup
  url: https://developer.nytimes.com/accounts/create
- group: operate
  title: ''
  type: FAQ
  url: https://developer.nytimes.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.nytimes.com/terms
- group: docs
  title: ''
  type: AttributionGuidelines
  url: https://developer.nytimes.com/attribution
- group: company
  title: ''
  type: Blog
  url: https://open.nytimes.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/nytimes
- group: docs
  title: ''
  type: OpenAPISpecsRepo
  url: https://github.com/nytimes/public_api_specs
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:code@nytimes.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/The_New_York_Times_Company
- group: company
  title: ''
  type: AboutWirecutter
  url: https://www.nytco.com/products/wirecutter/
- group: company
  title: ''
  type: AboutCooking
  url: https://www.nytco.com/products/cooking/
- group: company
  title: ''
  type: AboutGames
  url: https://www.nytco.com/products/games/
- group: design
  href: https://artifacts.apis.io/new-york-times-company/rules/new-york-times-rules.yml
  title: ''
  type: SpectralRules
  url: rules/new-york-times-rules.yml
- group: design
  href: https://artifacts.apis.io/new-york-times-company/vocabulary/new-york-times-company-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/new-york-times-company-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/new-york-times-company/json-ld/new-york-times-company-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/new-york-times-company-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/new-york-times-company/plans/new-york-times-company-plans-pricing.yml
  title: ''
  type: PlansPricing
  url: plans/new-york-times-company-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/new-york-times-company/rate-limits/new-york-times-company-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/new-york-times-company-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/new-york-times-company/finops/new-york-times-company-finops.yml
  title: ''
  type: FinOps
  url: finops/new-york-times-company-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.nytimes.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://nytimes.com
- group: commercial
  href: https://artifacts.apis.io/new-york-times-company/terms/new-york-times-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/new-york-times-company-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/new-york-times-company/eligibility/new-york-times-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/new-york-times-company-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/new-york-times-company/ai-preferences/new-york-times-company-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/new-york-times-company-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/new-york-times-company/data-license/new-york-times-company-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/new-york-times-company-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages render via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://developer.nytimes.com/
  reason: js-rendered-docs
  state: unreadable
created: 2010-03-12 00:00:00+00:00
description: 'The New York Times Company (NYSE: NYT) is the publisher of The New York Times and operator of a portfolio of news, product-review, sports, cooking, and games products including The Athletic, Wirecutter, Wordle, NYT Cooking, and NYT Games. The company also runs a public developer program at developer.nytimes.com that exposes a family of read-only REST APIs over its newsroom content: article search, top stories, most popular, archive going back to 1851, best-seller and book-review lists, movie reviews, the Times Newswire firehose, the controlled vocabulary that powers Times Topics (TimesTags), the Semantic API, and a Geographic API that pairs Times geo-tagged content with the GeoNames database. All APIs share api.nytimes.com as the host, use a query-string api-key for authentication, and respond as JSON.'
examples:
- key_count: 2
  name: Archive Month Example
  slug: archive-month-example
- key_count: 3
  name: Article Search Example
  slug: article-search-example
- key_count: 5
  name: Books Best Sellers List Example
  slug: books-best-sellers-list-example
- key_count: 3
  name: Community Comments Example
  slug: community-comments-example
- key_count: 1
  name: Geo Query Example
  slug: geo-query-example
- key_count: 4
  name: Most Popular Emailed Example
  slug: most-popular-emailed-example
- key_count: 5
  name: Movie Reviews Search Example
  slug: movie-reviews-search-example
- key_count: 4
  name: Semantic Concept Example
  slug: semantic-concept-example
- key_count: 4
  name: Timeswire Content Example
  slug: timeswire-content-example
- key_count: 6
  name: Top Stories Home Example
  slug: top-stories-home-example
finops:
- has_sources: false
  method: generated
  name: The New York Times Company Finops
  primary_unit: ''
  service_category: ''
  slug: new-york-times-company-finops
  template: true
image: https://avatars.githubusercontent.com/u/221409?v=4
json_schemas:
- name: NYT Article
  property_count: 21
  slug: article
- name: NYT Best-Seller Book
  property_count: 14
  slug: best-seller-book
- name: NYT Concept
  property_count: 10
  slug: concept
- name: NYT Media
  property_count: 9
  slug: media
- name: NYT Movie Review
  property_count: 11
  slug: movie-review
- name: NYT Tag
  property_count: 2
  slug: tag
json_structures:
- name: Article Structure
  property_count: 14
  slug: article-structure
- name: Concept Structure
  property_count: 8
  slug: concept-structure
- name: Media Structure
  property_count: 8
  slug: media-structure
jsonld:
- class_count: 33
  name: New York Times Company Context
  property_count: 15
  slug: new-york-times-company-context
layout: provider
modified: '2026-05-23'
name: The New York Times Company
nav: Providers
network: true
overview: 'The New York Times Company publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Archive API, Content API, Content.json API, and 12 more. Tagged areas include News, Media, Publishing, Newspapers, and Articles.


  The The New York Times Company catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  The New York Times Company''s developer surface includes documentation, authentication, signup flow, FAQ, engineering blog, GitHub presence, and 42 more developer resources.'
plans:
- name: The New York Times Company Plans Pricing
  plan_count: 1
  slug: new-york-times-company-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: The New York Times Company Rate Limits
  slug: new-york-times-company-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The New York Times Company — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: new-york-times-company-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: The New York Times Company API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 6
  slug: new-york-times-company-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: The New York Times Company — new york times rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 4
  slug: new-york-times-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 40.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.06
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.0
    catalog_earned_first_party: 0.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 68.3
    developer_ergonomics: 14.0
    discoverability: 89.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 86.7
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/new-york-times-company/new-york-times-company-2026-06-20T190234.png
security:
- kind: authentication
  name: The New York Times Company Authentication
  slug: new-york-times-company-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The New York Times Company Domain Security
  slug: new-york-times-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The New York Times Company Vulnerability Disclosure
  slug: new-york-times-company-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: new-york-times-company
tags:
- News
- Media
- Publishing
- Newspapers
- Articles
- Books
- Movies
- Sports
- Games
- Cooking
- Reviews
- Search
- Semantic
- Tagging
- Controlled Vocabulary
- Geographic
- Archives
- Journalism
website: https://nytimes.com
---
