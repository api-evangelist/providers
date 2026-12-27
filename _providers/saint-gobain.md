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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/saint-gobain/security/saint-gobain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saint-gobain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saint-gobain/security/saint-gobain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saint-gobain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saint-gobain.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/saint-gobain
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Saint-Gobain
- group: other
  title: ''
  type: StockTicker
  url: https://www.boursorama.com/cours/1rPSGO/
- group: other
  title: ''
  type: Brand-CertainTeed
  url: https://www.certainteed.com
- group: other
  title: ''
  type: Brand-Norton
  url: https://www.nortonabrasives.com
- group: other
  title: ''
  type: Brand-Weber
  url: https://www.weber-saint-gobain.com
- group: other
  title: ''
  type: Brand-Placo
  url: https://www.placo.fr
- group: other
  title: ''
  type: Brand-ISOVER
  url: https://www.isover.com
created: 2026-05-23
description: Saint-Gobain is a French multinational corporation founded in 1665, headquartered in Courbevoie, France. It designs, manufactures, and distributes materials and solutions for the construction, mobility, healthcare, and industrial markets. The group operates through well-known brands including CertainTeed (North American roofing, insulation, gypsum), Norton (abrasives), Weber (mortars and facades), Placo (plasterboard, France), and ISOVER (insulation). Saint-Gobain trades on Euronext Paris under the ticker SGO and is a component of the CAC 40 and Euro Stoxx 50 indices. As a building materials and industrial manufacturer, Saint-Gobain operates no public developer program, API portal, or machine-readable surface. The GitHub organization at github.com/saint-gobain exists but hosts zero public repositories. Any digital integration with customers, distributors, or partners happens through private B2B channels (EDI, custom integrations, e-commerce portals for trade buyers) rather than
  a documented public API. This repo exists in the API Evangelist network as a placeholder record for the company — to mark that the surface area was assessed and found to be absent — rather than to catalog APIs.
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/saint-gobain/saint-gobain.png
layout: provider
modified: '2026-05-23'
name: Saint-Gobain
nav: Providers
network: true
overview: 'Saint-Gobain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Building Materials, Construction, Industrial Manufacturing, Insulation, and Glass.


  Saint-Gobain''s developer surface includes GitHub presence and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saint-Gobain Domain Security
  slug: saint-gobain-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Saint-Gobain Vulnerability Disclosure
  slug: saint-gobain-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: saint-gobain
tags:
- Building Materials
- Construction
- Industrial Manufacturing
- Insulation
- Glass
- Gypsum
- Abrasives
- Mortars
- Roofing
- Sustainable Construction
- CAC 40
- Multinational
website: https://www.saint-gobain.com
---
