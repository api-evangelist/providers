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
- description: Provides API for Noon Home smart lighting and shading integration.
  name: Noon Home API
  slug: noon-home-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/noon-home/well-known/noon-home-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noon-home-well-known.yml
- group: other
  href: https://artifacts.apis.io/noon-home/hosts/noon-home-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noon-home-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.savant.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.savant.com/noon
- group: operate
  title: ''
  type: StatusPage
  url: https://status.savant.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.savant.com/press
- group: auth
  href: https://artifacts.apis.io/noon-home/security/noon-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noon-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://Support.savant.com:443/noon
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://support.savant.com/noon
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Noon Home provides smart lighting and shading solutions integrated with Savant home automation platforms. The company offers a range of motorized shades, blinds, and lighting controls that can be managed via the Savant app, supporting multi‑way configurations, scheduling, and voice assistants. Their products focus on energy efficiency, convenience, and seamless integration with other smart home devices, targeting residential and commercial installations.
layout: provider
modified: '2026-12-17'
name: Noon Home
nav: Providers
network: true
overview: 'Noon Home is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Lighting, Home Automation, Motorized Shades, Savant Integration, and Energy Efficiency.


  Noon Home''s developer surface includes support and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 13.2
      score: 10.2
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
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
  name: Noon Home Domain Security
  slug: noon-home-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noon-home
tags:
- Smart Lighting
- Home Automation
- Motorized Shades
- Savant Integration
- Energy Efficiency
website: https://Support.savant.com:443/noon
---
