---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: API for PreVibe platform, providing research data and MCP services.
  name: PreVibe API
  slug: previbe-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/previbe-io/plans/previbe-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/previbe-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/previbe-io/well-known/previbe-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/previbe-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/previbe-io/hosts/previbe-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/previbe-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://previbe.io/docs/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://previbe.io/docs/privacy
- group: start
  title: ''
  type: Login
  url: https://previbe.io/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://previbe.io/changelog
- group: auth
  href: https://artifacts.apis.io/previbe-io/security/previbe-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/previbe-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://previbe.io/
- group: docs
  title: ''
  type: Documentation
  url: https://previbe.io/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://previbe.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://previbe.io/learn
coverage:
  checked: '2026-11-21'
  detail: Documentation is HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://previbe.io/learn
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PreVibe provides AI‑powered market and product research for lean SaaS founders, turning weeks of research into minutes. The platform offers a research app and an MCP server to quickly validate ideas, analyze competitors, and discover market opportunities, helping founders make data‑driven decisions without extensive manual effort.
image: https://previbe.io/api/og?v=2
layout: provider
modified: '2026-11-21'
name: PreVibe
nav: Providers
network: true
overview: 'PreVibe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Artificial Intelligence, Market Research, Product Discovery, and Startups.


  PreVibe''s developer surface includes changelog, documentation, pricing, getting-started guide, and 8 more developer resources.'
plans:
- name: PreVibe Plans Pricing
  plan_count: 3
  slug: previbe-io-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PreVibe Domain Security
  slug: previbe-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: previbe-io
tags:
- Software-as-a-Service
- Artificial Intelligence
- Market Research
- Product Discovery
- Startups
website: https://previbe.io/
---
