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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tigo-energy/plans/tigo-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tigo-energy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tigo-energy/well-known/tigo-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tigo-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/tigo-energy/hosts/tigo-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tigo-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/tigo-energy/vendors/tigo-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tigo-energy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tigoenergy.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.tigoenergy.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tigoenergy.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tigoenergy.com/ei/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.tigoenergy.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.tigoenergy.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.tigoenergy.com/blog
- group: auth
  href: https://artifacts.apis.io/tigo-energy/security/tigo-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tigo-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tigoenergy.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://tigoenergy.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Tigo Energy is a worldwide leader in flexible module‑level power electronics (MLPE) for solar installations. It designs innovative solar power conversion and storage products that increase energy output, improve visibility, and enhance safety for installers and owners. The company provides a range of optimizers, inverters, and storage solutions, supporting up to 800 W modules and offering on‑site services, training, and technical resources to help customers maximize solar performance and reliability.
image: https://cdn.prod.website-files.com/5fa5ee97e1eb253b5efc0385/61b90d19e8f31b3d45ecd6c4_Tigo%20Homepage%20OpenGraph.jpg
layout: provider
modified: '2026-12-17'
name: Tigo Energy
nav: Providers
network: true
overview: 'Tigo Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Energy, MLPE, Optimizers, and Inverters.


  Tigo Energy''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Tigo Energy Plans Pricing
  plan_count: 3
  slug: tigo-energy-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 13.2
      score: 14.7
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tigo Energy Domain Security
  slug: tigo-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tigo-energy
tags:
- Solar
- Energy
- MLPE
- Optimizers
- Inverters
website: https://tigoenergy.com
---
