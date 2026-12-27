---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CryptoKeyhole Agentic Access
  operation_count: 35
  slug: cryptokeyhole-agentic-access
  summary_line: 35 operations · 3 acting
api_count: 1
apis:
- baseURL: https://cryptokeyhole.com/api/v1
  baseurl_source: declared
  description: Chart data, the catalogue and downloads
  name: CryptoKeyhole Charts API
  slug: cryptokeyhole-charts-api
- baseURL: https://cryptokeyhole.com/api/v1
  baseurl_source: declared
  description: The Fear & Greed Index
  name: CryptoKeyhole Indices API
  slug: cryptokeyhole-indices-api
- baseURL: https://cryptokeyhole.com/api/v1
  baseurl_source: declared
  description: Perpetual futures screener and funding carry
  name: CryptoKeyhole Markets API
  slug: cryptokeyhole-markets-api
- baseURL: https://cryptokeyhole.com/api/v1
  baseurl_source: declared
  description: Status and the MCP server
  name: CryptoKeyhole Platform API
  slug: cryptokeyhole-platform-api
- baseURL: https://cryptokeyhole.com/api/v1
  baseurl_source: declared
  description: Data behind the free calculators
  name: CryptoKeyhole Tools API
  slug: cryptokeyhole-tools-api
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://cryptokeyhole.com/contact/
- group: auth
  href: https://artifacts.apis.io/cryptokeyhole/well-known/cryptokeyhole-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cryptokeyhole-security.txt
- group: agent
  href: https://artifacts.apis.io/cryptokeyhole/well-known/cryptokeyhole-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cryptokeyhole-well-known.yml
- group: build
  href: https://artifacts.apis.io/cryptokeyhole/integrations/cryptokeyhole-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cryptokeyhole-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/cryptokeyhole/security/cryptokeyhole-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cryptokeyhole-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/cryptokeyhole/capabilities/cryptokeyhole-capability-edges.yml
  title: CryptoKeyhole Business Capability Map
  type: X-CapabilityMap
  url: capabilities/cryptokeyhole-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cryptokeyhole/agentic-access/cryptokeyhole-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptokeyhole-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cryptokeyhole/rules/cryptokeyhole-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptokeyhole-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptokeyhole/json-ld/cryptokeyhole-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cryptokeyhole-context.jsonld
- group: design
  href: https://artifacts.apis.io/cryptokeyhole/vocabulary/cryptokeyhole-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cryptokeyhole-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cryptokeyhole/data-model/cryptokeyhole-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cryptokeyhole-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cryptokeyhole/authentication/cryptokeyhole-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptokeyhole-authentication.yml
- group: design
  href: https://artifacts.apis.io/cryptokeyhole/errors/cryptokeyhole-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cryptokeyhole-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cryptokeyhole/conformance/cryptokeyhole-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptokeyhole-conformance.yml
- group: operate
  href: https://artifacts.apis.io/cryptokeyhole/rate-limits/cryptokeyhole-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cryptokeyhole-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cryptokeyhole/plans/cryptokeyhole-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cryptokeyhole-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cryptokeyhole/llms/cryptokeyhole-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptokeyhole-llms.txt
- group: other
  href: https://artifacts.apis.io/cryptokeyhole/hosts/cryptokeyhole-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cryptokeyhole-hosts.yml
- group: other
  href: https://artifacts.apis.io/cryptokeyhole/vendors/cryptokeyhole-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cryptokeyhole-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cryptokeyhole/security/cryptokeyhole-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptokeyhole-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cryptokeyhole.com
- group: commercial
  title: ''
  type: Pricing
  url: https://cryptokeyhole.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptokeyhole.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptokeyhole.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://cryptokeyhole.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cryptokeyhole
- group: commercial
  href: https://artifacts.apis.io/cryptokeyhole/terms/cryptokeyhole-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cryptokeyhole-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cryptokeyhole/privacy/cryptokeyhole-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cryptokeyhole-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cryptokeyhole/eligibility/cryptokeyhole-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cryptokeyhole-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cryptokeyhole/data-license/cryptokeyhole-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cryptokeyhole-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://cryptokeyhole.com/data-access/
- group: agent
  title: ''
  type: MCPServer
  url: https://cryptokeyhole.com/api/v1/mcp
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://cryptokeyhole.com/mcp/
- group: company
  title: ''
  type: About
  url: https://cryptokeyhole.com/about/
created: '2026-10-30'
description: CryptoKeyhole is an independent crypto analytics studio providing on-chain and market data for Bitcoin, Ethereum and a growing list of coins. Data is sourced from full nodes and aggregated market prices, and is offered via charts, a REST API (OpenAPI 3.0.3) and a read-only MCP server. The free tier requires no API key and offers CC BY 4.0 licensed data, while paid plans add API keys, hourly data, monthly call allowances and additional endpoints. Requests are limited to 1,200 a minute, per address without a key or per key with one (an IPv6 address counts as its /64), with a 429 over the limit. The company can be contacted at hello@cryptokeyhole.com. Its mission is to deliver transparent, reliable crypto market insights to developers and analysts.
image: https://cryptokeyhole.com/assets/brand/cryptokeyhole-logo-1980d65a5c1f.png
json_schemas:
- name: Assets
  property_count: 1
  slug: cryptokeyhole-assets
- name: Catalog
  property_count: 2
  slug: cryptokeyhole-catalog
- name: Closes
  property_count: 5
  slug: cryptokeyhole-closes
- name: Series
  property_count: 11
  slug: cryptokeyhole-series
jsonld:
- class_count: 8
  name: Cryptokeyhole Context
  property_count: 37
  slug: cryptokeyhole-context
layout: provider
mcp_servers:
- description: ''
  name: CryptoKeyhole MCP Server
  slug: mcp
modified: '2026-11-11'
name: CryptoKeyhole
nav: Providers
network: true
overview: 'CryptoKeyhole publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Charts API, Indices API, Markets API, and 2 more. Tagged areas include Cryptocurrency, Blockchain, Analytics, Data, and Charts.


  The CryptoKeyhole catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CryptoKeyhole''s developer surface includes authentication, pricing, support, documentation, and 30 more developer resources.'
plans:
- name: CryptoKeyhole Plans Pricing
  plan_count: 7
  slug: cryptokeyhole-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: CryptoKeyhole Rate Limits
  slug: cryptokeyhole-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: CryptoKeyhole API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 8
  slug: cryptokeyhole-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.78
  coverage:
    artifact_dirs: 36
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.9
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cryptokeyhole/cryptokeyhole-2026-11-03T125713.png
security:
- kind: authentication
  name: CryptoKeyhole Authentication
  slug: cryptokeyhole-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CryptoKeyhole Domain Security
  slug: cryptokeyhole-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CryptoKeyhole Vulnerability Disclosure
  slug: cryptokeyhole-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cryptokeyhole
tags:
- Cryptocurrency
- Blockchain
- Analytics
- Data
- Charts
website: https://cryptokeyhole.com
---
