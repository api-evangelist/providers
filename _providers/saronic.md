---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/saronic/plans/saronic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saronic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saronic/rate-limits/saronic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saronic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saronic/finops/saronic-finops.yml
  title: ''
  type: FinOps
  url: finops/saronic-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.saronic.com/newsroom
- group: auth
  href: https://artifacts.apis.io/saronic/security/saronic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saronic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saronic.com/
- group: other
  title: ''
  type: Vessels
  url: https://www.saronic.com/vessels
- group: company
  title: ''
  type: About
  url: https://www.saronic.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.saronic.com/careers
- group: company
  title: ''
  type: News
  url: https://www.saronic.com/news
- group: operate
  title: ''
  type: Contact
  url: https://www.saronic.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saronic-technologies/
created: '2026-05-23'
description: Saronic Technologies designs, manufactures, and deploys AI-enabled autonomous surface vessels (ASVs) for maritime security, domain awareness, reconnaissance, logistics, and payload delivery. The Austin-based company sells to the U.S. Navy, allied defense forces, and select commercial and government customers. Vessel models include Spyglass, Cutlass, Corsair, and Marauder, ranging from 6 to 150 feet. The Echelon software platform provides mission planning, high-fidelity simulation, fleet command-and-control, and open architecture for third-party payload integration (ISR sensors, EW, comms, weapons). Saronic does not publish a public, self-service developer API; integrations are arranged through partnership and are subject to U.S. export controls (ITAR/EAR).
finops:
- has_sources: false
  method: generated
  name: Saronic Technologies Finops
  primary_unit: ''
  service_category: API
  slug: saronic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saronic.png
layout: provider
modified: '2026-10-06'
name: Saronic Technologies
nav: Providers
network: true
overview: 'Saronic Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Maritime, Autonomous Surface Vessels, ASV, and Echelon.


  Saronic Technologies'' developer surface includes engineering blog, product news, and 10 more developer resources.'
plans:
- name: Saronic Technologies Plans Pricing
  plan_count: 1
  slug: saronic-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Saronic Technologies Rate Limits
  slug: saronic-rate-limits
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saronic/saronic-2026-06-20T193437.png
security:
- kind: domain-security
  name: Saronic Technologies Domain Security
  slug: saronic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: saronic
tags:
- Defense
- Maritime
- Autonomous Surface Vessels
- ASV
- Echelon
- Command and Control
- Mission Software
- Unmanned Systems
- ITAR
- Naval
website: https://www.saronic.com/
---
