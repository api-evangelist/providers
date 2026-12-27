---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mediastack Agentic Access
  operation_count: 2
  slug: mediastack-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.mediastack.com/v1
  baseurl_source: declared
  description: Live and historical news articles from global publishers.
  name: Mediastack News API
  phrasing_intents:
  - id: searchNews
    intent: Search live news articles
    question: Can I pull today's headlines from a particular country?
  phrasing_ops: 1
  slug: mediastack-news-api
- baseURL: https://api.mediastack.com/v1
  baseurl_source: declared
  description: Discovery of supported news sources, publishers, and blogs.
  name: Mediastack Sources API
  phrasing_intents:
  - id: listSources
    intent: List news sources
    question: Which news sources cover a given country or language?
  phrasing_ops: 1
  slug: mediastack-sources-api
artifact_total: 50
collections:
- collection_type: postman
  name: Mediastack News API
  slug: postman-mediastack-news-api
- collection_type: postman
  name: Mediastack News Sources API
  slug: postman-mediastack-sources-api
- collection_type: open
  name: Mediastack News API
  slug: open-mediastack-news-api
- collection_type: open
  name: Mediastack News Sources API
  slug: open-mediastack-sources-api
- collection_type: open
  name: Mediastack News API
  slug: open-mediastack
common:
- group: design
  href: https://artifacts.apis.io/mediastack/rules/mediastack-rules.yml
  title: ''
  type: Spectral
  url: rules/mediastack-rules.yml
- group: design
  href: https://artifacts.apis.io/mediastack/rules/mediastack-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mediastack-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mediastack/data-model/mediastack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mediastack-data-model.yml
- group: design
  href: https://artifacts.apis.io/mediastack/errors/mediastack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mediastack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mediastack/conformance/mediastack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mediastack-conformance.yml
- group: other
  href: https://artifacts.apis.io/mediastack/overlays/mediastack-news-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mediastack-news-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mediastack/llms/mediastack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediastack-llms.txt
- group: other
  href: https://artifacts.apis.io/mediastack/hosts/mediastack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediastack-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediastack/vendors/mediastack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mediastack-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mediastack.com/
- group: start
  title: ''
  type: Login
  url: https://mediastack.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apilayer/
- group: other
  href: https://artifacts.apis.io/mediastack/capabilities/mediastack-capability-edges.yml
  title: Mediastack Business Capability Map
  type: CapabilityMap
  url: capabilities/mediastack-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apilayer/mediastack/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mediastack/overview
- group: agent
  href: https://artifacts.apis.io/mediastack/agentic-access/mediastack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mediastack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mediastack/security/mediastack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediastack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mediastack/authentication/mediastack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mediastack-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mediastack.com
- group: start
  title: ''
  type: Portal
  url: https://mediastack.com/dashboard
- group: start
  title: ''
  type: Signup
  url: https://mediastack.com/signup/free
- group: commercial
  title: ''
  type: Pricing
  url: https://mediastack.com/product
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mediastack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mediastack.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://mediastack.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://mediastack.com/documentation#faq
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apilayer/mediastack
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/mediastack/json-ld/mediastack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mediastack-context.jsonld
- group: design
  href: https://artifacts.apis.io/mediastack/rules/mediastack-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mediastack-rules.yml
- group: design
  href: https://artifacts.apis.io/mediastack/vocabulary/mediastack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mediastack-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/mediastack/plans/mediastack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediastack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mediastack/rate-limits/mediastack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mediastack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mediastack/finops/mediastack-finops.yml
  title: ''
  type: FinOps
  url: finops/mediastack-finops.yml
- group: commercial
  href: https://artifacts.apis.io/mediastack/terms/mediastack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mediastack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mediastack/privacy/mediastack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mediastack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mediastack/eligibility/mediastack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mediastack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mediastack/data-license/mediastack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mediastack-data-license.yml
created: '2026-05-28'
description: Mediastack is a free and paid REST API by apilayer for live, historical, and blog news articles aggregated from more than 7,500 publishers across 50+ countries and 13 languages. It exposes a /v1/news endpoint for keyword-, source-, country-, language-, category-, and date-filtered search, and a /v1/sources endpoint for browsing the underlying publisher catalog.
examples:
- key_count: 3
  name: Mediastack Historical News Example
  slug: mediastack-historical-news-example
- key_count: 2
  name: Mediastack List Sources Example
  slug: mediastack-list-sources-example
- key_count: 2
  name: Mediastack Search News Example
  slug: mediastack-search-news-example
features:
- description: Real-time aggregation of articles from 7,500+ global news publishers.
  name: Live News Data
- description: Date-bounded lookups of past articles via the date query parameter (paid plans).
  name: Historical News
- description: Articles indexed across 13 languages including English, German, Spanish, French, Chinese, and Arabic.
  name: Multi-Language Coverage
- description: Filter by 50+ country codes using ISO 3166-1 alpha-2.
  name: Multi-Country Coverage
- description: Restrict to general, business, entertainment, health, science, sports, or technology.
  name: Category Filtering
- description: Include/exclude lists of specific publishers via comma-separated IDs.
  name: Source Filtering
- description: Full-text search across article title, description, and body.
  name: Keyword Search
- description: Browse the /sources catalog by country, language, or category.
  name: Publisher Catalog
- description: Encrypted transport on Standard plan and above.
  name: HTTPS Encryption
- description: Permitted on Standard plan and above.
  name: Commercial Use License
finops:
- has_sources: true
  method: derived
  name: Mediastack Finops
  primary_unit: api calls
  service_category: ''
  slug: mediastack-finops
  template: false
image: https://mediastack.com/site_images/mediastack_logo_dark.svg
integrations:
- description: Mediastack is one of several APIs in the apilayer marketplace alongside marketstack, currencylayer, weatherstack, and ipapi.
  name: apilayer Marketplace
- description: Standard HTTPS+JSON makes it trivial to integrate with any HTTP client library.
  name: REST + JSON
- description: Manual import of the OpenAPI spec into common API clients.
  name: Postman / Insomnia
json_schemas:
- name: Error
  property_count: 2
  slug: mediastack-error
- name: NewsArticle
  property_count: 10
  slug: mediastack-news-article
- name: Pagination
  property_count: 4
  slug: mediastack-pagination
- name: Source
  property_count: 6
  slug: mediastack-source
json_structures:
- name: Mediastack News Article Structure
  property_count: 0
  slug: mediastack-news-article-structure
- name: Mediastack Source Structure
  property_count: 0
  slug: mediastack-source-structure
jsonld:
- class_count: 13
  name: Mediastack Context
  property_count: 6
  slug: mediastack-context
layout: provider
modified: '2026-05-30'
name: Mediastack
nav: Providers
network: true
overview: 'Mediastack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: News API and Sources API. Tagged areas include News, News Aggregation, Media, APILayer, and Public APIs.


  The Mediastack catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mediastack''s developer surface includes authentication, developer portal, signup flow, pricing, support, FAQ, and 32 more developer resources.'
plans:
- name: Mediastack Plans Pricing
  plan_count: 5
  slug: mediastack-plans-pricing
- name: Mediastack Price Estimates
  plan_count: 0
  slug: mediastack-price-estimates
random_paper: 6
rate_limits:
- limit_count: 8
  name: Mediastack Rate Limits
  slug: mediastack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mediastack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mediastack-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Mediastack API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: mediastack-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 59.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.97
  coverage:
    artifact_dirs: 41
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 70.9
    developer_ergonomics: 54.7
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mediastack/mediastack-2026-08-17T124139.png
security:
- kind: authentication
  name: Mediastack Authentication
  slug: mediastack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mediastack Domain Security
  slug: mediastack-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mediastack
solutions:
- description: Evaluation tier, 100 requests/month, HTTP only, no historical data, no commercial use.
  name: Free Plan
- description: $24.99/month, 10k requests, HTTPS, historical data, commercial use.
  name: Standard Plan
- description: $99.99/month, 50k requests, lower overage rate.
  name: Professional Plan
- description: $249.99/month, 250k requests, lowest published overage rate.
  name: Business Plan
- description: Custom volume, platinum support, custom solutions.
  name: Enterprise Plan
tags:
- News
- News Aggregation
- Media
- APILayer
- Public APIs
use_cases:
- description: Power consumer-facing news readers with category- and language-filtered feeds.
  name: News Aggregator Apps
- description: Track brand, executive, product, or competitor mentions across global press.
  name: Media Monitoring
- description: Stream business-tagged headlines into trading dashboards.
  name: Investor Research
- description: Sample current-events text for fine-tuning and retrieval-augmented generation.
  name: AI Training Corpora
- description: Tally publication volume and sentiment around recurring keywords.
  name: Trend Analysis
- description: Auto-generate daily digests by country, language, or topic.
  name: Newsletter Curation
website: https://mediastack.com
---
