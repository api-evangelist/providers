---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: Wove Agentic Access
  operation_count: 85
  slug: wove-agentic-access
  summary_line: 85 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: OAuth 2.0 authentication endpoints
  name: Wove Authentication API
  slug: wove-authentication-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Document management within shipments
  name: Wove Documents API
  slug: wove-documents-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Query Bank management - add/remove sources from your rate query pool
  name: Wove Query Bank API
  slug: wove-query-bank-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Query freight rates from your Query Bank
  name: Wove Rates API
  slug: wove-rates-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Shipment management operations
  name: Wove Shipments API
  slug: wove-shipments-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Rate sheet source management - upload, process, and query status
  name: Wove Sources API
  slug: wove-sources-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Duty and tariff rate lookup by HS code with customer-specific overrides
  name: Wove Tariffs API
  slug: wove-tariffs-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Test endpoints for API validation
  name: Wove Testing API
  slug: wove-testing-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: TMS organization management - CRUD and bulk JSONL import
  name: Wove TMS Organizations API
  slug: wove-tms-organizations-api
- baseURL: https://api.wove.com
  baseurl_source: spec
  description: Webhook management for async notifications
  name: Wove Webhooks API
  slug: wove-webhooks-api
artifact_total: 28
collections:
- collection_type: open
  name: Wove External Authentication API
  slug: open-wove-authentication-api
- collection_type: open
  name: Wove External Authentication Documents API
  slug: open-wove-documents-api
- collection_type: open
  name: Wove External Authentication Query Bank API
  slug: open-wove-query-bank-api
- collection_type: open
  name: Wove External Authentication Rates API
  slug: open-wove-rates-api
- collection_type: open
  name: Wove External Authentication Shipments API
  slug: open-wove-shipments-api
- collection_type: open
  name: Wove External Authentication Sources API
  slug: open-wove-sources-api
- collection_type: open
  name: Wove External Authentication Tariffs API
  slug: open-wove-tariffs-api
- collection_type: open
  name: Wove External Authentication Testing API
  slug: open-wove-testing-api
- collection_type: open
  name: Wove External Authentication TMS Organizations API
  slug: open-wove-tms-organizations-api
- collection_type: open
  name: Wove External Authentication Webhooks API
  slug: open-wove-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/wove/rate-limits/wove-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wove-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://wove.com/blog
- group: other
  href: https://artifacts.apis.io/wove/capabilities/wove-capability-edges.yml
  title: Wove Business Capability Map
  type: CapabilityMap
  url: capabilities/wove-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wove/agentic-access/wove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wove-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wove/security/wove-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wove-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wove/security/wove-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wove-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wove/security/wove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wove-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wove/authentication/wove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wove-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wove.com
created: '2026-07-17'
description: Wove is a company surfaced as a portfolio company of 500-global and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wove.png
layout: provider
modified: '2026-10-06'
name: Wove
nav: Providers
network: true
overview: 'Wove publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Documents API, Query Bank API, and 7 more. Tagged areas include Company.


  The Wove catalog on APIs.io includes 1 Spectral governance ruleset.


  Wove''s developer surface includes engineering blog, authentication, and 7 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 2
  name: Wove Rate Limits
  slug: wove-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Wove API Rules
  rule_count: 73
  severity_counts:
    error: 59
    hint: 0
    info: 4
    warn: 10
  slug: wove-rules
scopes:
- name: Wove Scopes
  scope_count: 9
  slug: wove-scopes
  summary_line: 9 scopes · clientCredentials
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 29
    catalog_earned: 29.5
    catalog_earned_first_party: 8.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 62.2
    developer_ergonomics: 14.0
    discoverability: 37.5
    operational_transparency: 28.6
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wove/wove-2026-09-02T171001.png
security:
- kind: authentication
  name: Wove Authentication
  slug: wove-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wove Domain Security
  slug: wove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wove Vulnerability Disclosure
  slug: wove-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Wove Trust Center
  slug: wove-trust-center
  summary_line: SOC 2
slug: wove
tags:
- Company
website: https://wove.com
---
