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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The News API Agentic Access
  operation_count: 6
  slug: the-news-api-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.thenewsapi.com/v1
  baseurl_source: declared
  description: Full historical and live article database search.
  name: The News API All News API
  slug: the-news-api-all-news-api
- baseURL: https://api.thenewsapi.com/v1
  baseurl_source: declared
  description: Retrieve specific articles by UUID.
  name: The News API Articles API
  slug: the-news-api-articles-api
- baseURL: https://api.thenewsapi.com/v1
  baseurl_source: declared
  description: Latest headlines organized by category.
  name: The News API Headlines API
  slug: the-news-api-headlines-api
- baseURL: https://api.thenewsapi.com/v1
  baseurl_source: declared
  description: Articles similar to a given article.
  name: The News API Similar News API
  slug: the-news-api-similar-news-api
- baseURL: https://api.thenewsapi.com/v1
  baseurl_source: declared
  description: Available news sources and their metadata.
  name: The News API Sources API
  slug: the-news-api-sources-api
- baseURL: https://api.thenewsapi.com/v1
  baseurl_source: declared
  description: Top stories filtered by keyword, category, and date.
  name: The News API Top Stories API
  slug: the-news-api-top-stories-api
artifact_total: 25
collections:
- collection_type: open
  name: The News All News API
  slug: open-the-news-api-all-news-api
- collection_type: open
  name: The News All News Articles API
  slug: open-the-news-api-articles-api
- collection_type: open
  name: The News All News Headlines API
  slug: open-the-news-api-headlines-api
- collection_type: open
  name: The News All News Similar News API
  slug: open-the-news-api-similar-news-api
- collection_type: open
  name: The News All News Sources API
  slug: open-the-news-api-sources-api
- collection_type: open
  name: The News All News Top Stories API
  slug: open-the-news-api-top-stories-api
- collection_type: open
  name: The News API
  slug: open-the-news-api
common:
- group: other
  href: https://artifacts.apis.io/the-news-api/capabilities/the-news-api-capability-edges.yml
  title: The News API Business Capability Map
  type: CapabilityMap
  url: capabilities/the-news-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/the-news-api/plans/the-news-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-news-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-news-api/rate-limits/the-news-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-news-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-news-api/finops/the-news-api-finops.yml
  title: ''
  type: FinOps
  url: finops/the-news-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/the-news-api/agentic-access/the-news-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-news-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-news-api/security/the-news-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-news-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/the-news-api/authentication/the-news-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-news-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.thenewsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thenewsapi.com/documentation
- group: start
  title: ''
  type: Signup
  url: https://www.thenewsapi.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thenewsapi.com/pricing
- group: design
  href: https://artifacts.apis.io/the-news-api/rules/the-news-api-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/the-news-api-rules.yml
- group: docs
  href: https://artifacts.apis.io/the-news-api/json-schema/the-news-api-article-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/the-news-api-article-schema.json
- group: design
  href: https://artifacts.apis.io/the-news-api/json-ld/the-news-api-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/the-news-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-news-api/vocabulary/the-news-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-news-api-vocabulary.yml
created: '2025-02-09'
description: The News API provides free access to search worldwide news and top stories from over 40,000 sources in 50 countries. Access live and historical news articles with advanced filtering by keyword, category, language, country, domain, and date. The API supports boolean search operators, pagination, and returns structured article data including headlines, descriptions, images, and category classifications.
examples:
- key_count: 2
  name: The News API Top Stories Example
  slug: the-news-api-top-stories-example
finops:
- has_sources: false
  method: generated
  name: The News API Finops
  primary_unit: request
  service_category: API
  slug: the-news-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-news-api.png
json_schemas:
- name: The News API Article
  property_count: 14
  slug: the-news-api-article
json_structures:
- name: The News API Article Structure
  property_count: 0
  slug: the-news-api-article-structure
jsonld:
- class_count: 20
  name: The News Api Context
  property_count: 3
  slug: the-news-api-context
layout: provider
modified: '2026-05-19'
name: The News API
nav: Providers
network: true
overview: 'The News API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including All News API, Articles API, Headlines API, and 3 more. Tagged areas include Articles, Headlines, News, Media, and Search.


  The The News API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The News API''s developer surface includes authentication, documentation, signup flow, pricing, and 11 more developer resources.'
plans:
- name: The News API Plans Pricing
  plan_count: 3
  slug: the-news-api-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: The News API Rate Limits
  slug: the-news-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The News API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: the-news-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: The News API API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 2
    info: 0
    warn: 4
  slug: the-news-api-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 34.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.33
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 27.3
    contract_quality: 58.6
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/the-news-api/the-news-api-2026-06-20T195226.png
security:
- kind: authentication
  name: The News API Authentication
  slug: the-news-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The News API Domain Security
  slug: the-news-api-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: the-news-api
tags:
- Articles
- Headlines
- News
- Media
- Search
- International
website: https://www.thenewsapi.com/
---
