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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/exergyn/well-known/exergyn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exergyn-well-known.yml
- group: other
  href: https://artifacts.apis.io/exergyn/hosts/exergyn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exergyn-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exergyn.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.exergyn.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.exergyn.com/team/
- group: auth
  href: https://artifacts.apis.io/exergyn/security/exergyn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exergyn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exergyn.com/
coverage:
  checked: '2026-12-01'
  detail: No public API contracts or documentation were found for Exergyn.
  evidence:
  - status: 0
    url: https://api.exergyn.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Exergyn develops solid‑state heating and cooling technology using shape memory alloys, delivering emission‑free heat pumps that eliminate refrigerants and reduce greenhouse‑gas emissions. The company aims to provide efficient, low‑noise, high‑power‑density solutions for residential and industrial climate control, supporting net‑zero goals and regulatory compliance worldwide.
image: https://exergyn.b-cdn.net/wp-content/uploads/2023/10/exergyn-logo.png
layout: provider
modified: '2026-12-01'
name: Exergyn
nav: Providers
network: true
overview: Exergyn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Shape Memory Alloy, Heat Pump, and Sustainability.
random_paper: 10
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 13.2
      score: 10.2
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exergyn Domain Security
  slug: exergyn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exergyn
tags:
- Company
- Clean Energy
- Shape Memory Alloy
- Heat Pump
- Sustainability
website: https://www.exergyn.com/
---
