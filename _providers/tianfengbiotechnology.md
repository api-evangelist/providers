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
- group: agent
  href: https://artifacts.apis.io/tianfengbiotechnology/llms/tianfengbiotechnology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tianfengbiotechnology-llms.txt
- group: other
  href: https://artifacts.apis.io/tianfengbiotechnology/hosts/tianfengbiotechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tianfengbiotechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/tianfengbiotechnology/vendors/tianfengbiotechnology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tianfengbiotechnology-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.taxol.com.cn/news/6.html
- group: auth
  href: https://artifacts.apis.io/tianfengbiotechnology/security/tianfengbiotechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tianfengbiotechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taxol.com.cn/
- group: company
  title: ''
  type: Website
  url: https://tianfengglobal.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.taxol.com.cn/aboutus/4.html
- group: operate
  title: ''
  type: Support
  url: https://www.taxol.com.cn/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.taxol.com.cn/news.html
- group: company
  title: ''
  type: Careers
  url: https://www.taxol.com.cn/Recruitment.html
coverage:
  checked: '2026-12-25'
  detail: Shenyang Tianfeng Bio-Pharm is a phospholipid/lecithin manufacturer whose two sites (www.taxol.com.cn and the WordPress site tianfengglobal.com) link no developer portal, API docs or spec; the only machine surface is the stock WordPress /wp-json/ index of the marketing site, not a product API.
  evidence:
  - status: 200
    url: https://www.taxol.com.cn/
  - status: 200
    url: https://tianfengglobal.com/
  - status: 403
    url: https://www.taxol.com.cn/openapi.json
  - status: 200
    url: https://tianfengglobal.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Shenyang Tianfeng Bio-Pharm (沈阳天峰生物制药有限公司, Shenyang Tianfeng Biological Pharmaceutical Co., Ltd.) is a national high-tech enterprise founded in 2005 in the Shenyang Economic and Technological Development Zone, Liaoning, China. It researches and manufactures high-end natural phospholipids, bio-transformed phospholipids and phospholipid application technology: pharmaceutical-excipient soybean and egg-yolk lecithin for injection, food-grade soybean and sunflower phospholipids, phosphatidylserine, glycerophosphorylcholine (GPC), hydrogenated soy phospholipids and cosmetic phospholipids. The company holds ISO 9001, FSSC 22000, Kosher and Halal certifications. It publishes no public API; this record was surfaced via the API Evangelist secondary-market harvest backlog.'
image: https://tianfengglobal.com/wp-content/uploads/2026/05/cropped-lgoo-%E9%80%8F%E6%98%8E-192x192.png
layout: provider
modified: '2026-12-25'
name: Shenyang Tianfeng Bio-Pharm
nav: Providers
network: true
overview: 'Shenyang Tianfeng Bio-Pharm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Phospholipids, and Lecithin.


  Shenyang Tianfeng Bio-Pharm''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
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
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shenyang Tianfeng Bio-Pharm Domain Security
  slug: tianfengbiotechnology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tianfengbiotechnology
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Phospholipids
- Lecithin
- Pharmaceutical Excipients
- Nutraceuticals
- China
website: https://www.taxol.com.cn/
---
