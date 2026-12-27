---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://spacemaker.ai'', ''status'': 301, ''note'': ''declared website redirects to https://www.autodesk.com/products/forma/overview — a different registrable domain (spacemaker.ai -> autodesk.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/spacemaker/security/spacemaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacemaker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://spacemaker.ai
- group: other
  title: Autodesk Forma
  type: SuccessorProduct
  url: https://www.autodesk.com/products/forma/overview
created: '2026-07-17'
description: Spacemaker was a Norwegian proptech startup (founded 2016 in Oslo) that built cloud-based, AI-assisted generative design software for early-stage real estate and urban site planning, letting architects, developers, and urban planners rapidly explore massing, sunlight, wind, noise, and view analyses to optimize buildable sites. Backed by investors including Northzone, Spacemaker was acquired by Autodesk in November 2020 (reported ~$240M) and its technology was continued and rebranded as Autodesk Forma. The standalone spacemaker.ai domain now permanently (301) redirects to the Autodesk Forma product page, so there is no longer an independent Spacemaker developer portal, API, or documentation surface; developer/API access is provided through Autodesk Forma and the broader Autodesk Platform Services ecosystem.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spacemaker.png
layout: provider
modified: '2026-07-21'
name: Spacemaker
nav: Providers
network: true
overview: Spacemaker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Real Estate, PropTech, and Architecture.
random_paper: 12
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spacemaker/spacemaker-2026-09-02T160339.png
security:
- kind: domain-security
  name: Spacemaker Domain Security
  slug: spacemaker-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spacemaker
tags:
- Company
- Enterprise
- Real Estate
- PropTech
- Architecture
- Urban Planning
- Artificial Intelligence
- Generative Design
- Autodesk
website: http://spacemaker.ai
---
