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
  href: https://artifacts.apis.io/agicinc/security/agicinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agicinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elephantech.com/en/
- group: company
  title: ''
  type: Blog
  url: https://elephantech.com/en/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://elephantech.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elephantech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elephantech.com/en/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://elephantech.com/en/inquiry/
coverage:
  checked: '2026-09-12'
  detail: Elephantech (the current name of AgIC Inc.) manufactures inkjet printing equipment, conductive materials and flexible printed circuit boards — physical goods — and its 64-page WordPress marketing site has no developer, API or reference section at all; every probed contract path redirects to the site root.
  evidence:
  - status: 302
    url: https://elephantech.com/openapi.json
  - status: 302
    url: https://elephantech.com/.well-known/agent-card.json
  - status: 302
    url: https://elephantech.com/llms.txt
  - status: 200
    url: https://elephantech.com/sitemap.xml
  - status: 200
    url: https://elephantech.com/en/
  reason: not-a-software-company
  state: none
created: '2026-09-12'
description: Elephantech Inc. (founded January 2014 in Tokyo as AgIC Inc., renamed Elephantech in September 2017) develops, manufactures and sells precision metal inkjet printing equipment, advanced conductive materials, and flexible printed circuit board products, including its SustainaCircuits multilayer PCB line and NeuralJet printing technology. The company positions itself as decarbonizing electronics manufacturing by replacing subtractive copper etching with additive inkjet deposition. It is a hardware and materials manufacturer with roughly 150 employees, headquartered at 4-3-8 Hatchobori, Chuo-ku, Tokyo; it publishes no developer program, public API, SDK or machine-readable API contract.
image: https://elephantech.com/cms/wp-content/uploads/2024/08/elephantech_corpweb_ptc_topview.png
layout: provider
modified: '2026-09-12'
name: Elephantech
nav: Providers
network: true
overview: 'Elephantech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Electronics, Hardware, and Printed Circuit Boards.


  Elephantech''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agicinc/agicinc-2026-10-11T093108.png
security:
- kind: domain-security
  name: Elephantech Domain Security
  slug: agicinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agicinc
tags:
- Company
- Manufacturing
- Electronics
- Hardware
- Printed Circuit Boards
- Materials
- Sustainability
- Japan
website: https://elephantech.com/en/
---
