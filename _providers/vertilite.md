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
- group: other
  href: https://artifacts.apis.io/vertilite/hosts/vertilite-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vertilite-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vertilite/security/vertilite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertilite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vertilite.com/
- group: company
  title: ''
  type: About
  url: https://www.vertilite.com/p/about.html
- group: operate
  title: ''
  type: Support
  url: https://www.vertilite.com/ContactUs.html
- group: company
  title: ''
  type: Blog
  url: https://www.vertilite.com/NewsEvents.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vertilite.com/p/terms.html
- group: company
  title: ''
  type: Careers
  url: https://www.vertilite.com/JoinUs.html
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/vertilite
coverage:
  checked: '2026-12-24'
  detail: Vertilite (纵慧芯光) makes VCSEL laser chips; www.vertilite.com links only product, application, news, careers and contact pages, with no developer, API, SDK or documentation link, and contract discovery on www.vertilite.com and api.vertilite.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.vertilite.com/
  - status: 200
    url: https://www.vertilite.com/products.html
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Vertilite (纵慧芯光, Vertilite Co., Ltd.) is a semiconductor company that designs and manufactures high-power and high-speed VCSEL (vertical-cavity surface-emitting laser) chips and solutions for automotive LiDAR and sensing, consumer 3D sensing and datacom optical interconnects. Founded in 2015 by former Stanford University lab mates and industry engineers, it is headquartered in Changzhou, Jiangsu, China, where it operates its own FabX manufacturing facility. The company does not publish a public developer API.
image: https://www.vertilite.com/uploads/20211206/a98a0741d5b80365c687d2a483aaf99b.png
layout: provider
modified: '2026-12-24'
name: Vertilite
nav: Providers
network: true
overview: 'Vertilite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, VCSEL, Lasers, and Photonics.


  Vertilite''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vertilite Domain Security
  slug: vertilite-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: vertilite
tags:
- Company
- Semiconductors
- VCSEL
- Lasers
- Photonics
- LiDAR
- 3D Sensing
- Datacom
- Automotive
website: https://www.vertilite.com/
---
