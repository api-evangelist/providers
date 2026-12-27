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
  href: https://artifacts.apis.io/powerniceintelligenttechnology/llms/powerniceintelligenttechnology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powerniceintelligenttechnology-llms.txt
- group: other
  href: https://artifacts.apis.io/powerniceintelligenttechnology/hosts/powerniceintelligenttechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powerniceintelligenttechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/powerniceintelligenttechnology/vendors/powerniceintelligenttechnology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/powerniceintelligenttechnology-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.powernice.com/news/3.html
- group: auth
  href: https://artifacts.apis.io/powerniceintelligenttechnology/security/powerniceintelligenttechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerniceintelligenttechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.powernice.com/
- group: operate
  title: ''
  type: Support
  url: https://www.powernice.com/support.html
- group: company
  title: ''
  type: Blog
  url: https://www.powernice.com/news/1.html
- group: operate
  title: ''
  type: Contact
  url: https://www.powernice.com/contact.html
coverage:
  checked: '2026-12-24'
  detail: Ningbo Powernice's sites (www.powernice.com and the gb/de/es/ru language subdomains) are a product catalog for linear actuators and dampers built on a hosted CMS whose only machine endpoints are the CMS's own /fwebapi/cms/lowcode content calls; no API docs, developer portal or published contract (OpenAPI, AsyncAPI, GraphQL, WSDL, proto) was found.
  evidence:
  - status: 200
    url: https://www.powernice.com/
  - status: 200
    url: https://www.powernice.com/support.html
  - status: 200
    url: https://gb.powernice.com/
  - status: 403
    url: https://www.powernice.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Powernice (Ningbo Powernice Intelligent Technology Co., Ltd., 宁波帕瓦莱斯智能科技有限公司) is a Chinese manufacturer founded in 2018 by linear actuator industry veterans. It researches, designs, produces, sells and services industrial-grade high-precision intelligent linear actuators and dampers, with applications including photovoltaic systems. No public developer API, documentation or developer portal was found on its websites.
image: https://omo-oss-image1.thefastimg.com/portal-saas/pg2024101618480382241/cms/image/3e74ddce-7067-4f8d-9d8e-2ebb868cb6c2.png?vf=B7gH3s
layout: provider
modified: '2026-12-24'
name: Powernice
nav: Providers
network: true
overview: 'Powernice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Linear Actuators, Dampers, and Industrial Automation.


  Powernice''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 39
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
    mcp: unknown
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
  name: Powernice Domain Security
  slug: powerniceintelligenttechnology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: powerniceintelligenttechnology
tags:
- Company
- Manufacturing
- Linear Actuators
- Dampers
- Industrial Automation
- Photovoltaics
- China
website: https://www.powernice.com/
---
