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
  href: https://artifacts.apis.io/inviscid-ai/security/inviscid-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inviscid-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inviscidai.com/
- group: other
  title: ''
  type: Company
  url: https://www.ycombinator.com/companies/inviscid-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inviscid-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/InviscidAI
- group: operate
  title: ''
  type: Support
  url: https://inviscidai.com/#contact
created: '2026-07-17'
description: Inviscid AI is a San Francisco-based startup (Y Combinator W2026) building physics-informed AI for real-time cooling and airflow simulation of buildings and industrial facilities. Its platform combines computational fluid dynamics (CFD) with physics-informed neural networks to run thermal digital twins up to 1000x faster than traditional CFD, ingesting live data from building management systems, meters, and IoT sensors to autonomously recommend HVAC setpoints and optimize airflow. Target facilities include data centers, offices, hospitals, and cold storage, where the company claims 30%+ energy savings and sub-90-day ROI. As of mid-2026 Inviscid AI is a pre-product-launch company with no public developer portal, API, SDKs, or OpenAPI surface; this profile tracks it as an API Evangelist network lead pending an external API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inviscid-ai.png
layout: provider
modified: '2026-07-19'
name: Inviscid AI
nav: Providers
network: true
overview: 'Inviscid AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Simulation, Digital Twin, and HVAC.


  Inviscid AI''s developer surface includes support and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 13.2
      score: 2.6
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inviscid-ai/inviscid-ai-2026-10-11T105829.png
security:
- kind: domain-security
  name: Inviscid AI Domain Security
  slug: inviscid-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inviscid-ai
tags:
- Company
- Artificial Intelligence
- Simulation
- Digital Twin
- HVAC
- Energy
- Data Center
- Sustainability
- IoT
website: https://inviscidai.com/
---
