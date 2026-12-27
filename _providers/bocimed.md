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
  href: https://artifacts.apis.io/bocimed/security/bocimed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bocimed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.bocimed.com/
- group: company
  title: ''
  type: WebsiteEnglish
  url: http://en.bocimed.com/
- group: company
  title: ''
  type: About
  url: http://en.bocimed.com/index.php/List/2.html
- group: other
  title: ''
  type: Services
  url: http://en.bocimed.com/index.php/List/3.html
- group: company
  title: ''
  type: Blog
  url: http://en.bocimed.com/index.php/List/5.html
- group: operate
  title: ''
  type: Support
  url: http://en.bocimed.com/index.php/List/6.html
- group: company
  title: ''
  type: Careers
  url: http://en.bocimed.com/index.php/List/29.html
coverage:
  checked: '2026-08-08'
  detail: BociMed is a Shanghai pharmaceutical CRO/CDMO selling lab, drug-delivery, clinical and manufacturing services; its only web presence is a ThinkPHP marketing site in Chinese and English with no developer, API or documentation section, and every contract-discovery path (/openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt, /.well-known/*) returns a hard 404 on both hosts.
  evidence:
  - status: 200
    url: http://www.bocimed.com/
  - status: 200
    url: http://en.bocimed.com/
  - status: 404
    url: http://www.bocimed.com/openapi.json
  - status: 404
    url: http://en.bocimed.com/openapi.json
  - status: 404
    url: http://en.bocimed.com/.well-known/agent-card.json
  - status: 404
    url: http://en.bocimed.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/bocimed
  reason: not-a-software-company
  state: none
created: '2026-08-08'
description: 'Shanghai BociMed Pharmaceutical Research Co., Ltd. (上海博志研新药物研究有限公司) is a Chinese pharmaceutical CRO/CDMO founded in 2012 in the Zhangjiang Pharmaceutical Valley, Shanghai, with an R&D headquarters in Zhangjiang, a production base in Lingang, and a clinical subsidiary in Chengdu. BociMed offers small-molecule chemistry, CMC and process development, a portfolio of drug delivery technology platforms (oral, injectable, nasal, pulmonary, transdermal, ocular, implant, liposome and exosome), clinical research and SMO services, global regulatory registration consulting, and commercial API, intermediate and solid-dosage manufacturing. It is a laboratory and manufacturing services business rather than a software vendor: it publishes a marketing website in Chinese and English and no developer program, public API, SDK or machine-readable specification of any kind.'
layout: provider
modified: '2026-08-08'
name: BociMed
nav: Providers
network: true
overview: 'BociMed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Life Sciences, Contract Research Organization, and CDMO.


  BociMed''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.18
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bocimed/bocimed-2026-09-02T144932.png
security:
- kind: domain-security
  name: BociMed Domain Security
  slug: bocimed-domain-security
  summary_line: no transport/DNS hardening detected
slug: bocimed
tags:
- Company
- Pharmaceuticals
- Life Sciences
- Contract Research Organization
- CDMO
- Drug Delivery
- Clinical Research
- Manufacturing
- China
- Shanghai
website: http://www.bocimed.com/
---
