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
    error_semantics: derived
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: LimitQuant Agentic Access
  operation_count: 5
  slug: limitquant-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.limitquant.com
  baseurl_source: declared
  description: The Quant API from LimitQuant — 5 operation(s) for quant.
  name: LimitQuant Quant API
  slug: limitquant-com-quant-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/limitquant-com/capabilities/limitquant-com-capability-edges.yml
  title: LimitQuant Business Capability Map
  type: CapabilityMap
  url: capabilities/limitquant-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/limitquant-com/agentic-access/limitquant-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/limitquant-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/limitquant-com/rules/limitquant-com-rules.yml
  title: ''
  type: Spectral
  url: rules/limitquant-com-rules.yml
- group: design
  href: https://artifacts.apis.io/limitquant-com/json-ld/limitquant-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/limitquant-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/limitquant-com/vocabulary/limitquant-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/limitquant-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/limitquant-com/data-model/limitquant-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/limitquant-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/limitquant-com/errors/limitquant-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limitquant-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/limitquant-com/conformance/limitquant-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limitquant-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/limitquant-com/hosts/limitquant-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limitquant-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/limitquant-com/vendors/limitquant-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limitquant-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.limitquant.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.limitquant.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/limitquant-com/authentication/limitquant-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limitquant-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/limitquant-com/security/limitquant-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limitquant-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.limitquant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.limitquant.com/api/
created: '2026-11-12'
description: LimitQuant provides a research‑only crypto trading signals dashboard focused on Bitcoin (BTC), Ethereum (ETH) and Solana (SOL). It offers daily structured tickets with action, horizon, confidence and optional entry, take‑profit and stop levels. Access is gated via credits or paid keys, with a public view showing locked tickets. The service targets traders needing clean, programmatic signal data via a simple JSON API.
image: https://www.limitquant.com/og/limit-oracle-bomf.jpg
json_schemas:
- name: TicketFull
  property_count: 8
  slug: limitquant-com-ticket-full
- name: TicketLocked
  property_count: 9
  slug: limitquant-com-ticket-locked
jsonld:
- class_count: 2
  name: Limitquant Com Context
  property_count: 9
  slug: limitquant-com-context
layout: provider
modified: '2026-11-12'
name: LimitQuant
nav: Providers
network: true
overview: 'LimitQuant publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Quant API. Tagged areas include Cryptocurrency, Signals, Bitcoin, Ethereum, and Solana.


  The LimitQuant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LimitQuant''s developer surface includes authentication, documentation, and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: LimitQuant API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: limitquant-com-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.4
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/limitquant-com/limitquant-com-2026-12-08T224737.png
security:
- kind: authentication
  name: LimitQuant Authentication
  slug: limitquant-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LimitQuant Domain Security
  slug: limitquant-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: limitquant-com
tags:
- Cryptocurrency
- Signals
- Bitcoin
- Ethereum
- Solana
website: https://www.limitquant.com/
---
