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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MarketAux Agentic Access
  operation_count: 10
  slug: marketaux-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.marketaux.com/v1
  baseurl_source: declared
  description: Entity statistics, trending entities, entity search, and entity metadata.
  name: MarketAux Entities API
  slug: marketaux-entities-api
- baseURL: https://api.marketaux.com/v1
  baseurl_source: declared
  description: Financial and market news feeds, similar-article lookup, and article retrieval by UUID.
  name: MarketAux News API
  slug: marketaux-news-api
- baseURL: https://api.marketaux.com/v1
  baseurl_source: declared
  description: News source metadata usable in news feed filters.
  name: MarketAux Sources API
  slug: marketaux-sources-api
artifact_total: 25
collections:
- collection_type: open
  name: Marketaux API
  slug: open-marketaux
common:
- group: agent
  href: https://artifacts.apis.io/marketaux/agentic-access/marketaux-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketaux-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/marketaux/finops/marketaux-finops.yml
  title: ''
  type: FinOps
  url: finops/marketaux-finops.yml
- group: commercial
  href: https://artifacts.apis.io/marketaux/plans/marketaux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketaux-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketaux/rules/marketaux-rules.yml
  title: ''
  type: Spectral
  url: rules/marketaux-rules.yml
- group: design
  href: https://artifacts.apis.io/marketaux/json-ld/marketaux-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketaux-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketaux/vocabulary/marketaux-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketaux-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/marketaux/hosts/marketaux-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketaux-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketaux/vendors/marketaux-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketaux-vendors.yml
- group: other
  href: https://artifacts.apis.io/marketaux/overlays/marketaux-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketaux-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/marketaux/mcp/marketaux-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/marketaux-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.marketaux.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.marketaux.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.marketaux.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.marketaux.com/documentation#introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketaux.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.marketaux.com/register
- group: start
  title: ''
  type: Login
  url: https://www.marketaux.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.marketaux.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.marketaux.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marketaux.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marketaux.com/privacy
- group: auth
  href: https://artifacts.apis.io/marketaux/authentication/marketaux-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketaux-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/marketaux/plans/marketaux-plans.yml
  title: ''
  type: Plans
  url: plans/marketaux-plans.yml
- group: operate
  href: https://artifacts.apis.io/marketaux/rate-limits/marketaux-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketaux-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/marketaux/errors/marketaux-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketaux-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketaux/conventions/marketaux-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketaux-conventions.yml
- group: design
  href: https://artifacts.apis.io/marketaux/lifecycle/marketaux-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marketaux-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marketaux/conformance/marketaux-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketaux-conformance.yml
- group: design
  href: https://artifacts.apis.io/marketaux/data-model/marketaux-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketaux-data-model.yml
- group: build
  href: https://artifacts.apis.io/marketaux/examples/marketaux-examples.yml
  title: ''
  type: Examples
  url: examples/marketaux-examples.yml
- group: agent
  href: https://artifacts.apis.io/marketaux/well-known/marketaux-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketaux-well-known.yml
- group: agent
  href: https://artifacts.apis.io/marketaux/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/marketaux/security/marketaux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketaux-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/marketaux/terms/marketaux-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marketaux-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marketaux/privacy/marketaux-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marketaux-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marketaux/eligibility/marketaux-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marketaux-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/marketaux/ai-preferences/marketaux-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/marketaux-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/marketaux/data-license/marketaux-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marketaux-data-license.yml
created: '2026-05-28'
description: Marketaux is a global financial and stock market news API that pairs every article with entity recognition and sentiment analysis. It aggregates 5,000+ news sources in 30+ languages, tracking 200,000+ entities — equities, indices, ETFs, mutual funds, currencies, and cryptocurrencies — across 80+ markets. Beyond filtered news feeds, it provides entity statistics time series, aggregations, and trending-entity endpoints for identifying the best and worst performing entities in the news, with a free self-serve tier.
finops:
- has_sources: true
  method: derived
  name: MarketAux Finops
  primary_unit: subscription
  service_category: ''
  slug: marketaux-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marketaux.png
json_schemas:
- name: AggregationMeta
  property_count: 2
  slug: marketaux-aggregation-meta
- name: EntityAggregation
  property_count: 3
  slug: marketaux-entity-aggregation
- name: EntitySearchResult
  property_count: 7
  slug: marketaux-entity-search-result
- name: EntityStatsBucket
  property_count: 2
  slug: marketaux-entity-stats-bucket
- name: NewsArticle
  property_count: 13
  slug: marketaux-news-article
- name: NewsSource
  property_count: 3
  slug: marketaux-news-source
- name: PaginationMeta
  property_count: 4
  slug: marketaux-pagination-meta
- name: TrendingEntity
  property_count: 4
  slug: marketaux-trending-entity
jsonld:
- class_count: 10
  name: Marketaux Context
  property_count: 38
  slug: marketaux-context
layout: provider
modified: '2026-07-22'
name: MarketAux
nav: Providers
network: true
overview: 'MarketAux publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Entities API, News API, and Sources API. Tagged areas include News, Financial News, Stock Market, Sentiment Analysis, and Market Data.


  The MarketAux catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketAux''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, FAQ, and 32 more developer resources.'
plans:
- name: MarketAux Plans Pricing
  plan_count: 5
  slug: marketaux-plans-pricing
- name: MarketAux Plans
  plan_count: 10
  slug: marketaux-plans
- name: MarketAux Price Estimates
  plan_count: 0
  slug: marketaux-price-estimates
random_paper: 18
rate_limits:
- limit_count: 6
  name: MarketAux Rate Limits
  slug: marketaux-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: MarketAux API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: marketaux-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.6
      score: 23.2
      weight: 0.15
    base: 47.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.74
  coverage:
    artifact_dirs: 41
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 34.4
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/marketaux/marketaux-2026-06-20T184952.png
security:
- kind: authentication
  name: MarketAux Authentication
  slug: marketaux-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MarketAux Domain Security
  slug: marketaux-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 3
skills:
- name: build-an-entity-filtered-market-news-feed
  slug: marketaux-build-entity-news-feed
  url: https://artifacts.apis.io/marketaux/skills/marketaux-build-entity-news-feed.md
- name: find-trending-entities-in-the-news
  slug: marketaux-find-trending-entities
  url: https://artifacts.apis.io/marketaux/skills/marketaux-find-trending-entities.md
- name: monitor-entity-sentiment-over-time
  slug: marketaux-monitor-entity-sentiment
  url: https://artifacts.apis.io/marketaux/skills/marketaux-monitor-entity-sentiment.md
slug: marketaux
tags:
- News
- Financial News
- Stock Market
- Sentiment Analysis
- Market Data
- Entity Recognition
- Public APIs
website: https://www.marketaux.com/
---
