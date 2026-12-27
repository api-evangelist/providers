---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: InsiderAlpha provides an API for insider trading data as documented in the MCP docs.
  name: InsiderAlpha API
  slug: insideralpha-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/insideralpha-ai/plans/insideralpha-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insideralpha-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/insideralpha-ai/authentication/insideralpha-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insideralpha-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/insideralpha-ai/llms/insideralpha-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insideralpha-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/insideralpha-ai/well-known/insideralpha-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insideralpha-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/insideralpha-ai/well-known/insideralpha-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insideralpha-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/insideralpha-ai/hosts/insideralpha-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insideralpha-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/insideralpha-ai/vendors/insideralpha-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insideralpha-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insideralpha.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://insideralpha.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insideralpha.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://insideralpha.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://insideralpha.ai/news
- group: start
  title: ''
  type: Login
  url: https://insideralpha.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://insideralpha.ai/docs/mcp
- group: auth
  href: https://artifacts.apis.io/insideralpha-ai/security/insideralpha-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insideralpha-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insideralpha-ai/security/insideralpha-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insideralpha-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insideralpha.ai/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.insideralpha.ai/openapi.json
  - status: 404
    url: https://api.insideralpha.ai/openapi.yaml
  - status: 404
    url: https://api.insideralpha.ai/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InsiderAlpha provides free, searchable data on SEC Form 4 insider trades and daily trading plans. Users can explore insider buying and selling activity, view company and insider profiles, and access Form 144 and 8‑K filings. The platform aggregates and ranks insider transactions to help investors track market moves and conduct research, offering a comprehensive view of insider activity across public companies.
image: https://insideralpha.ai/og-image.png
layout: provider
modified: '2026-11-12'
name: InsiderAlpha
nav: Providers
network: true
overview: 'InsiderAlpha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insider Trading Data, SEC Filings, and Market Research.


  InsiderAlpha''s developer surface includes authentication, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: InsiderAlpha Plans Pricing
  plan_count: 3
  slug: insideralpha-ai-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.6
      score: 29.1
      weight: 0.15
    base: 25.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insideralpha-ai/insideralpha-ai-2026-12-08T220717.png
security:
- kind: authentication
  name: InsiderAlpha Authentication
  slug: insideralpha-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InsiderAlpha Domain Security
  slug: insideralpha-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InsiderAlpha Vulnerability Disclosure
  slug: insideralpha-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: insideralpha-ai
tags:
- Insider Trading Data
- SEC Filings
- Market Research
website: https://insideralpha.ai/
---
