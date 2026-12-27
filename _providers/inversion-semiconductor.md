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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly available; no machine‑readable contract discovered.
  name: Inversion Semiconductor API
  slug: inversion-semiconductor-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/inversion-semiconductor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/inversion-semiconductor/hosts/inversion-semiconductor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inversion-semiconductor-hosts.yml
- group: other
  href: https://artifacts.apis.io/inversion-semiconductor/vendors/inversion-semiconductor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inversion-semiconductor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inversion-semiconductor/security/inversion-semiconductor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inversion-semiconductor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inversionsemi.com
created: '2026-12-17'
description: Inversion Semiconductor is a Y Combinator‑backed startup developing innovative semiconductor technologies. The company’s website announces a forthcoming launch, inviting visitors to stay tuned for updates on its cutting‑edge solutions and future product releases. While detailed product information is not yet available, the presence of a professional landing page, branding assets, and contact options indicates an active effort to establish a market presence in the semiconductor industry.
layout: provider
modified: '2026-12-17'
name: Inversion Semiconductor
nav: Providers
network: true
overview: Inversion Semiconductor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Startups, Y Combinator, and Technology.
random_paper: 1
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Inversion Semiconductor Domain Security
  slug: inversion-semiconductor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: inversion-semiconductor
tags:
- Company
- Semiconductors
- Startups
- Y Combinator
- Technology
website: https://www.inversionsemi.com
---
