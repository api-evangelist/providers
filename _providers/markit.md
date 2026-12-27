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
  href: https://artifacts.apis.io/markit/security/markit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markittrade.com
- group: build
  title: Free HTS Code Classification Tool
  type: Tool
  url: https://markittrade.com/hts
created: '2026-07-17'
description: MarkIt is a Y Combinator (Fall 2025) startup based in Atlanta, GA building AI agents that automate international trade compliance workflows. The platform performs defensible HS and HTS tariff-code classification, OCR processing of shipping documents, tariff management, and customs issue resolution, with agents that work directly inside the tools trade professionals already use every day such as Excel, PDFs, and broker portals. MarkIt also publishes a free web-based HTS code classification tool at markittrade.com/hts. As of this enrichment pass MarkIt is an early-stage, landing-page-only product with no public developer API, SDK, documentation, or developer portal surface.
image: https://markittrade.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: MarkIt
nav: Providers
network: true
overview: 'MarkIt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trade Compliance, Customs, Tariff Classification, and HS Code.


  MarkIt''s developer surface includes tooling and 2 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 4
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/markit/markit-2026-07-25T230225.png
security:
- kind: domain-security
  name: MarkIt Domain Security
  slug: markit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markit
tags:
- Company
- Trade Compliance
- Customs
- Tariff Classification
- HS Code
- HTS Code
- Artificial Intelligence
- AI Agents
- International Trade
- Y Combinator
website: https://markittrade.com
---
