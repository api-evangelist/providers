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
- description: AscendTMS provides a cloud‑based transportation management system (TMS) that helps shippers and carriers automate freight quoting, booking, tracking, and settlement.
  name: AscendTMS API
  slug: ascendtms-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ascendtms/hosts/ascendtms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ascendtms-hosts.yml
- group: other
  href: https://artifacts.apis.io/ascendtms/vendors/ascendtms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ascendtms-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ascendtms/security/ascendtms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ascendtms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ascendtms.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ascendtms.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ascendtms.com/privacy.html
coverage:
  checked: '2026-11-15'
  detail: The provider's site renders a JavaScript login shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://ascendtms.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: AscendTMS provides a cloud‑based transportation management system (TMS) that helps shippers and carriers automate freight quoting, booking, tracking, and settlement. The platform offers modules such as AscendAccuRate for rate calculations, FreeTruckloadRates.com and FreeLTLRates.com for load pricing, and AscendTracker for real‑time shipment visibility. It is marketed as a product of InMotion Global and targets logistics companies seeking SaaS solutions to streamline freight operations.
layout: provider
modified: '2026-11-15'
name: AscendTMS
nav: Providers
network: true
overview: AscendTMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Logistics, Software-as-a-Service, and Freight.
random_paper: 2
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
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
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ascendtms/ascendtms-2026-12-08T192920.png
security:
- kind: domain-security
  name: AscendTMS Domain Security
  slug: ascendtms-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ascendtms
tags:
- Company
- Transportation
- Logistics
- Software-as-a-Service
- Freight
website: https://ascendtms.com/
---
