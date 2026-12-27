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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zopsmart.com/
- group: agent
  href: https://artifacts.apis.io/zopsmart/llms/zopsmart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zopsmart-llms.txt
- group: other
  href: https://artifacts.apis.io/zopsmart/hosts/zopsmart-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zopsmart-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zopsmart/security/zopsmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zopsmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zopsmart.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zopsmart.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zopsmart
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zopsmart.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: ZopSmart sells its retail commerce platform to enterprises through a contact form; www.zopsmart.com, its sitemap and llms.txt name no API, developer docs or pricing, docs.zopsmart.com is a login-gated internal Outline team knowledge base, dashboard.zopsmart.com is the customer platform console, and its GitHub org holds only Go framework and workflow repos.
  evidence:
  - status: 200
    url: https://www.zopsmart.com/
  - status: 200
    url: https://www.zopsmart.com/llms.txt
  - status: 200
    url: https://www.zopsmart.com/sitemap.xml
  - status: 200
    url: https://docs.zopsmart.com/
  - status: 200
    url: https://dashboard.zopsmart.com/
  - status: 404
    url: https://www.zopsmart.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'ZopSmart is a B2B retail commerce technology company, operated by Raramuri Technology Private Limited and backed by Accel, that provides end-to-end omni-channel solutions for large retailers and Fortune 500 brands from Bengaluru and Noida: website and mobile apps, marketing, operations management, scan and go, logistics, click and collect, analytics and customer support, built as cloud-native microservice platforms. It publishes no public API or developer program.'
image: https://zopsmart.com/og-image.jpg
layout: provider
modified: '2026-12-24'
name: ZopSmart
nav: Providers
network: true
overview: 'ZopSmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail commerce technology, E-Commerce, Logistics, Supply Chain, and Customer Service.


  ZopSmart''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: ZopSmart Plans Pricing
  plan_count: 0
  slug: zopsmart-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: ZopSmart Rate Limits
  slug: zopsmart-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZopSmart Domain Security
  slug: zopsmart-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zopsmart
tags:
- Retail commerce technology
- E-Commerce
- Logistics
- Supply Chain
- Customer Service
- Analytics
- Mobile App
- B2B technology
website: https://www.zopsmart.com/
---
