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
- group: company
  title: ''
  type: Newsroom
  url: https://ignisenergy.com/news/
- group: other
  href: https://artifacts.apis.io/ignis-h2-energy/hosts/ignis-h2-energy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ignis-h2-energy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ignis-h2-energy/security/ignis-h2-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ignis-h2-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ignisenergy.com
coverage:
  checked: '2026-12-23'
  detail: Company website provides no developer documentation or API specifications
  evidence:
  - status: 200
    url: https://ignisenergy.com
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Ignis H2 Energy is a sustainable geothermal energy company focused on developing hydrogen‑based power solutions. Their platform leverages proprietary AI/ML prospecting to screen over 775 million acres, with more than 1,200 megaton‑scale stations completed and four drill‑ready assets advanced in 2025. The business model deploys capital in stages, retiring subsurface risk early and funding construction for long‑term carbon‑free baseload power. Ignis H2 Energy aims to provide 24/7 carbon‑free electricity through innovative geothermal‑hydrogen integration.
layout: provider
modified: '2026-12-03'
name: Ignis H2 Energy
nav: Providers
network: true
overview: Ignis H2 Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Geothermal, Hydrogen, and Sustainable.
random_paper: 32
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ignis-h2-energy/ignis-h2-energy-2026-12-08T215941.png
security:
- kind: domain-security
  name: Ignis H2 Energy Domain Security
  slug: ignis-h2-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ignis-h2-energy
tags:
- Company
- Energy
- Geothermal
- Hydrogen
- Sustainable
website: https://ignisenergy.com
---
