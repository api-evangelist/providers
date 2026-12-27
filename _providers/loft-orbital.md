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
- description: Cockpit is Loft Orbital's mission-control interface for tasking payloads, monitoring telemetry, and downlinking data across Loft's fleet of LEO satellites. Advanced operators can integrate Cockpit int
  name: Loft Orbital Cockpit API
  slug: loft-orbital-cockpit-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/loft-orbital/security/loft-orbital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loft-orbital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loftorbital.com
- group: company
  title: ''
  type: About
  url: https://loftorbital.com/about/
- group: company
  title: ''
  type: Blog
  url: https://loftorbital.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://loftorbital.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loftorbital.com/data-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loft-orbital
- group: start
  title: ''
  type: Login
  url: https://api.cockpit.loftorbital.com/login
- group: other
  href: https://artifacts.apis.io/loft-orbital/privacy/loft-orbital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loft-orbital-privacy-policy.yml
created: '2026-07-17'
description: Loft Orbital is a space infrastructure company operating under the banner "Space Made Simple" that integrates, launches, and operates low-Earth-orbit satellites so customers can fly physical payloads or deploy software "virtual missions" without building or operating their own spacecraft. Its Cockpit mission-control platform lets operators task payloads, monitor telemetry, and downlink data in real time through a secure web UI or an authenticated API, and a customer SDK provides frameworks, documentation, and satellite APIs (including Azure Orbital space-edge deploys) for onboard sensors and compute. The Cockpit API and developer docs are gated behind login at api.cockpit.loftorbital.com, so no public specification is available. Backed by Uncork Capital.
image: https://loftorbital.com/wp-content/uploads/2024/07/blog-post-covers-a-loft-rebrand.png
layout: provider
modified: '2026-07-20'
name: Loft Orbital
nav: Providers
network: true
overview: 'Loft Orbital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Space, Satellite, and Aerospace.


  Loft Orbital''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loft-orbital/loft-orbital-2026-07-25T225454.png
security:
- kind: domain-security
  name: Loft Orbital Domain Security
  slug: loft-orbital-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loft-orbital
tags:
- Company
- Frontier Tech
- Space
- Satellite
- Aerospace
- Mission Control
website: https://www.loftorbital.com
---
