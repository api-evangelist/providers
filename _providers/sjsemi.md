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
  href: https://artifacts.apis.io/sjsemi/security/sjsemi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sjsemi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.sjsemi.com/
- group: company
  title: ''
  type: News
  url: https://en.sjsemi.com/about/23368/
- group: agent
  href: https://artifacts.apis.io/sjsemi/llms/sjsemi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sjsemi-llms.txt
coverage:
  checked: '2026-08-28'
  detail: SJSemi is a contract semiconductor manufacturer — a 12-inch MEOL bumping, wafer-test and advanced-packaging foundry — whose corporate site carries only HOME / ABOUT US / SERVICE / SCM / JOIN US / CONTACT US, with no developer, API, or customer-portal section anywhere on it, and whose hosts return 404 for /openapi.json, every /.well-known/ path, robots.txt and sitemap.xml.
  evidence:
  - status: 200
    url: https://en.sjsemi.com/
  - status: 404
    url: https://en.sjsemi.com/openapi.json
  - status: 404
    url: https://en.sjsemi.com/.well-known/agent-card.json
  - status: 404
    url: https://en.sjsemi.com/.well-known/api-catalog
  - status: 404
    url: https://www.sjsemi.com/robots.txt
  reason: not-a-software-company
  state: none
created: '2026-08-28'
description: SJSemi (SJSemiconductor (Jiangyin) Corp.) is a Chinese semiconductor Middle-End-Of-Line (MEOL) pure-play foundry and outsourced assembly and test (OSAT) provider, founded in 2014 as a joint venture between JCET and SMIC and headquartered in the Jiangyin High-Tech Industrial Development Zone, Jiangsu, with offices in Shanghai and Santa Clara, California. The company operates a 12-inch wafer bumping, wafer-level chip-scale packaging, chip probing and final-test line, and supplies advanced packaging and 3D multi-die integration services — Cu pillar, RDL, fan-out, TSV and silicon interposer 2.5D — into smartphone, 5G communications, high-performance computing, data-center and automotive electronics supply chains. It is a contract manufacturer of physical semiconductor packaging services and publishes no public developer program, API, or machine-readable interface contract.
layout: provider
modified: '2026-08-28'
name: SJSemi
nav: Providers
network: true
overview: 'SJSemi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Manufacturing, and Advanced Packaging.


  SJSemi''s developer surface includes product news and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sjsemi/sjsemi-2026-09-02T155707.png
security:
- kind: domain-security
  name: SJSemi Domain Security
  slug: sjsemi-domain-security
  summary_line: no transport/DNS hardening detected
slug: sjsemi
tags:
- Company
- Semiconductors
- Hardware
- Manufacturing
- Advanced Packaging
- Wafer Test
- OSAT
- China
website: https://en.sjsemi.com/
---
