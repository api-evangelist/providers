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
  href: https://artifacts.apis.io/fedtax/hosts/fedtax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fedtax-hosts.yml
- group: other
  href: https://artifacts.apis.io/fedtax/vendors/fedtax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fedtax-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fedtax/security/fedtax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fedtax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/fedtax
coverage:
  checked: '2026-12-01'
  detail: The Fedtax website provides tax strategy content but no developer API documentation.
  evidence:
  - status: 200
    url: https://fedtax.co/
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Fedtax provides tax-related API services for businesses, offering endpoints to calculate, file, and manage tax obligations across multiple jurisdictions. The platform aims to simplify compliance by delivering real-time tax rate lookups, filing assistance, and reporting tools. Fedtax targets enterprises needing automated tax workflows, integrating with accounting software and ERP systems to reduce manual effort and errors. The service includes documentation, SDKs, and support for developers to embed tax functionality directly into their applications.
layout: provider
modified: '2026-12-01'
name: Fedtax
nav: Providers
network: true
overview: Fedtax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 36
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 6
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
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fedtax Domain Security
  slug: fedtax-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fedtax
tags:
- Company
website: https://equityzen.com/company/fedtax
---
