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
  href: https://artifacts.apis.io/forgame/security/forgame-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forgame-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgame.com
- group: operate
  title: ''
  type: Support
  url: http://www.forgame.com/en_contact.html
created: '2026-07-17'
description: Forgame Holdings Limited (HKEX 00484) is a Hong Kong-listed technology holding company founded in 2009 and headquartered in Shenzhen, China. It operates across cloud/light gaming, fintech, electronic trade, and cloud storage. Its web and mobile game publishing platform 91wan, run by PRC entity Guangzhou Weidong Internet Technology Co., Ltd., has distributed over 100 web games and attracted more than 200 million registered players. In 2016 the group obtained an internet micro-lending (fintech) license in the PRC, and since 2019 has explored e-sports and virtual-reality games. Forgame is tracked by API Evangelist as a portfolio company of Qiming Venture Partners; no public developer API or documentation surface was found during enrichment.
image: http://www.forgame.com/img/upimages/favicon.ico
layout: provider
modified: '2026-07-19'
name: forgame
nav: Providers
network: true
overview: 'forgame is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Cloud Gaming, Web Games, and Mobile Games.


  forgame''s developer surface includes support and 2 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.92
  coverage:
    artifact_dirs: 2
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: forgame Domain Security
  slug: forgame-domain-security
  summary_line: DNSSEC
slug: forgame
tags:
- Company
- Gaming
- Cloud Gaming
- Web Games
- Mobile Games
- Fintech
- Esports
- China
website: https://forgame.com
---
