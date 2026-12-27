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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rentable/well-known/rentable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rentable-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rentable.com/
- group: other
  href: https://artifacts.apis.io/rentable/hosts/rentable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rentable-hosts.yml
- group: other
  href: https://artifacts.apis.io/rentable/vendors/rentable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rentable-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentable.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.rentable.com/blog/
- group: auth
  href: https://artifacts.apis.io/rentable/security/rentable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rentable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rentable/security/rentable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rentable.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://lp.rentable.com/mcp
  - status: 200
    url: https://www.rentable.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Rentable provides a full‑service security deposit management platform for property managers and renters. Their solution automates deposit intake, refunds, compliance with state and local regulations, and offers financial amenities such as credit building and installment payments. By streamlining the security‑deposit workflow, Rentable reduces administrative overhead, improves resident experience, and helps property owners increase NOI and leasing velocity.
layout: provider
modified: '2026-12-20'
name: Rentable
nav: Providers
network: true
overview: 'Rentable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Management, Fintech, and Security Deposit.


  Rentable''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rentable Domain Security
  slug: rentable-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Rentable Trust Center
  slug: rentable-trust-center
  summary_line: SOC 2
slug: rentable
tags:
- Company
- Real Estate
- Property Management
- Fintech
- Security Deposit
website: https://www.rentable.com/
---
