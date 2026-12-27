---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
  href: https://artifacts.apis.io/agentpay-shop/hosts/agentpay-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentpay-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentpay-shop/vendors/agentpay-shop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentpay-shop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentpay-shop/security/agentpay-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentpay-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/up2itnow0822/agentpay-mcp
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the provider's API host.
  evidence:
  - status: 404
    url: https://api.agentpay.shop/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: AgentPay Shop provides a non-custodial payment layer for AI agents, enabling multi-chain wallets, spending limits, and machine-to-machine transactions. Their platform supports autonomous agents to manage crypto payments securely, with patented technology and integration via the AgentPay MCP Server.
layout: provider
modified: '2026-10-30'
name: agentpay-shop
nav: Providers
network: true
overview: agentpay-shop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Cryptocurrency, Artificial Intelligence, Non-custodial, and AgentPay.
random_paper: 24
rate_limits:
- limit_count: 1
  name: agentpay-shop Rate Limits
  slug: agentpay-shop-rate-limits
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.75
      facet: regulatory
      mean: 19.5
      score: 1.2
      weight: 0.15
    base: 7.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentpay-shop/agentpay-shop-2026-12-08T091800.png
security:
- kind: authentication
  name: agentpay-shop Authentication
  slug: agentpay-shop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: agentpay-shop Domain Security
  slug: agentpay-shop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentpay-shop
tags:
- Payments
- Cryptocurrency
- Artificial Intelligence
- Non-custodial
- AgentPay
---
