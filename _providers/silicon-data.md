---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    markdown_negotiation: true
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
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for listing individual GPU benchmark rows with scoreboard performance tiers from Silicon Data.
  name: GPU Index API
  slug: gpu-index-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/silicon-data/well-known/silicon-data-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silicon-data-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/silicon-data/plans/silicon-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silicon-data-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://silicondata.com/disclosure-policy.txt
- group: auth
  href: https://artifacts.apis.io/silicon-data/authentication/silicon-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silicon-data-authentication.yml
- group: agent
  href: https://artifacts.apis.io/silicon-data/llms/silicon-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silicon-data-llms.txt
- group: other
  href: https://artifacts.apis.io/silicon-data/a2a/silicon-data-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/silicon-data-a2a.yml
- group: auth
  href: https://artifacts.apis.io/silicon-data/well-known/silicon-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silicon-data-security.txt
- group: auth
  href: https://artifacts.apis.io/silicon-data/well-known/silicon-data-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silicon-data-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/silicon-data/well-known/silicon-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silicon-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/silicon-data/hosts/silicon-data-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/silicon-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/silicon-data/vendors/silicon-data-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/silicon-data-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.silicondata.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.silicondata.com/media
- group: company
  title: ''
  type: Blog
  url: https://www.silicondata.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.silicondata.com\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.silicondata.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/silicon-data/security/silicon-data-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silicon-data-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/silicon-data/security/silicon-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silicon-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silicondata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silicondata.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silicondata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silicondata.com/privacy-policy
coverage:
  checked: '2026-12-21'
  detail: Docs are publicly accessible but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found.
  evidence:
  - status: error
    url: https://docs.silicondata.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Silicon Data provides comprehensive GPU performance and pricing data, offering indices for various GPU models, token usage, and memory metrics. Their platform delivers real-time benchmarks, predictive pricing intelligence, and carbon impact insights for AI data centers, serving investors, analysts, and technology providers with actionable market data.
image: https://www.silicondata.com/assets/brand/og-image.png
layout: provider
modified: '2026-12-21'
name: Silicon Data
nav: Providers
network: true
overview: 'Silicon Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GPU pricing, Compute market data, Financial Institutions, Data Center, and AI Infrastructure.


  Silicon Data''s developer surface includes authentication, pricing, engineering blog, API reference, documentation, and 17 more developer resources.'
plans:
- name: Silicon Data Plans Pricing
  plan_count: 3
  slug: silicon-data-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 27.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.8
    operational_transparency: 9.5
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
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Silicon Data Authentication
  slug: silicon-data-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Silicon Data Domain Security
  slug: silicon-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Silicon Data Vulnerability Disclosure
  slug: silicon-data-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: silicon-data
tags:
- GPU pricing
- Compute market data
- Financial Institutions
- Data Center
- AI Infrastructure
- Benchmarking
website: https://www.silicondata.com
---
