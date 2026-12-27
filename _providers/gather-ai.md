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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.gather.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gather.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gather.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.gather.ai/news-and-insights
- group: auth
  href: https://artifacts.apis.io/gather-ai/security/gather-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gather-ai-domain-security.yml
created: '2026-07-17'
description: Gather AI is a Physical AI platform for logistics that gives warehouses dock-to-dock inventory visibility. Cameras mounted on autonomous drones and forklifts capture inventory, and computer vision extracts structured data (LPNs, UPCs, lot codes, and free text) from the imagery. Its Sage AI engine analyzes operations and surfaces prioritized actions before each shift, while automated Workflows route tasks to the right personnel across integrated systems. The plug-and-play solution deploys in hours alongside existing warehouse management systems, serving manufacturing, healthcare, food & beverage, retail, and 3PL operations. Surfaced as a portfolio company of bain-capital-ventures and bloomberg-beta.
image: https://framerusercontent.com/assets/VgCtHARrLOCo3fZVTsH46rWn84.png
layout: provider
modified: '2026-07-19'
name: Gather AI
nav: Providers
network: true
overview: 'Gather AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Logistics, Warehouse Inventory, and Computer Vision.


  Gather AI''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gather-ai/gather-ai-2026-07-25T215459.png
security:
- kind: domain-security
  name: Gather AI Domain Security
  slug: gather-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gather-ai
tags:
- Company
- Physical AI
- Logistics
- Warehouse Inventory
- Computer Vision
- Drones
- Supply Chain
- Robotics
website: https://www.gather.ai/
---
