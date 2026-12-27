---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Opula platform (details not publicly documented)
  name: Opula API
  slug: opula-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/opula-io/plans/opula-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opula-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/opula-io/llms/opula-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opula-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/opula-io/well-known/opula-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opula-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/opula-io/hosts/opula-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opula-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/opula-io/vendors/opula-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opula-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opula.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opula.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://opula.io/pricing
- group: start
  title: ''
  type: Login
  url: https://opula.io/login
- group: company
  title: ''
  type: Blog
  url: https://opula.io/blog
- group: auth
  href: https://artifacts.apis.io/opula-io/security/opula-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opula-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opula.io/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI or other machine‑readable contract discovered despite public API reference page.
  evidence:
  - status: 0
    url: https://api.opula.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Opula provides a personal financial analyst platform that uses your own financial data to generate personalized investment insights, budgeting advice, and long‑term wealth projections. The service integrates with AI models like Claude and ChatGPT, offering free unlimited queries, no card required, and tools for tracking assets, liabilities, income, and spending. It aims to empower individuals to make data‑driven decisions about portfolio growth, retirement planning, and financial goals.
layout: provider
modified: '2026-11-20'
name: Opula
nav: Providers
network: true
overview: 'Opula is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Personal Finance, Artificial Intelligence, Investment, and Analytics.


  Opula''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Opula Plans Pricing
  plan_count: 1
  slug: opula-io-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opula Domain Security
  slug: opula-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opula-io
tags:
- Finance
- Personal Finance
- Artificial Intelligence
- Investment
- Analytics
- Company
website: https://opula.io/
---
