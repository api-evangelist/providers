---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST and MCP surface for preflight402. GET /preflight?url= returns a trust-preview.v1 verdict for an x402 or MPP payment endpoint (health, TLS, 402 handshake, price, ERC-8004 identity and Sybil-filter
  name: preflight402 API
  slug: preflight402-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/ironshell-io/rate-limits/ironshell-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ironshell-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ironshell-io/plans/ironshell-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironshell-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ironshell-io/mcp/ironshell-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ironshell-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ironshell-io/hosts/ironshell-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ironshell-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironshell-io/vendors/ironshell-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ironshell-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ironshell-io/security/ironshell-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironshell-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ironshell.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/duskwire/preflight402#readme
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/duskwire/preflight402
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duskwire
- group: commercial
  title: ''
  type: License
  url: https://github.com/duskwire/preflight402/blob/main/LICENSE
created: '2026-12-25'
description: preflight402 is a free trust and health preflight service for the x402 agent-payment economy, published under the ironshell.io namespace in the official MCP Registry (io.ironshell/preflight402) and developed in the DuskWire GitHub organization. Given a paid endpoint URL it probes liveness, TLS, the HTTP 402 payment handshake (x402 v1/v2 and MPP detection), price sanity, ERC-8004 identity binding and Sybil-filtered on-chain reputation, and returns a single trust-preview.v1 verdict of proceed, caution or avoid, over REST and as a remote MCP tool. No wallet, key or charge is required.
image: https://avatars.githubusercontent.com/u/270809525?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at preflight402.ironshell.io; 1 tool listed.
  name: preflight402 MCP server
  slug: preflight402
modified: '2026-12-25'
name: preflight402
nav: Providers
network: true
overview: 'preflight402 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, x402, Agentic Payments, MCP, and Trust.


  preflight402''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: preflight402 Plans Pricing
  plan_count: 1
  slug: ironshell-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: preflight402 Rate Limits
  slug: ironshell-io-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: preflight402 Domain Security
  slug: ironshell-io-domain-security
  summary_line: TLSv1.3
slug: ironshell-io
tags:
- Company
- x402
- Agentic Payments
- MCP
- Trust
- Reputation
- Payments
- Security
website: https://ironshell.io/
---
