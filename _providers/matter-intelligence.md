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
- group: company
  title: ''
  type: Website
  url: https://www.matter.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matter.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matter-intelligence
- group: auth
  href: https://artifacts.apis.io/matter-intelligence/security/matter-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matter-intelligence-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/matter-intelligence/plans/matter-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matter-intelligence-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/matter-intelligence/llms/matter-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matter-intelligence-llms.txt
- group: other
  href: https://artifacts.apis.io/matter-intelligence/privacy/matter-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matter-intelligence-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: Matter Intelligence is a pre-launch ultraspectral sensing company whose entire public surface is a seven-page Webflow marketing site plus an Early Access Typeform; no api./docs./developer. subdomain of matter.com resolves at all and every spec and /.well-known/ path on www.matter.com returns 404.
  evidence:
  - status: 404
    url: https://www.matter.com/openapi.json
  - status: 404
    url: https://www.matter.com/.well-known/api-catalog
  - status: 404
    url: https://www.matter.com/.well-known/agent-card.json
  - status: 200
    url: https://www.matter.com/sitemap.xml
  - status: 200
    url: https://github.com/matter-intelligence
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'Matter Intelligence is a California-based remote sensing and physical-AI company founded in 2024 by former NASA Jet Propulsion Laboratory engineers Vishnu Sridhar and Thomas Chrien with former Caltech scientist Nathan Stein. The company builds ultraspectral imaging sensors that capture roughly 2,000 spectral bands from deep ultraviolet through thermal infrared — enough to read the molecular chemistry of a surface rather than only its color — and pairs them with Large Geospatial Models that reason over that data. Its sensors are designed for satellites, aircraft, drones and robots, and its first satellite, EARTH-1, is intended to deliver sub-meter hyperspectral and thermal imaging and to build a global encyclopedia of Earth''s material composition. Target applications named on its site include mining and mineral exploration, agriculture, insurance and risk, infrastructure monitoring, emissions and methane detection, and defense ISR. The company emerged from stealth in October
  2024 with a $12M seed round led by Lowercarbon Capital, with Toyota Ventures, Pear VC, E2MC and Mark Cuban participating. As of this profile it is pre-launch and pre-product: matter.com is a marketing site with an Early Access request form, and Matter Intelligence publishes no public API, developer portal, documentation, SDK or machine-readable contract of any kind.'
image: https://www.matter.com/images/cdn/opengraph.jpg
layout: provider
modified: '2026-08-25'
name: Matter Intelligence
nav: Providers
network: true
overview: Matter Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Remote Sensing, Earth Observation, Hyperspectral Imaging, and Geospatial.
plans:
- name: Matter Intelligence Plans Pricing
  plan_count: 0
  slug: matter-intelligence-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.56
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matter-intelligence/matter-intelligence-2026-09-02T150443.png
security:
- kind: domain-security
  name: Matter Intelligence Domain Security
  slug: matter-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matter-intelligence
tags:
- Company
- Remote Sensing
- Earth Observation
- Hyperspectral Imaging
- Geospatial
- Satellite Imagery
- Sensors
- Artificial Intelligence
- Climate
- Aerospace
website: https://www.matter.com/
---
