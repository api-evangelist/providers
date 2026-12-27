---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to LF Energy project resources, grid data APIs, and energy sector tools.
  name: LF Energy API
  slug: lf-energy-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lf-energy/plans/lf-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lf-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lf-energy/rate-limits/lf-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lf-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lf-energy/finops/lf-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/lf-energy-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.lfenergy.org/
- group: auth
  href: https://artifacts.apis.io/lf-energy/security/lf-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lf-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lf-energy-foundation
- group: docs
  title: LF Energy Documentation
  type: Documentation
  url: https://lfenergy.org/projects/
- group: build
  title: LF Energy GitHub
  type: GitHubOrg
  url: https://github.com/lf-energy
- group: other
  title: LF Energy Projects
  type: Projects
  url: https://lfenergy.org/projects/
- group: other
  title: LF Energy Landscape
  type: Landscape
  url: https://landscape.lfenergy.org/
- group: company
  title: ''
  type: Blog
  url: https://lfenergy.org/feed/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.lfenergy.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lfenergy.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: LF Energy is a Linux Foundation project building open source technology solutions for the power grid and energy sector. Launched in 2018, it accelerates the energy transition through open source collaboration and hosts projects for grid modernization, flexibility, and decarbonization.
finops:
- has_sources: false
  method: generated
  name: LF Energy Finops
  primary_unit: request
  service_category: API
  slug: lf-energy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lf-energy.png
layout: provider
modified: '2026-04-28'
name: LF Energy
nav: Providers
network: true
overview: 'LF Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Linux Foundation, Power Grid, and Sustainability.


  LF Energy''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: LF Energy Plans Pricing
  plan_count: 3
  slug: lf-energy-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: LF Energy Rate Limits
  slug: lf-energy-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lf-energy/lf-energy-2026-06-20T184453.png
security:
- kind: domain-security
  name: LF Energy Domain Security
  slug: lf-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lf-energy
tags:
- Energy
- Linux Foundation
- Power Grid
- Sustainability
website: https://www.lfenergy.org/
---
