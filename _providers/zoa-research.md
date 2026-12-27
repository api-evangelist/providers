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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/zoa-research/hosts/zoa-research-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zoa-research-hosts.yml
- group: other
  href: https://artifacts.apis.io/zoa-research/vendors/zoa-research-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zoa-research-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://zoaresearch.com/news
- group: auth
  href: https://artifacts.apis.io/zoa-research/security/zoa-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoa-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zoaresearch.com
- group: other
  title: ''
  type: Leadership
  url: https://zoaresearch.com/team
- group: operate
  title: ''
  type: Contact
  url: https://zoaresearch.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoaresearch
coverage:
  checked: '2026-12-24'
  detail: zoaresearch.com is a four-page site (home, team, news, contact) for a YC-backed forecasting lab whose models trade in-house; it links no docs, API or SDK, /docs and /llms.txt return 404, api.zoaresearch.com does not resolve, and its GitHub org holds only two forks.
  evidence:
  - status: 200
    url: https://zoaresearch.com/
  - status: 404
    url: https://zoaresearch.com/docs
  - status: 404
    url: https://zoaresearch.com/llms.txt
  - status: 200
    url: https://github.com/zoaresearch
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Zoa Research (ZOA) is a New York City AI lab, founded in 2024 and backed by Y Combinator (Summer 2024), that trains cross-domain quantitative and event forecasting models. It uses LLMs embedded in multi-agent optimization loops to automate the build-test-improve modeling cycle, and its models currently trade. It publishes no public API, developer documentation or SDK.
layout: provider
modified: '2026-12-24'
name: Zoa Research
nav: Providers
network: true
overview: Zoa Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Forecasting, Quantitative Finance, and Machine Learning.
random_paper: 20
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zoa Research Domain Security
  slug: zoa-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zoa-research
tags:
- Company
- Artificial Intelligence
- Forecasting
- Quantitative Finance
- Machine Learning
- Data Science
website: https://zoaresearch.com
---
