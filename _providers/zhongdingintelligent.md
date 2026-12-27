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
  href: https://artifacts.apis.io/zhongdingintelligent/hosts/zhongdingintelligent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zhongdingintelligent-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zhongdingintelligent/security/zhongdingintelligent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zhongdingintelligent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zdintegration.com/
- group: company
  title: ''
  type: About
  url: https://www.zdintegration.com/about/gong-si-jian-jie.htm
- group: operate
  title: ''
  type: Support
  url: https://www.zdintegration.com/contact/lian-xi-wo-men.htm
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/zhongdingintelligent
coverage:
  detail: EquityZen listing returned 403 to the pre-flight probe; the company's own site was located by web search (zdintegration.com, also linked from its Chinese site zdjc.cn) and its <title> and footer name Zhongding Intelligent (Wuxi) Technology Co., Ltd. No developer portal, documentation, API reference, terms or privacy pages are linked from the site.
  evidence:
  - status: 403
    url: https://equityzen.com/company/zhongdingintelligent
  - status: 200
    url: https://www.zdintegration.com/
  - status: 200
    url: http://www.zdjc.cn/
  - status: 200
    url: https://www.zdintegration.com/about/gong-si-jian-jie.htm
  - status: 200
    url: https://www.zdintegration.com/contact/lian-xi-wo-men.htm
  - status: 0
    url: http://www.zdwlsb.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: 'Zhongding Intelligent (Wuxi) Technology Co., Ltd. (中鼎智能（无锡）科技股份有限公司, formerly Wuxi Zhongding Integration Technology Co., Ltd.) is a Chinese provider of intelligent intralogistics and warehouse automation: automated three-dimensional (AS/RS) warehouses, conveying, de-palletizing and stacking, sorting and lifting equipment, plus warehouse management and control software, with production-line logistics solutions for new-energy lithium battery makers. It is a subsidiary of Noblelift Intelligent Equipment and has applied for a Hong Kong listing. The company publishes no public API or developer portal.'
image: https://www.zdintegration.com/upload/images/2026/10/28/6421e9395a13422898ac7728b0937338.png
layout: provider
modified: '2026-12-02'
name: Zhongding Intelligent
nav: Providers
network: true
overview: 'Zhongding Intelligent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Warehouse Automation, Intralogistics, Automated Storage And Retrieval, and Material Handling.


  Zhongding Intelligent''s developer surface includes support and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zhongding Intelligent Domain Security
  slug: zhongdingintelligent-domain-security
  summary_line: TLSv1.2
slug: zhongdingintelligent
tags:
- Company
- Warehouse Automation
- Intralogistics
- Automated Storage And Retrieval
- Material Handling
- Logistics Software
- Lithium Battery Manufacturing
- China
website: https://www.zdintegration.com/
---
