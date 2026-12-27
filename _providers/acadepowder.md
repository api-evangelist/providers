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
  href: https://artifacts.apis.io/acadepowder/security/acadepowder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acadepowder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.acadepowder.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/acadepowder
coverage:
  checked: '2026-09-06'
  detail: 'Acade Powder makes metal powders, not software: www.acadepowder.com is a nine-page ASP.NET corporate brochure site in Chinese with product, news and contact pages only, its apex domain and every api./shop./oa. subdomain are NXDOMAIN, and /openapi.json, /swagger.json, /api-docs, /graphql, /developers and all seven /.well-known/ paths return the site''s 404 handler.'
  evidence:
  - status: 200
    url: http://www.acadepowder.com/
  - status: 404
    url: http://www.acadepowder.com/openapi.json
  - status: 404
    url: http://www.acadepowder.com/api-docs
  - status: 404
    url: http://www.acadepowder.com/graphql
  - status: 404
    url: http://www.acadepowder.com/developers
  - status: 404
    url: http://www.acadepowder.com/.well-known/api-catalog
  - status: 404
    url: http://www.acadepowder.com/.well-known/agent-card.json
  - status: 404
    url: http://www.acadepowder.com/llms.txt
  - status: 200
    url: https://api.github.com/search/repositories?q=acadepowder
  reason: not-a-software-company
  state: none
created: '2026-09-06'
description: Acade Powder is the English trading name of Suzhou Luxin New Material Technology Co., Ltd. (苏州鲁信新材料科技有限公司), a Chinese advanced-materials manufacturer founded in 2013 and headquartered at No. 512 Fangqiao Road, Xiangcheng District, Suzhou, Jiangsu, with metal-powder production bases in Henan, Anhui and Jiangsu. It develops, produces and sells metal powders for additive manufacturing (3D printing), powder metallurgy, metal injection moulding and laser cladding — superalloy, titanium, aluminium, copper, cobalt-chrome, mould steel, high-speed steel and soft-magnetic grades, plus custom powders — for aerospace, new energy, electronics, photovoltaic, shipbuilding and medical/dental customers. A private pre-IPO company traded on the EquityZen secondary marketplace, it is a materials manufacturer rather than a software vendor and publishes no developer program, API documentation, SDK or machine-readable API contract.
image: http://www.acadepowder.com/luxinui/img/A1.png
layout: provider
modified: '2026-09-06'
name: Acade Powder
nav: Providers
network: true
overview: Acade Powder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Materials, Advanced Materials, Metal Powder, and 3D Printing.
random_paper: 31
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 5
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.0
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
screenshot: https://apis.io/screenshots/acadepowder/acadepowder-2026-10-11T092510.png
security:
- kind: domain-security
  name: Acade Powder Domain Security
  slug: acadepowder-domain-security
  summary_line: DMARC
slug: acadepowder
tags:
- Company
- Materials
- Advanced Materials
- Metal Powder
- 3D Printing
- Powder Metallurgy
- Manufacturing
- Aerospace
- China
website: http://www.acadepowder.com/
---
