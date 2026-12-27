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
- group: auth
  href: https://artifacts.apis.io/airforestry/security/airforestry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airforestry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airforestry.com
- group: company
  title: ''
  type: Blog
  url: https://airforestry.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airforestry.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://airforestry.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airforestry
- group: other
  href: https://artifacts.apis.io/airforestry/privacy/airforestry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airforestry-privacy-policy.yml
created: '2026-07-17'
description: AirForestry is a Swedish climate-technology company developing autonomous electric drones that perform forest thinning from the air. Its system pairs AI and computer vision for tree identification and selection with a lightweight aerial harvesting tool, letting a fleet of drones fell and extract trees without ground machinery. The result is forestry with zero soil compaction, no root damage and no machine tracks, higher operational efficiency, and lower emissions than conventional harvesters, while increasing forest growth and carbon sequestration. The company was surfaced as a portfolio company of Northzone and added to the API Evangelist network. It currently publishes a marketing and news presence but no public developer, API, or documentation surface.
image: https://airforestry.com/wp-content/uploads/sites/2/2025/09/Logotype-1.svg
layout: provider
modified: '2026-07-17'
name: Airforestry
nav: Providers
network: true
overview: 'Airforestry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Energy, Forestry, and Drones.


  Airforestry''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.2
      score: 4.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airforestry/airforestry-2026-07-25T195422.png
security:
- kind: domain-security
  name: Airforestry Domain Security
  slug: airforestry-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: airforestry
tags:
- Company
- Climate
- Energy
- Forestry
- Drones
- Autonomous
- Robotics
- Artificial Intelligence
- Sustainability
- Carbon
- Sweden
website: https://www.airforestry.com
---
