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
  href: https://artifacts.apis.io/seismos/hosts/seismos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seismos-hosts.yml
- group: other
  href: https://artifacts.apis.io/seismos/vendors/seismos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seismos-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seismos.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.seismos.com/blog/collaborative-completions
- group: auth
  href: https://artifacts.apis.io/seismos/security/seismos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seismos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seismos.com/
coverage:
  checked: '2026-12-21'
  detail: Seismos website is a Webflow‑generated SPA with no accessible API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.seismos.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: Seismos provides physical AI and acoustic sensing solutions for energy operations, enabling real‑time monitoring and optimization of upstream, midstream, and geothermal assets. Their proprietary SAFA™ and PPHM™ technologies capture acoustic signals to map fracture networks, improve completion efficiency, and enhance pipeline reliability. The platform offers a data‑driven intelligence layer that turns sound into actionable decisions, reducing operational costs and increasing production uplift across the energy sector.
image: https://cdn.prod.website-files.com/6a0b2d562bf75107a76d2164/6a58f5ce0baff8c3804471d2_seismos_share_img.png
layout: provider
modified: '2026-12-21'
name: Seismos
nav: Providers
network: true
overview: 'Seismos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Acoustic Sensing, Artificial Intelligence, Upstream, Midstream, and Geothermal.


  Seismos'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 13.2
      score: 6.5
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seismos Domain Security
  slug: seismos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: seismos
tags:
- Acoustic Sensing
- Artificial Intelligence
- Upstream
- Midstream
- Geothermal
- Energy Operations
- Subsurface Monitoring
website: https://www.seismos.com/
---
