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
- group: agent
  href: https://artifacts.apis.io/electricityfinder-online/llms/electricityfinder-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electricityfinder-online-llms.txt
- group: other
  href: https://artifacts.apis.io/electricityfinder-online/hosts/electricityfinder-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electricityfinder-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/electricityfinder-online/vendors/electricityfinder-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/electricityfinder-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/electricityfinder-online/security/electricityfinder-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electricityfinder-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://electricityfinder.online/
- group: docs
  title: ''
  type: Documentation
  url: https://electricityfinder.online/about
- group: operate
  title: ''
  type: Support
  url: https://electricityfinder.online/support
- group: company
  title: ''
  type: Blog
  url: https://electricityfinder.online/blog
coverage:
  checked: '2026-11-06'
  detail: ElectricityFinder provides a web comparison tool but does not expose any public API.
  evidence:
  - status: 200
    url: https://electricityfinder.online/
  reason: not-a-software-company
  state: none
created: '2026-11-06'
description: ElectricityFinder, operated by Odigital LLC, provides a free comparison tool for Texas electricity plans based on users' actual usage. It sources data from the Power to Choose marketplace, offers optional $29/year subscription for premium features, and does not receive payments from electricity companies. The service is web‑based, serving Texas residents with detailed plan cost projections.
layout: provider
modified: '2026-11-06'
name: Odigital LLC d/b/a ElectricityFinder
nav: Providers
network: true
overview: 'Odigital LLC d/b/a ElectricityFinder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Texas, Electricity, Comparison, and Free.


  Odigital LLC d/b/a ElectricityFinder''s developer surface includes documentation, support, engineering blog, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 7.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odigital LLC d/b/a ElectricityFinder Domain Security
  slug: electricityfinder-online-domain-security
  summary_line: TLSv1.3 · DMARC
slug: electricityfinder-online
tags:
- Energy
- Texas
- Electricity
- Comparison
- Free
website: https://electricityfinder.online/
---
