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
  href: https://artifacts.apis.io/current-cost/hosts/current-cost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/current-cost-hosts.yml
- group: auth
  href: https://artifacts.apis.io/current-cost/security/current-cost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/current-cost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://currentcost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://currentcost.com/about-current-cost.html
- group: operate
  title: ''
  type: Support
  url: https://currentcost.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://currentcost.com/terms-and-conditions.html
coverage:
  checked: '2026-11-17'
  detail: The site provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://currentcost.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Current Cost (HK) Ltd provides real‑time energy monitoring devices for households and businesses, helping users track electricity and gas usage to reduce bills and carbon emissions. Founded in 2004, the company partners with UK regulators such as DEFRA and OFGEM and has sold millions of units worldwide, offering products like GaSmart and NetSmart with online dashboards and support forums.
layout: provider
modified: '2026-11-16'
name: Current Cost
nav: Providers
network: true
overview: 'Current Cost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, IoT, Smart Home, and Utilities.


  Current Cost''s developer surface includes documentation, support, and 4 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 8.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Current Cost Domain Security
  slug: current-cost-domain-security
  summary_line: TLSv1.3 · DMARC
slug: current-cost
tags:
- Company
- Energy
- IoT
- Smart Home
- Utilities
website: https://currentcost.com/
---
