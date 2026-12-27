---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Veyra Money enabling AI agents to make payments with spend limits and approval workflows.
  name: Veyra Money API
  slug: veyra-money-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/veyra-money/plans/veyra-money-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veyra-money-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veyra-money/conventions/veyra-money-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/veyra-money-conventions.yml
- group: design
  href: https://artifacts.apis.io/veyra-money/conventions/veyra-money-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veyra-money-conventions.yml
- group: auth
  href: https://artifacts.apis.io/veyra-money/authentication/veyra-money-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veyra-money-authentication.yml
- group: agent
  href: https://artifacts.apis.io/veyra-money/llms/veyra-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veyra-money-llms.txt
- group: agent
  href: https://artifacts.apis.io/veyra-money/mcp/veyra-money-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veyra-money-mcp.yml
- group: other
  href: https://artifacts.apis.io/veyra-money/hosts/veyra-money-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veyra-money-hosts.yml
- group: other
  href: https://artifacts.apis.io/veyra-money/vendors/veyra-money-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veyra-money-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veyra.money/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veyra.money/privacy
- group: start
  title: ''
  type: Login
  url: https://veyra.money/login
- group: auth
  href: https://artifacts.apis.io/veyra-money/security/veyra-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veyra-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veyra.money/
- group: docs
  title: ''
  type: Documentation
  url: https://veyra.money/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://veyra.money/pricing
- group: operate
  title: ''
  type: Support
  url: https://veyra.money/help
- group: start
  title: ''
  type: GettingStarted
  url: https://veyra.money/guides
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are rendered client‑side JavaScript, no machine‑readable OpenAPI/AsyncAPI spec found.
  evidence:
  - status: 200
    url: https://veyra.money/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Veyra provides a platform that enables AI agents to make payments with built‑in spend limits and approval workflows. Users can set per‑payment and daily caps, approve larger transactions manually, and integrate a single MCP URL into their client. The service sits above wallets and exchanges, ensuring agents never handle private keys while giving developers granular control over AI‑driven financial actions.
image: https://veyra.money/opengraph-image?832e2fbbe8ae6482
layout: provider
mcp_servers:
- description: Remote MCP server at veyra.money.
  name: Veyra MCP Server
  slug: veyra-money-mcp-yml
modified: '2026-11-28'
name: Veyra
nav: Providers
network: true
overview: 'Veyra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, AI Agents, and Spend Limits.


  Veyra''s developer surface includes authentication, documentation, pricing, support, getting-started guide, and 12 more developer resources.'
plans:
- name: Veyra Plans Pricing
  plan_count: 3
  slug: veyra-money-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 25.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Veyra Authentication
  slug: veyra-money-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Veyra Domain Security
  slug: veyra-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veyra-money
tags:
- Payments
- AI Agents
- Spend Limits
website: https://veyra.money/
---
