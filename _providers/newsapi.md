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
    pagination_ratio: na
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
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NewsAPI Agentic Access
  operation_count: 3
  slug: newsapi-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://newsapi.org/v2
  baseurl_source: declared
  description: Search all articles from all sources
  name: NewsAPI Everything API
  phrasing_intents:
  - id: getEverything
    intent: Search all news articles
    question: How do I find every news article about a topic?
  phrasing_ops: 1
  slug: newsapi-everything-api
- baseURL: https://newsapi.org/v2
  baseurl_source: declared
  description: Get available news sources
  name: NewsAPI Sources API
  phrasing_intents:
  - id: getSources
    intent: List news sources
    question: Which news publishers cover a given category?
  phrasing_ops: 1
  slug: newsapi-sources-api
- baseURL: https://newsapi.org/v2
  baseurl_source: declared
  description: Get live top and breaking headlines
  name: NewsAPI Top Headlines API
  phrasing_intents:
  - id: getTopHeadlines
    intent: Get top headlines for a country or category
    question: What are the top headlines in a given country right now?
  phrasing_ops: 1
  slug: newsapi-top-headlines-api
artifact_total: 21
collections:
- collection_type: open
  name: News Everything API
  slug: open-newsapi-everything-api
- collection_type: open
  name: News Everything Sources API
  slug: open-newsapi-sources-api
- collection_type: open
  name: News Everything Top Headlines API
  slug: open-newsapi-top-headlines-api
common:
- group: other
  href: https://artifacts.apis.io/newsapi/capabilities/newsapi-capability-edges.yml
  title: NewsAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/newsapi-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/newsapi/rules/newsapi-rules.yml
  title: ''
  type: Spectral
  url: rules/newsapi-rules.yml
- group: design
  href: https://artifacts.apis.io/newsapi/rules/newsapi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/newsapi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/newsapi/json-ld/newsapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/newsapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/newsapi/vocabulary/newsapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/newsapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/newsapi/data-model/newsapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/newsapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/newsapi/errors/newsapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newsapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/newsapi/conformance/newsapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newsapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/newsapi/overlays/newsapi-everything-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/newsapi-everything-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/newsapi/hosts/newsapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newsapi-hosts.yml
- group: build
  href: https://artifacts.apis.io/newsapi/integrations/newsapi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/newsapi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/newsapi/vendors/newsapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newsapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/newsapi/packages/newsapi-packages.yml
  title: ''
  type: SDKs
  url: packages/newsapi-packages.yml
- group: build
  href: https://artifacts.apis.io/newsapi/packages/newsapi-packages.yml
  title: ''
  type: Packages
  url: packages/newsapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newsapi.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newsapi.org/privacy
- group: start
  title: ''
  type: Login
  url: https://newsapi.org/login
- group: start
  title: ''
  type: GettingStarted
  url: https://newsapi.org/docs/get-started
- group: agent
  href: https://artifacts.apis.io/newsapi/agentic-access/newsapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/newsapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/newsapi/security/newsapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/newsapi/authentication/newsapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newsapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://newsapi.org/
- group: docs
  title: ''
  type: Documentation
  url: https://newsapi.org/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/News-API-gh
- group: company
  title: ''
  type: Blog
  url: https://newsapi.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://newsapi.org/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/newsapi
- group: commercial
  href: https://artifacts.apis.io/newsapi/plans/newsapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newsapi-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/newsapi/finops/newsapi-finops.yml
  title: ''
  type: FinOps
  url: finops/newsapi-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://newsapi.org/docs/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-12'
description: NewsAPI is a simple, easy-to-use REST API that returns JSON metadata for news articles and breaking headlines published by over 80,000 worldwide sources and blogs. The API supports full-text keyword search across hundreds of millions of articles, filtering by source domain, language, date range, and sorting by relevance or publication date. A dedicated top-headlines endpoint delivers live breaking news by country and category — covering business, entertainment, general, health, science, sports, and technology. Developers authenticate via an API key passed as a query parameter or HTTP header, and all responses are returned as standard JSON.
examples:
- key_count: 2
  name: NewsAPI Everything Example
  slug: newsapi-everything-example
- key_count: 2
  name: NewsAPI Sources Example
  slug: newsapi-sources-example
- key_count: 2
  name: NewsAPI Top Headlines Example
  slug: newsapi-top-headlines-example
finops:
- has_sources: false
  method: generated
  name: NewsAPI Finops
  primary_unit: ''
  service_category: News Data API
  slug: newsapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newsapi.png
json_schemas:
- name: Article
  property_count: 8
  slug: newsapi-article
- name: ErrorResponse
  property_count: 3
  slug: newsapi-error
- name: NewsSource
  property_count: 7
  slug: newsapi-source
jsonld:
- class_count: 2
  name: Newsapi Context
  property_count: 29
  slug: newsapi-context
layout: provider
modified: '2026-06-12'
name: NewsAPI
nav: Providers
network: true
overview: 'NewsAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Everything API, Sources API, and Top Headlines API. Tagged areas include News, Headlines, Articles, Search, and Media.


  The NewsAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  NewsAPI''s developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: NewsAPI Plans Pricing
  plan_count: 4
  slug: newsapi-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: NewsAPI Rate Limits
  slug: newsapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NewsAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: newsapi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: NewsAPI API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: newsapi-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 44.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.47
  coverage:
    artifact_dirs: 31
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 67.9
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 45.5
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
screenshot: https://apis.io/screenshots/newsapi/newsapi-2026-06-20T190246.png
security:
- kind: authentication
  name: NewsAPI Authentication
  slug: newsapi-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: NewsAPI Domain Security
  slug: newsapi-domain-security
  summary_line: TLSv1.3
slug: newsapi
tags:
- News
- Headlines
- Articles
- Search
- Media
- Content
- REST
- JSON
website: https://newsapi.org/
---
