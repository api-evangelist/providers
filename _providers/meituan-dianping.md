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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api-open-cater.meituan.com
  baseurl_source: declared
  description: Meituan-Dianping API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Meituan-Dianping API
  slug: meituan-dianping-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/meituan-dianping/rules/meituan-dianping-rules.yml
  title: ''
  type: Spectral
  url: rules/meituan-dianping-rules.yml
- group: design
  href: https://artifacts.apis.io/meituan-dianping/vocabulary/meituan-dianping-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meituan-dianping-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meituan-dianping/conformance/meituan-dianping-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meituan-dianping-conformance.yml
- group: other
  href: https://artifacts.apis.io/meituan-dianping/hosts/meituan-dianping-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meituan-dianping-hosts.yml
- group: build
  href: https://artifacts.apis.io/meituan-dianping/packages/meituan-dianping-packages.yml
  title: ''
  type: SDKs
  url: packages/meituan-dianping-packages.yml
- group: build
  href: https://artifacts.apis.io/meituan-dianping/packages/meituan-dianping-packages.yml
  title: ''
  type: Packages
  url: packages/meituan-dianping-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.meituan.com/public-welfare/playground
- group: company
  title: ''
  type: Newsroom
  url: https://www.meituan.com/news
- group: start
  title: ''
  type: Login
  url: https://isp.meituan.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://developer.meituan.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meituan
- group: auth
  href: https://artifacts.apis.io/meituan-dianping/security/meituan-dianping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meituan-dianping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meituan.com/
coverage:
  checked: '2026-12-16'
  detail: Developer documentation is rendered via JavaScript and provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://open.meituan.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Meituan-Dianping (美团) is a leading Chinese technology retail company that operates a platform integrating food delivery, consumer services, travel, and local commerce. Founded in 2010, it pursues a “Retail + Technology” strategy to help people eat better and live better, leveraging digital upgrades across demand and supply sides. The company runs popular apps such as Meituan, Dianping, and Meituan Waimai, serving millions of merchants and consumers across China. It emphasizes social responsibility, algorithm transparency, and courier protection, as reflected in its corporate social responsibility pages and investor relations.
image: https://p0.meituan.net/smartvenus/519f64f1d51d8470ecad1f9b5fce83591696.png
layout: provider
modified: '2026-12-15'
name: Meituan-Dianping
nav: Providers
network: true
overview: 'Meituan-Dianping is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Consumer Services, Technology, and China.


  The Meituan-Dianping catalog on APIs.io includes 1 Spectral governance ruleset.


  Meituan-Dianping''s developer surface includes sandbox, documentation, and 11 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Meituan-Dianping API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: meituan-dianping-rules
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meituan-Dianping Domain Security
  slug: meituan-dianping-domain-security
  summary_line: TLSv1.2 · DMARC
slug: meituan-dianping
tags:
- Company
- Food Delivery
- Consumer Services
- Technology
- China
website: https://www.meituan.com/
---
