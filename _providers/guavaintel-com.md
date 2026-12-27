---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at Guava's developer portal
  name: Guava Wallet Intelligence API
  slug: guava-wallet-intelligence-api
- baseURL: https://api.guavaintel.com
  baseurl_source: declared
  description: 'Guava Wallet Intelligence API as documented publicly: 35 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Guava Wallet Intelligence API
  slug: guavaintel-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/guavaintel-com/capabilities/guavaintel-com-capability-edges.yml
  title: Guava Wallet Intelligence Business Capability Map
  type: CapabilityMap
  url: capabilities/guavaintel-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/guavaintel-com/rules/guavaintel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/guavaintel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/guavaintel-com/json-ld/guavaintel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/guavaintel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/guavaintel-com/vocabulary/guavaintel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guavaintel-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/guavaintel-com/data-model/guavaintel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/guavaintel-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/guavaintel-com/conformance/guavaintel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guavaintel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guavaintel-com/llms/guavaintel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guavaintel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/guavaintel-com/hosts/guavaintel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guavaintel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/guavaintel-com/vendors/guavaintel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guavaintel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.guavaintel.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.guavaintel.com/open-blog/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guavaintel.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.guavaintel.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.guavaintel.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.guavaintel.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.guavaintel.com/developer
- group: docs
  title: ''
  type: APIReference
  url: https://www.guavaintel.com/api-reference
- group: auth
  href: https://artifacts.apis.io/guavaintel-com/security/guavaintel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guavaintel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guavaintel.com/
coverage:
  checked: '2026-11-11'
  detail: API documentation pages are rendered client‑side JavaScript with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.guavaintel.com/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Guava Wallet Intelligence provides crypto security tools for DeFi traders, offering token scanning, whale tracking, honeypot detection, wallet risk scoring, and real‑time alerts across 31 blockchains. The platform helps users protect portfolios with multi‑chain analysis, on‑chain OSINT, and smart‑contract audit insights, serving both retail and professional traders.
image: https://www.guavaintel.com/og.png
json_schemas:
- name: GetApiV1WalletChainAddressResponse
  property_count: 9
  slug: guavaintel-com-get-api-v1-wallet-chain-address-response
- name: GetSafetyAddressPoisoningChainAddressResponse
  property_count: 7
  slug: guavaintel-com-get-safety-address-poisoning-chain-address-response
- name: GetSafetyScanPlatformResponse
  property_count: 9
  slug: guavaintel-com-get-safety-scan-platform-response
- name: GetSafetyScanUrlResponse
  property_count: 9
  slug: guavaintel-com-get-safety-scan-url-response
- name: GetSafetyTxRiskResponse
  property_count: 10
  slug: guavaintel-com-get-safety-tx-risk-response
- name: PostReportsPlatformRequest
  property_count: 3
  slug: guavaintel-com-post-reports-platform-request
jsonld:
- class_count: 20
  name: Guavaintel Com Context
  property_count: 67
  slug: guavaintel-com-context
layout: provider
modified: '2026-11-10'
name: Guava Wallet Intelligence
nav: Providers
network: true
overview: 'Guava Wallet Intelligence is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, DeFi, Security, Analytics, and Wallets.


  The Guava Wallet Intelligence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Guava Wallet Intelligence''s developer surface includes pricing, documentation, API reference, and 16 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Guava Wallet Intelligence API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: guavaintel-com-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    base: 29.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guavaintel-com/guavaintel-com-2026-12-08T213538.png
security:
- kind: domain-security
  name: Guava Wallet Intelligence Domain Security
  slug: guavaintel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guavaintel-com
tags:
- Cryptocurrency
- DeFi
- Security
- Analytics
- Wallets
website: https://guavaintel.com/
---
