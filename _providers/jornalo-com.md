---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Jornalo provides an automated trading journal but does not expose a public API for external integration.
  name: Jornalo API
  slug: api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/jornalo-com/plans/jornalo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jornalo-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/jornalo-com/authentication/jornalo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jornalo-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/jornalo-com/llms/jornalo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jornalo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jornalo-com/well-known/jornalo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jornalo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jornalo-com/hosts/jornalo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jornalo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jornalo-com/vendors/jornalo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jornalo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jornalo.com/en/legal/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jornalo.com/en/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://jornalo.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://jornalo.com/en/auth/login
- group: company
  title: ''
  type: Blog
  url: https://jornalo.com/en/blog
- group: auth
  href: https://artifacts.apis.io/jornalo-com/security/jornalo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jornalo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jornalo.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jornalo.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-13'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite accessible documentation.
  evidence:
  - status: 200
    url: https://jornalo.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Jornalo provides an automated trading journal for NinjaTrader users and prop firm traders. It syncs trades automatically, tracks prop firm rules, and offers real‑time analytics across 15+ metrics. Users can import CSV exports, view interactive dashboards, and benefit from a free forever plan or a 14‑day Pro trial without a credit card. The platform aims to help traders monitor performance, manage risk, and improve their edge across multiple prop firm accounts.
image: https://jornalo.com/en/opengraph-image/og?fd204504c70c926b
layout: provider
modified: '2026-11-13'
name: Jornalo
nav: Providers
network: true
overview: 'Jornalo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trading, Finance, Journals, Ninja Trader, and Prop Firms.


  Jornalo''s developer surface includes authentication, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Jornalo Plans Pricing
  plan_count: 2
  slug: jornalo-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.6
      score: 19.6
      weight: 0.15
    base: 21.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 21.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jornalo-com/jornalo-com-2026-12-08T222008.png
security:
- kind: authentication
  name: Jornalo Authentication
  slug: jornalo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jornalo Domain Security
  slug: jornalo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jornalo-com
tags:
- Trading
- Finance
- Journals
- Ninja Trader
- Prop Firms
website: https://jornalo.com/
---
