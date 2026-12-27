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
  href: https://artifacts.apis.io/xtract360/hosts/xtract360-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xtract360-hosts.yml
- group: other
  href: https://artifacts.apis.io/xtract360/vendors/xtract360-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xtract360-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xtract360.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://xtract360.com/news
- group: company
  title: ''
  type: Blog
  url: https://xtract360.com/blog/the-vehicle-is-your-best-witness
- group: auth
  href: https://artifacts.apis.io/xtract360/security/xtract360-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xtract360-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xtract360.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.xtract360.com/graphql
  - status: 200
    url: https://xtract360.com/
  reason: partner-login
  state: gated
created: '2026-11-15'
description: Xtract provides an AI‑driven platform for insurance claims and fleet incident management. It combines telematics, automation, and data‑driven reconstruction to streamline reporting, reduce investigation costs, and accelerate claim resolution for insurers and fleet operators. The solution offers configurable workflows, real‑time event reconstruction, and integrated analytics to improve accuracy and speed across the claims lifecycle.
layout: provider
modified: '2026-11-15'
name: Xtract
nav: Providers
network: true
overview: 'Xtract is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Claims, Fleet Management, and Artificial Intelligence.


  Xtract''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.61
      facet: regulatory
      mean: 16.6
      score: 5.9
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xtract Domain Security
  slug: xtract360-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: xtract360
tags:
- Company
- Insurance
- Claims
- Fleet Management
- Artificial Intelligence
website: https://xtract360.com/
---
