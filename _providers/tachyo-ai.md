---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tachyo-ai/mcp/tachyo-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tachyo-ai-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tachyo-ai/authentication/tachyo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tachyo-ai-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://access.tachyo.ai/status
- group: design
  href: https://artifacts.apis.io/tachyo-ai/lifecycle/tachyo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tachyo-ai-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/tachyo-ai/hosts/tachyo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tachyo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tachyo-ai/vendors/tachyo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tachyo-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tachyo.ai/dapp/login
- group: auth
  href: https://artifacts.apis.io/tachyo-ai/security/tachyo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tachyo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tachyo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tachyo.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tachyo.ai/getting-started/first-session
- group: operate
  title: ''
  type: Support
  url: https://docs.tachyo.ai/under-the-hood/what-we-dont-do
coverage:
  checked: '2026-10-29'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 0
    url: https://api.tachyo.ai/openapi.json
  - status: 404
    url: https://tachyo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Tachyo AI provides a smart‑money wallet scoring platform for memecoin traders across multiple blockchains. It grades over 720,000 wallets based on trade performance, offering detailed scores and analytics to help users assess token holders before investing. The service includes tools for token risk assessment, wallet tier classification, and market insights, targeting crypto enthusiasts and professional traders seeking data‑driven decisions.
image: https://tachyo.ai/home/og.png?v=4
layout: provider
modified: '2026-10-29'
name: tachyo-ai
nav: Providers
network: true
overview: 'tachyo-ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Analytics, Wallets, and Memecoin.


  tachyo-ai''s developer surface includes authentication, documentation, getting-started guide, support, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 51.7
    operational_transparency: 14.3
  previous_composite: 14.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tachyo-ai/tachyo-ai-2026-11-03T144300.png
security:
- kind: authentication
  name: tachyo-ai Authentication
  slug: tachyo-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tachyo-ai Domain Security
  slug: tachyo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tachyo-ai
tags:
- Company
- Cryptocurrency
- Analytics
- Wallets
- Memecoin
website: https://tachyo.ai/
---
