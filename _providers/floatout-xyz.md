---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 7.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Floatout Agentic Access
  operation_count: 3
  slug: floatout-xyz-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Unauthenticated read‑only data about platform share and builder fees.
  name: Floatout public data API
  slug: floatout-public-data-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/floatout-xyz/agentic-access/floatout-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/floatout-xyz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/floatout-xyz/plans/floatout-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/floatout-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/floatout-xyz/rules/floatout-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/floatout-xyz-rules.yml
- group: agent
  href: https://artifacts.apis.io/floatout-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/floatout-xyz/errors/floatout-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/floatout-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/floatout-xyz/conformance/floatout-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floatout-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/floatout-xyz/llms/floatout-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floatout-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/floatout-xyz/well-known/floatout-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floatout-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/floatout-xyz/hosts/floatout-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/floatout-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/floatout-xyz/vendors/floatout-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/floatout-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floatout.xyz/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://floatout.xyz/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/floatout
- group: docs
  title: ''
  type: APIReference
  url: https://docs.floatout.xyz/reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.floatout.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.floatout.trade
- group: auth
  href: https://artifacts.apis.io/floatout-xyz/security/floatout-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floatout-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://floatout.xyz/
created: '2026-11-08'
description: Floatout provides a white‑label decentralized exchange platform that lets businesses launch branded perpetual futures and prediction markets using Hyperliquid’s liquidity. No code is required and the service is free to start, with paid activation for revenue sharing. It offers customizable front‑ends, trader‑owned accounts, and support via email.
image: https://floatout.xyz/logo.png
layout: provider
modified: '2026-11-08'
name: Floatout
nav: Providers
network: true
overview: 'Floatout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, DeFi, White Label, Decentralized Exchange, and Cryptocurrency.


  The Floatout catalog on APIs.io includes 1 Spectral governance ruleset.


  Floatout''s developer surface includes pricing, API reference, documentation, and 15 more developer resources.'
plans:
- name: Floatout Plans Pricing
  plan_count: 4
  slug: floatout-xyz-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Floatout API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: floatout-xyz-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 20.6
      score: 17.4
      weight: 0.15
    base: 26.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/floatout-xyz/floatout-xyz-2026-12-08T205953.png
security:
- kind: domain-security
  name: Floatout Domain Security
  slug: floatout-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-platform-share
  slug: floatout-xyz-get-platform-share
  url: https://artifacts.apis.io/floatout-xyz/skills/floatout-xyz-get-platform-share.md
slug: floatout-xyz
tags:
- Finance
- DeFi
- White Label
- Decentralized Exchange
- Cryptocurrency
website: https://floatout.xyz/
---
