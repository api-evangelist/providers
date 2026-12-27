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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API providing pool metrics and resource availability for TRON Energy and Bandwidth rentals. No authentication required.
  name: Tron Energy API
  slug: tron-energy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tronix-rent/llms/tronix-rent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tronix-rent-llms.txt
- group: other
  href: https://artifacts.apis.io/tronix-rent/hosts/tronix-rent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tronix-rent-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tronix.rent/terms
- group: operate
  title: ''
  type: Support
  url: https://tronix.rent/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tronix.rent/privacy
- group: auth
  href: https://artifacts.apis.io/tronix-rent/security/tronix-rent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tronix-rent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tronix.rent
- group: docs
  title: ''
  type: Documentation
  url: https://tronix.rent/tron-energy-api
coverage:
  checked: '2026-12-06'
  detail: Documentation pages are HTML rendered with JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://tronix.rent/tron-energy-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: TronixRent (AG PLUS LLC) provides a public read‑only API for renting TRON Energy and Bandwidth to facilitate USDT TRC‑20 transfers. The API offers endpoints such as GET /v1/dashboard returning live pool metrics without requiring wallet signatures or orders. It targets developers building wallets, dApps, and payment tools needing pre‑allocation of TRON resources.
layout: provider
modified: '2026-12-06'
name: TronixRent (AG PLUS LLC)
nav: Providers
network: true
overview: 'TronixRent (AG PLUS LLC) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Energy, Bandwidth, and USDT.


  TronixRent (AG PLUS LLC)''s developer surface includes support, documentation, and 6 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 13.2
      score: 6.3
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TronixRent (AG PLUS LLC) Domain Security
  slug: tronix-rent-domain-security
  summary_line: TLSv1.3
slug: tronix-rent
tags:
- Company
- Blockchain
- Energy
- Bandwidth
- USDT
website: https://tronix.rent
---
