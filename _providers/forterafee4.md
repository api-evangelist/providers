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
- group: other
  href: https://artifacts.apis.io/forterafee4/hosts/forterafee4-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forterafee4-hosts.yml
- group: other
  href: https://artifacts.apis.io/forterafee4/vendors/forterafee4-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forterafee4-vendors.yml
- group: auth
  href: https://artifacts.apis.io/forterafee4/security/forterafee4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forterafee4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/forterafee4
created: '2026-12-01'
description: Forterafee4 is a technology company that provides advanced financial services solutions. It focuses on delivering secure, scalable, and innovative APIs for payment processing, fraud detection, and data analytics. The company aims to empower businesses with tools that streamline transactions, enhance security, and provide actionable insights through robust API integrations. Forterafee4 continues to expand its platform capabilities to meet evolving market demands and regulatory requirements, positioning itself as a trusted partner in the fintech ecosystem.
layout: provider
modified: '2026-12-01'
name: Forterafee4
nav: Providers
network: true
overview: Forterafee4 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, and Fraud Prevention.
random_paper: 31
score:
  band: minimal
  composite: 0.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.95
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 0.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forterafee4/forterafee4-2026-12-08T210520.png
security:
- kind: domain-security
  name: Forterafee4 Domain Security
  slug: forterafee4-domain-security
  summary_line: TLSv1.3 · DMARC
slug: forterafee4
tags:
- Company
- Fintech
- Payments
- Fraud Prevention
website: https://equityzen.com/company/forterafee4
---
