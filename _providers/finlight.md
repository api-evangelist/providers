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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Finlight Agentic Access
  operation_count: 3
  slug: finlight-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.finlight.me
  baseurl_source: declared
  description: Financial news articles with sentiment analysis and entity extraction
  name: Finlight Articles API
  slug: finlight-articles-api
- baseURL: https://api.finlight.me
  baseurl_source: declared
  description: Available news sources and their configuration
  name: Finlight Sources API
  slug: finlight-sources-api
artifact_total: 22
collections:
- collection_type: open
  name: Finlight Financial News Articles API
  slug: open-finlight-articles-api
- collection_type: open
  name: Finlight Financial News Articles Sources API
  slug: open-finlight-sources-api
common:
- group: commercial
  href: https://artifacts.apis.io/finlight/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/finlight/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finlight/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.finlight.me/
- group: agent
  href: https://artifacts.apis.io/finlight/agentic-access/finlight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finlight-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/finlight/security/finlight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finlight-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/finlight/authentication/finlight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finlight-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finlight.me/v2/
- group: commercial
  title: ''
  type: Pricing
  url: https://finlight.me/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.finlight.me
- group: company
  title: ''
  type: About
  url: https://finlight.me/about
- group: company
  title: ''
  type: x-twitter
  url: https://twitter.com/finlight_me
- group: operate
  title: ''
  type: x-discord
  url: https://discord.gg/XUs9JYZd24
- group: build
  title: ''
  type: x-npm
  url: https://www.npmjs.com/package/finlight-client
- group: other
  title: ''
  type: x-pypi
  url: https://pypi.org/project/finlight-client/
- group: operate
  title: ''
  type: Contact
  url: mailto:info@finlight.me
- group: company
  title: ''
  type: Blog
  url: https://finlight.me/blog/feed.xml
created: '2026-06-13'
description: Finlight is a real-time financial news API that aggregates market-moving news, earnings reports, analyst upgrades, and corporate announcements for equities, currencies, and commodities. The platform delivers AI-driven sentiment analysis, entity extraction, and sub-second latency streaming for developers and enterprises building financial applications.
examples:
- key_count: 2
  name: Get Article By Link Response
  slug: get-article-by-link-response
- key_count: 2
  name: List Sources Response
  slug: list-sources-response
- key_count: 2
  name: Search Articles Request
  slug: search-articles-request
- key_count: 2
  name: Search Articles Response
  slug: search-articles-response
- key_count: 3
  name: Webhook Payload
  slug: webhook-payload
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://finlight.me/favicon.ico
json_schemas:
- name: ArticleCategory
  property_count: 0
  slug: article-category
- name: Article
  property_count: 16
  slug: article
- name: Company
  property_count: 13
  slug: company
- name: Listing
  property_count: 3
  slug: listing
- name: Source
  property_count: 3
  slug: source
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.finlight.me over HTTP.
  name: Finlight MCP Server
  slug: finlight
modified: '2026-06-13'
name: Finlight
nav: Providers
network: true
overview: 'Finlight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Articles API and Sources API. Tagged areas include Financial News, Sentiment Analysis, Market Data, Stocks, and Currency.


  The Finlight catalog on APIs.io includes 1 Spectral governance ruleset.


  Finlight''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 5
  slug: plans
random_paper: 13
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Finlight — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: finlight-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.6
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.3
    catalog_earned_first_party: 0.0
    catalog_gap: 71.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 61.7
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finlight/finlight-2026-06-20T181218.png
security:
- kind: authentication
  name: Finlight Authentication
  slug: finlight-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Finlight Domain Security
  slug: finlight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: finlight
tags:
- Financial News
- Sentiment Analysis
- Market Data
- Stocks
- Currency
- Commodities
- Real-Time
- Webhook
- WebSocket
website: https://www.finlight.me/
---
