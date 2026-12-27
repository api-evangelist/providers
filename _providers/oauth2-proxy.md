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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Oauth2-Proxy Agentic Access
  operation_count: 12
  slug: oauth2-proxy-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: oauth2-proxy is an open-source reverse proxy that provides authentication with Google, Azure, OpenID Connect, and many more identity providers.
  name: Oauth2-Proxy
  slug: oauth2-proxy
- baseURL: http://localhost:4180
  baseurl_source: spec
  description: The Metrics API from Oauth2-Proxy — 1 operation(s) for metrics.
  name: Oauth2-Proxy Metrics API
  slug: oauth2-proxy-metrics-api
- baseURL: http://localhost:4180
  baseurl_source: spec
  description: The OAuth2 Proxy Endpoints API from Oauth2-Proxy — 1 operation(s) for oauth2 proxy endpoints.
  name: Oauth2-Proxy OAuth2 Proxy Endpoints API
  slug: oauth2-proxy-oauth2-proxy-endpoints-api
- baseURL: http://localhost:4180
  baseurl_source: spec
  description: The Ping API from Oauth2-Proxy — 1 operation(s) for ping.
  name: Oauth2-Proxy Ping API
  slug: oauth2-proxy-ping-api
- baseURL: http://localhost:4180
  baseurl_source: spec
  description: The Ready API from Oauth2-Proxy — 1 operation(s) for ready.
  name: Oauth2-Proxy Ready API
  slug: oauth2-proxy-ready-api
- baseURL: http://localhost:4180
  baseurl_source: spec
  description: The Robots.txt API from Oauth2-Proxy — 1 operation(s) for robots.txt.
  name: Oauth2-Proxy Robots.txt API
  slug: oauth2-proxy-robots-txt-api
- baseURL: http://localhost:4180
  baseurl_source: spec
  description: The Oauth2 API from Oauth2-Proxy — 7 operation(s) for oauth2.
  name: Oauth2-Proxy Oauth2 API
  slug: oauth2-proxy-oauth2-api
artifact_total: 20
collections:
- collection_type: open
  name: OAuth2 Proxy Endpoints Metrics API
  slug: open-oauth2-proxy-metrics-api
- collection_type: open
  name: Proxy Endpoints Metrics Oauth2 API
  slug: open-oauth2-proxy-oauth2-api
- collection_type: open
  name: Metrics OAuth2 Proxy Endpoints API
  slug: open-oauth2-proxy-oauth2-proxy-endpoints-api
- collection_type: open
  name: OAuth2 Proxy Endpoints Metrics Ping API
  slug: open-oauth2-proxy-ping-api
- collection_type: open
  name: OAuth2 Proxy Endpoints Metrics Ready API
  slug: open-oauth2-proxy-ready-api
- collection_type: open
  name: OAuth2 Proxy Endpoints Metrics Robots.txt API
  slug: open-oauth2-proxy-robots-txt-api
- collection_type: open
  name: OAuth2 Proxy Endpoints
  slug: open-oauth2-proxy
common:
- group: commercial
  href: https://artifacts.apis.io/oauth2-proxy/plans/oauth2-proxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oauth2-proxy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oauth2-proxy/rate-limits/oauth2-proxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oauth2-proxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oauth2-proxy/finops/oauth2-proxy-finops.yml
  title: ''
  type: FinOps
  url: finops/oauth2-proxy-finops.yml
- group: other
  href: https://artifacts.apis.io/oauth2-proxy/capabilities/oauth2-proxy-capability-edges.yml
  title: Oauth2-Proxy Business Capability Map
  type: CapabilityMap
  url: capabilities/oauth2-proxy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oauth2-proxy/agentic-access/oauth2-proxy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oauth2-proxy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oauth2-proxy/authentication/oauth2-proxy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oauth2-proxy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://oauth2-proxy.github.io/oauth2-proxy/
- group: docs
  title: ''
  type: Documentation
  url: https://oauth2-proxy.github.io/oauth2-proxy/configuration/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oauth2-proxy/oauth2-proxy
created: '2026-03-27'
description: oauth2-proxy is an open-source reverse proxy that provides authentication with Google, Azure, OpenID Connect, and many more identity providers.
finops:
- has_sources: false
  method: generated
  name: Oauth2-Proxy Finops
  primary_unit: request
  service_category: API
  slug: oauth2-proxy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oauth2-proxy.png
layout: provider
modified: '2026-03-27'
name: Oauth2-Proxy
nav: Providers
network: true
overview: 'Oauth2-Proxy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Metrics API, OAuth2 Proxy Endpoints API, Ping API, and 4 more. Tagged areas include Authentication Proxy and Proxy.


  The Oauth2-Proxy catalog on APIs.io includes 1 Spectral governance ruleset.


  Oauth2-Proxy''s developer surface includes authentication, documentation, and 7 more developer resources.'
plans:
- name: Oauth2-Proxy Plans Pricing
  plan_count: 3
  slug: oauth2-proxy-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Oauth2-Proxy Rate Limits
  slug: oauth2-proxy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Oauth2-Proxy API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: oauth2-proxy-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 25.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.5
    catalog_earned_first_party: 0.0
    catalog_gap: 82.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 43.1
    developer_ergonomics: 32.6
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 24.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/oauth2-proxy/oauth2-proxy-2026-06-20T190551.png
security:
- kind: authentication
  name: Oauth2-Proxy Authentication
  slug: oauth2-proxy-authentication
  summary_line: apiKey · 1 scheme
slug: oauth2-proxy
tags:
- Authentication Proxy
- Proxy
website: https://oauth2-proxy.github.io/oauth2-proxy/
---
