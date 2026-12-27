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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sepiace provides a long‑term memory MCP server for AI agents. Documentation is at https://sepiace.io/docs and the API endpoint is https://hi.sepiace.io/api/v1/mcp (requires authentication).
  name: Sepiace MCP
  slug: sepiace-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sepiace-io/plans/sepiace-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sepiace-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sepiace-io/authentication/sepiace-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sepiace-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sepiace-io/llms/sepiace-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sepiace-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sepiace-io/well-known/sepiace-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sepiace-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sepiace-io/hosts/sepiace-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sepiace-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sepiace-io/vendors/sepiace-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sepiace-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/sepiace-io/packages/sepiace-io-packages.yml
  title: ''
  type: SDKs
  url: packages/sepiace-io-packages.yml
- group: build
  href: https://artifacts.apis.io/sepiace-io/packages/sepiace-io-packages.yml
  title: ''
  type: Packages
  url: packages/sepiace-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sepiace.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sepiace.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sepiace.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://sepiace.io/docs
- group: auth
  href: https://artifacts.apis.io/sepiace-io/security/sepiace-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sepiace-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sepiace.io/
created: '2026-11-24'
description: Sepiace provides a long‑term memory MCP server for AI agents, enabling Claude Code, Codex and other models to retain information across sessions. The platform offers benchmarked performance via KiokuBench, with higher recall and retention than built‑in model memory. It includes a free starter tier, pricing plans, and documentation for developers to integrate the service via simple API calls. Sepiace aims to improve AI agent continuity and user experience by storing user‑provided context securely and reliably.
image: https://sepiace.io/og/en.png
layout: provider
modified: '2026-11-24'
name: sepiace
nav: Providers
network: true
overview: 'sepiace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Memory, AI Agents, MCP, Servers, and Benchmarks.


  sepiace''s developer surface includes authentication, pricing, getting-started guide, and 11 more developer resources.'
plans:
- name: sepiace Plans Pricing
  plan_count: 2
  slug: sepiace-io-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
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
- kind: authentication
  name: sepiace Authentication
  slug: sepiace-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sepiace Domain Security
  slug: sepiace-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sepiace-io
tags:
- Memory
- AI Agents
- MCP
- Servers
- Benchmarks
website: https://sepiace.io/
---
