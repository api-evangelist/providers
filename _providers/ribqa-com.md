---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: Sentinel Aleph Agentic Access
  operation_count: 43
  slug: ribqa-com-agentic-access
  summary_line: 43 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Admin panel operations
  name: Sentinel Aleph Admin API
  slug: ribqa-com-admin-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Authentication & session management
  name: Sentinel Aleph Auth API
  slug: ribqa-com-auth-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Stripe payment integration
  name: Sentinel Aleph Billing API
  slug: ribqa-com-billing-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Health & readiness probes
  name: Sentinel Aleph Health API
  slug: ribqa-com-health-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Market data endpoints
  name: Sentinel Aleph Market API
  slug: ribqa-com-market-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Machine learning metrics. /api/public/ml/* needs no token; /api/v1/ml/* needs a bearer token.
  name: Sentinel Aleph ML API
  slug: ribqa-com-ml-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: User preferences
  name: Sentinel Aleph Preferences API
  slug: ribqa-com-preferences-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Market scanner operations
  name: Sentinel Aleph Scanner API
  slug: ribqa-com-scanner-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Signal detection and management
  name: Sentinel Aleph Signals API
  slug: ribqa-com-signals-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: User strategy CRUD
  name: Sentinel Aleph Strategies API
  slug: ribqa-com-strategies-api
- baseURL: https://ribqa.com
  baseurl_source: declared
  description: Real-time SSE streaming
  name: Sentinel Aleph Stream API
  slug: ribqa-com-stream-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/ribqa-com/capabilities/ribqa-com-capability-edges.yml
  title: Sentinel Aleph Business Capability Map
  type: CapabilityMap
  url: capabilities/ribqa-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ribqa-com/agentic-access/ribqa-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ribqa-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ribqa-com/rules/ribqa-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ribqa-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ribqa-com/json-ld/ribqa-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ribqa-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ribqa-com/vocabulary/ribqa-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ribqa-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ribqa-com/data-model/ribqa-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ribqa-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ribqa-com/security/ribqa-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ribqa-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ribqa-com/errors/ribqa-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ribqa-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ribqa-com/conformance/ribqa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ribqa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ribqa-com/llms/ribqa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ribqa-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ribqa-com/well-known/ribqa-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ribqa-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ribqa-com/well-known/ribqa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ribqa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ribqa-com/hosts/ribqa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ribqa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ribqa-com/vendors/ribqa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ribqa-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ribqa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ribqa.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ribqa.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://ribqa.com/news
- group: start
  title: ''
  type: Login
  url: https://ribqa.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sentinelaleph
- group: docs
  title: ''
  type: APIReference
  url: https://ribqa.com/docs
- group: auth
  href: https://artifacts.apis.io/ribqa-com/authentication/ribqa-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ribqa-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ribqa-com/security/ribqa-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ribqa-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ribqa-com/security/ribqa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ribqa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ribqa.com/
created: '2026-11-23'
description: Sentinel Aleph provides a crypto market intelligence platform offering real‑time signal analysis, backtesting tools, and a desktop trading assistant. It aggregates data from Binance and other exchanges, applies proprietary filters and AI‑driven insights, and presents them via a web dashboard and public API. The service emphasizes paper‑trading safety, encrypted key storage, and open‑source components, aiming to help traders make informed decisions without executing trades directly.
image: https://ribqa.com/landing/og.jpg
json_schemas:
- name: AdminSignal
  property_count: 13
  slug: ribqa-com-admin-signal
- name: AdminUser
  property_count: 10
  slug: ribqa-com-admin-user
- name: Preferences
  property_count: 4
  slug: ribqa-com-preferences
- name: Signal
  property_count: 14
  slug: ribqa-com-signal
- name: StrategyInput
  property_count: 8
  slug: ribqa-com-strategy-input
- name: Strategy
  property_count: 12
  slug: ribqa-com-strategy
jsonld:
- class_count: 14
  name: Ribqa Com Context
  property_count: 60
  slug: ribqa-com-context
layout: provider
modified: '2026-11-23'
name: Sentinel Aleph
nav: Providers
network: true
overview: 'Sentinel Aleph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Admin API, Auth API, Billing API, and 8 more. Tagged areas include Company, Cryptocurrency, Market Intelligence, Trading Tools, and Open Source.


  The Sentinel Aleph catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sentinel Aleph''s developer surface includes pricing, API reference, authentication, and 22 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Sentinel Aleph API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 6
  slug: ribqa-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.62
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 18.6
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sentinel Aleph Authentication
  slug: ribqa-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sentinel Aleph Domain Security
  slug: ribqa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sentinel Aleph Vulnerability Disclosure
  slug: ribqa-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ribqa-com
tags:
- Company
- Cryptocurrency
- Market Intelligence
- Trading Tools
- Open Source
website: https://ribqa.com/
---
