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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/relay-payments/security/relay-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relay-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relaypayments.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.relaypayments.com
- group: company
  title: ''
  type: Blog
  url: https://www.relaypayments.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relaypayments.com/legal/member-and-merchant-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.relaypayments.com/hubfs/legal/2025.09.29%20-%20Relay%20-%20Privacy%20Policy%20(English).pdf
- group: other
  href: https://artifacts.apis.io/relay-payments/privacy/relay-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/relay-payments-privacy-policy.yml
created: '2026-07-17'
description: Relay Payments operates a secure digital payment network purpose-built for the freight and trucking industry. Its mobile app and platform let carriers, owner-operators, brokers, and merchants transact contactlessly for diesel fuel, lumper (dock unloading) fees, scales, parking, truck repairs, and freight payments between brokers and carriers, replacing cash, fleet checks, and legacy fuel cards while reducing fraud and streamlining back-office reconciliation. Relay is backed by Ribbit Capital. Partner/system integration is offered under a Relay System Integration Agreement, with developer documentation gated behind partner authentication at docs.relaypayments.com; no public API specification is currently published.
image: https://www.relaypayments.com/hubfs/OG%20-%20Home.png
layout: provider
modified: '2026-07-21'
name: Relay Payments
nav: Providers
network: true
overview: 'Relay Payments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Logistics, and Trucking.


  Relay Payments'' developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/relay-payments/relay-payments-2026-09-02T153308.png
security:
- kind: domain-security
  name: Relay Payments Domain Security
  slug: relay-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relay-payments
tags:
- Company
- Fintech
- Payments
- Logistics
- Trucking
- Freight
- Fuel
- Digital Payments
website: https://relaypayments.com
---
