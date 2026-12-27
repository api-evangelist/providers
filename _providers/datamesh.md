---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- description: API for DataMesh FactVerse platform, providing access to digital twin services.
  name: DataMesh API
  slug: datamesh-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/datamesh/vendors/datamesh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datamesh-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/datamesh/plans/datamesh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datamesh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datamesh/changelog/datamesh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datamesh-changelog.yml
- group: agent
  href: https://artifacts.apis.io/datamesh/llms/datamesh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datamesh-llms.txt
- group: other
  href: https://artifacts.apis.io/datamesh/hosts/datamesh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datamesh-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datamesh.com/about/terms
- group: operate
  title: ''
  type: Support
  url: https://datamesh.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://datamesh.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://datamesh.com/about/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://datamesh.com/about/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://datamesh.com/about/news/factverse-scout-simplifying-equipment-data-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datamesh.com/
- group: auth
  href: https://artifacts.apis.io/datamesh/security/datamesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datamesh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datamesh.com
created: '2026-11-30'
description: DataMesh provides a Physical AI platform that creates executable digital twins for industrial operations. Founded in Seattle in 2014, the company enables teams to fuse live data, spatial models, and AI reasoning to simulate, validate, and execute decisions in the physical world. Their FactVerse suite includes products like Director, Inspector, and AI Agent, supporting use cases from process simulation to predictive maintenance, smart building, and digital twin‑enabled AI for data centers.
image: https://datamesh.com/images/og-default.png
layout: provider
modified: '2026-11-30'
name: DataMesh
nav: Providers
network: true
overview: 'DataMesh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Digital Twin, Simulation, and Industrial.


  DataMesh''s developer surface includes changelog, support, pricing, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: DataMesh Plans Pricing
  plan_count: 3
  slug: datamesh-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DataMesh Domain Security
  slug: datamesh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datamesh
tags:
- Company
- Physical AI
- Digital Twin
- Simulation
- Industrial
website: https://datamesh.com
---
