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
  href: https://artifacts.apis.io/hang-ten/security/hang-ten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hang-ten-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hang-ten/well-known/hang-ten-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hang-ten-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://hangten.ai
- group: company
  title: ''
  type: Blog
  url: https://hangten.ai/blog
- group: company
  title: ''
  type: Press
  url: https://hangten.ai/press
created: '2026-07-17'
description: Hang Ten Systems is an enterprise AI services company founded in 2026 and headquartered in Palo Alto, California. Led by co-founder and CEO Dr. Vishal Sikka (formerly CEO of Infosys and a member of SAP's executive board), the company helps large enterprises adopt AI to build, change, and run the software that runs their business at a fraction of the cost and time. Its AI-native delivery model combines agentic code generation, a reusable skills library, and deep domain expertise across SAP migrations, finance, HR, and new product development. Hang Ten raised a $32 million seed round led by Mayfield with strategic investment from Aramco Ventures, and counts Siemens Gamesa Renewable Energy and Fresenius among its early customers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hang-ten.png
layout: provider
modified: '2026-07-19'
name: Hang Ten
nav: Providers
network: true
overview: 'Hang Ten is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise Software, AI Services, and Consulting.


  Hang Ten''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 6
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hang-ten/hang-ten-2026-07-25T220622.png
security:
- kind: domain-security
  name: Hang Ten Domain Security
  slug: hang-ten-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hang-ten
tags:
- Company
- Artificial Intelligence
- Enterprise Software
- AI Services
- Consulting
- AI Agents
- SAP
website: https://hangten.ai
---
