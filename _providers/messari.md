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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Messari Agentic Access
  operation_count: 42
  slug: messari-agentic-access
  summary_line: 42 operations · 5 acting
api_count: 1
apis:
- description: Comprehensive REST API exposing /v1, /v2 endpoints for asset metrics (price, market cap, ROI, mining stats, supply, developer activity, ROI), markets, news, Token Unlocks, screener, and curated intel.
  name: Messari REST API
  slug: rest-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The AI API from Messari — 4 operation(s) for ai.
  name: Messari AI API
  slug: messari-ai-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Assets API from Messari — 7 operation(s) for assets.
  name: Messari Assets API
  slug: messari-assets-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Datasets API from Messari — 2 operation(s) for datasets.
  name: Messari Datasets API
  slug: messari-datasets-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Exchanges API from Messari — 2 operation(s) for exchanges.
  name: Messari Exchanges API
  slug: messari-exchanges-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Markets API from Messari — 4 operation(s) for markets.
  name: Messari Markets API
  slug: messari-markets-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Monitoring API from Messari — 3 operation(s) for monitoring.
  name: Messari Monitoring API
  slug: messari-monitoring-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Networks API from Messari — 3 operation(s) for networks.
  name: Messari Networks API
  slug: messari-networks-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The News API from Messari — 5 operation(s) for news.
  name: Messari News API
  slug: messari-news-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Protocols API from Messari — 5 operation(s) for protocols.
  name: Messari Protocols API
  slug: messari-protocols-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Research API from Messari — 3 operation(s) for research.
  name: Messari Research API
  slug: messari-research-api
- baseURL: https://data.messari.io/api
  baseurl_source: declared
  description: The Token Unlocks API from Messari — 2 operation(s) for token unlocks.
  name: Messari Token Unlocks API
  slug: messari-token-unlocks-api
artifact_total: 32
collections:
- collection_type: open
  name: Messari AI API
  slug: open-messari-ai-api
- collection_type: open
  name: Messari AI Assets API
  slug: open-messari-assets-api
- collection_type: open
  name: Messari AI Datasets API
  slug: open-messari-datasets-api
- collection_type: open
  name: Messari AI Exchanges API
  slug: open-messari-exchanges-api
- collection_type: open
  name: Messari AI Markets API
  slug: open-messari-markets-api
- collection_type: open
  name: Messari AI Monitoring API
  slug: open-messari-monitoring-api
- collection_type: open
  name: Messari AI Networks API
  slug: open-messari-networks-api
- collection_type: open
  name: Messari AI News API
  slug: open-messari-news-api
- collection_type: open
  name: Messari AI Protocols API
  slug: open-messari-protocols-api
- collection_type: open
  name: Messari AI Research API
  slug: open-messari-research-api
- collection_type: open
  name: Messari AI Token Unlocks API
  slug: open-messari-token-unlocks-api
- collection_type: open
  name: Messari API
  slug: open-messari
common:
- group: company
  title: ''
  type: Website
  url: https://messari.io
- group: agent
  href: https://artifacts.apis.io/messari/agentic-access/messari-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/messari-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/messari/security/messari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/messari-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/messari/authentication/messari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/messari-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/messari
- group: start
  title: ''
  type: Portal
  url: https://messari.io/
- group: docs
  title: ''
  type: Documentation
  url: https://messari.io/api/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://messari.io/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/messari
- group: commercial
  href: https://artifacts.apis.io/messari/plans/messari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/messari-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/messari/rate-limits/messari-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/messari-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/messari/finops/messari-finops.yml
  title: ''
  type: FinOps
  url: finops/messari-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/messari/skills
created: '2026-05-08'
description: Messari provides crypto research, analytics, fundamentals, intelligence, and asset profiles through a REST API at data.messari.io. Endpoints cover assets metrics, market data, news, Token Unlocks, screener, governance, treasuries, and AI-powered Messari Copilot. Authentication is via the x-messari-api-key header.
finops:
- has_sources: true
  method: generated
  name: Messari Finops
  primary_unit: ''
  service_category: Crypto Research
  slug: messari-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/messari.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.messari.io over HTTP.
  name: Messari MCP Server
  slug: messari
modified: '2026-09-16'
name: Messari
nav: Providers
network: true
overview: 'Messari publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including AI API, Assets API, Datasets API, and 9 more. Tagged areas include Web3, Cryptocurrency, Research, Analytics, and Asset Data.


  The Messari catalog on APIs.io includes 1 Spectral governance ruleset.


  Messari''s developer surface includes authentication, developer portal, documentation, pricing, GitHub presence, and 8 more developer resources.'
plans:
- name: Messari Plans Pricing
  plan_count: 3
  slug: messari-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: Messari Rate Limits
  slug: messari-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Messari API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: messari-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/messari/messari-2026-08-07T172637.png
security:
- kind: authentication
  name: Messari Authentication
  slug: messari-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Messari Domain Security
  slug: messari-domain-security
  summary_line: TLSv1.3 · DMARC
slug: messari
tags:
- Web3
- Cryptocurrency
- Research
- Analytics
- Asset Data
- Fundamentals
- News
- Token Unlocks
website: https://messari.io
---
