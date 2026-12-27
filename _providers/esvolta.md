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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/esvolta/llms/esvolta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esvolta-llms.txt
- group: agent
  href: https://artifacts.apis.io/esvolta/well-known/esvolta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esvolta-well-known.yml
- group: other
  href: https://artifacts.apis.io/esvolta/hosts/esvolta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esvolta-hosts.yml
- group: other
  href: https://artifacts.apis.io/esvolta/vendors/esvolta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esvolta-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.esvolta.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.esvolta.com/
- group: auth
  href: https://artifacts.apis.io/esvolta/security/esvolta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esvolta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esvolta.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esvolta.com/privacypolicy
coverage:
  checked: '2026-12-13'
  detail: Portal pages render via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://portal.esvolta.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Esvolta is a leading energy storage developer, owner, and operator focused on utility‑scale projects. Founded in 2017, the company designs, finances, constructs, and manages reliable battery storage assets across the United States, delivering grid stability, renewable integration, and cost‑effective power. With over 2 GWh operating or under construction and more than $1 billion invested, Esvolta partners with utilities, investors, and regulators to accelerate the transition to a low‑carbon energy system.
image: https://static.wixstatic.com/media/9011e5_dcb00fe716a446c2aebc4c8563aba2ad%7Emv2.png/v1/fit/w_2500,h_1330,al_c/9011e5_dcb00fe716a446c2aebc4c8563aba2ad%7Emv2.png
layout: provider
modified: '2026-12-13'
name: Esvolta
nav: Providers
network: true
overview: Esvolta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Storage, Renewables, and Utilities.
random_paper: 6
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 9.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Esvolta Domain Security
  slug: esvolta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esvolta
tags:
- Company
- Energy
- Storage
- Renewables
- Utilities
website: https://esvolta.com
---
