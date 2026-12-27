---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for MetaMesh-UGA
  name: MetaMesh API
  slug: metamesh-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://metamesh-uga.dev/trust.html
- group: agent
  href: https://artifacts.apis.io/metamesh-uga-dev/llms/metamesh-uga-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metamesh-uga-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/metamesh-uga-dev/mcp/metamesh-uga-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/metamesh-uga-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/metamesh-uga-dev/well-known/metamesh-uga-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/metamesh-uga-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/metamesh-uga-dev/well-known/metamesh-uga-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metamesh-uga-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/metamesh-uga-dev/hosts/metamesh-uga-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metamesh-uga-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/metamesh-uga-dev/vendors/metamesh-uga-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metamesh-uga-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/metamesh-uga-dev/security/metamesh-uga-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/metamesh-uga-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/metamesh-uga-dev/security/metamesh-uga-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metamesh-uga-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metamesh-uga.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metamesh-uga.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://metamesh-uga.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metamesh-uga.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metamesh-uga.dev/privacy
coverage:
  checked: '2026-11-18'
  detail: API reference page returned JSON but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.metamesh-uga.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MetaMesh-UGA provides the Model Context Protocol (MCP) operating system, a serverless edge-native platform that aggregates, discovers, verifies, routes, and monetizes over 13,000 MCP tools. It offers a unified API endpoint for AI agents, built-in payments via Stripe and x402, and supports secure WASM execution on Cloudflare Workers. The service includes free tier access, pay‑per‑call pricing, and extensive tooling for developers to integrate AI agents at scale.
image: https://metamesh-uga.dev/og-image.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.metamesh-uga.dev.
  name: MetaMesh-UGA MCP Server
  slug: metamesh-uga-dev-mcp-yml
modified: '2026-11-18'
name: MetaMesh-UGA
nav: Providers
network: true
overview: 'MetaMesh-UGA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Serverless, Edge, and MCP.


  MetaMesh-UGA''s developer surface includes documentation, pricing, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metamesh-uga-dev/metamesh-uga-dev-2026-12-08T230910.png
security:
- kind: domain-security
  name: MetaMesh-UGA Domain Security
  slug: metamesh-uga-dev-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: MetaMesh-UGA Vulnerability Disclosure
  slug: metamesh-uga-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: metamesh-uga-dev
tags:
- Artificial Intelligence
- Platform
- Serverless
- Edge
- MCP
website: https://metamesh-uga.dev/
---
