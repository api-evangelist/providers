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
  href: https://artifacts.apis.io/uniontech/hosts/uniontech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uniontech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/uniontech/security/uniontech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniontech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uniontech.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://uosdn.uniontech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.uniontech.com/Documentation.html
- group: operate
  title: ''
  type: Support
  url: https://www.uniontech.com/Service-support.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.uniontech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.uniontech.com/Corporate-news.html
- group: operate
  title: ''
  type: Community
  url: https://www.chinauos.com/
- group: operate
  title: ''
  type: Forum
  url: https://bbs.chinauos.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uniontech.com/agreement/experience-cn.html
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/uniontech
created: '2026-12-24'
description: UnionTech (统信软件技术有限公司, UnionTech Software Technology Co., Ltd.) is a Chinese basic-software company, founded in 2019, whose stated mission is to build an operating system innovation ecosystem (打造操作系统创新生态). It develops the UnionTech OS (统信UOS) family of operating system products and applications, runs the UOS ecosystem community and official forum, a developer platform (UOSDN) with technical documentation, and a knowledge-sharing support platform. It is listed for pre-IPO secondary trading on EquityZen.
image: https://www.uniontech.com/statics/home/images/logo.png
layout: provider
modified: '2026-12-24'
name: UnionTech
nav: Providers
network: true
overview: 'UnionTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Operating System, Linux, Software, and China.


  UnionTech''s developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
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
    developer_ergonomics: 25.6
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UnionTech Domain Security
  slug: uniontech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uniontech
tags:
- Company
- Operating System
- Linux
- Software
- China
- Developer Platform
- Open Source Ecosystem
website: https://www.uniontech.com/
---
