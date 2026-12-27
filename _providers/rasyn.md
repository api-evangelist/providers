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
- group: other
  href: https://artifacts.apis.io/rasyn/hosts/rasyn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rasyn-hosts.yml
- group: other
  href: https://artifacts.apis.io/rasyn/vendors/rasyn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rasyn-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rasyn/security/rasyn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rasyn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rasyn.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.rasyn.ai/research/
- group: start
  title: ''
  type: Login
  url: https://app.rasyn.ai/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rasynai
- group: other
  title: ''
  type: X
  url: https://x.com/rasyn_lab
coverage:
  checked: '2026-12-23'
  detail: Rasyn's site (www.rasyn.ai) offers only research pages, a booking link and a login-gated Marigold workspace at app.rasyn.ai; /docs/, /api/ and /llms.txt all 404, and its GitHub (rasyn-iris, MarigoldBench) and Hugging Face (datasets) hold research code and data with no API contract.
  evidence:
  - status: 200
    url: https://www.rasyn.ai/
  - status: 404
    url: https://www.rasyn.ai/docs/
  - status: 404
    url: https://www.rasyn.ai/api/
  - status: 404
    url: https://www.rasyn.ai/llms.txt
  - status: 200
    url: https://app.rasyn.ai/
  - status: 200
    url: https://github.com/rasynai
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rasyn is a San Francisco AI research lab backed by Y Combinator that teaches AI to understand chemistry. It builds the data, tools, evaluations and models for AI chemistry, including experiments designed to be read by a model, neural-operator models that learn material formulations function to function, and an Analyst Agent that answers analytical chemistry questions from raw instrument files. It publishes open-source agents and benchmarks on GitHub and datasets on Hugging Face, and runs a login-gated workspace app called Marigold; it does not publish a public developer API.
layout: provider
modified: '2026-12-23'
name: Rasyn
nav: Providers
network: true
overview: 'Rasyn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Chemistry, Materials Science, and Research.


  Rasyn''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Rasyn Plans Pricing
  plan_count: 0
  slug: rasyn-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Rasyn Rate Limits
  slug: rasyn-rate-limits
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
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
  name: Rasyn Domain Security
  slug: rasyn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rasyn
tags:
- Company
- Artificial Intelligence
- Chemistry
- Materials Science
- Research
- Scientific Computing
- Y Combinator
website: https://www.rasyn.ai/
---
