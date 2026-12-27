---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The single HTTP Control API behind every Skopik Platform console screen, skopik CLI command and MCP tool, covering Workers, Sandboxes, Databases, Buckets, Queues, Topics, Email, Domains, Git links, an
  name: Skopik Platform Control API
  slug: skopik-platform-control-api
- description: Single remote Streamable HTTP MCP endpoint exposing every Skopik Platform operation as an MCP tool with the same schemas, permissions and error codes as the Control API; requires an org API key (Beare
  name: Skopik Platform MCP Endpoint
  slug: skopik-platform-mcp
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/skopik-com/integrations/skopik-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skopik-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/skopik-com/rate-limits/skopik-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skopik-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skopik-com/plans/skopik-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skopik-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/skopik-com/cli/skopik-com-cli.yml
  title: ''
  type: CLI
  url: cli/skopik-com-cli.yml
- group: design
  href: https://artifacts.apis.io/skopik-com/conventions/skopik-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skopik-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skopik-com/authentication/skopik-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skopik-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/skopik-com/lifecycle/skopik-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skopik-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skopik-com/lifecycle/skopik-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skopik-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skopik-com/errors/skopik-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skopik-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/skopik-com/llms/skopik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skopik-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/skopik-com/mcp/skopik-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skopik-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/skopik-com/hosts/skopik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skopik-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skopik-com/vendors/skopik-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skopik-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/skopik-com/packages/skopik-com-packages.yml
  title: ''
  type: SDKs
  url: packages/skopik-com-packages.yml
- group: build
  href: https://artifacts.apis.io/skopik-com/packages/skopik-com-packages.yml
  title: ''
  type: Packages
  url: packages/skopik-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/skopik-com/security/skopik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skopik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skopik.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.skopik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.skopik.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://platform.skopik.com/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.skopik.com/docs/quickstart/
- group: docs
  title: Skopik Bot Documentation
  type: Documentation
  url: https://bot.skopik.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://bot.skopik.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.platform.skopik.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://console.platform.skopik.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platform.skopik.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform.skopik.com/privacy/
created: '2026-11-30'
description: 'Skopik builds tools for working alongside AI agents. Skopik Platform is a simple cloud for humans and AI agents: Workers (Node, Python, static binaries or static sites), Linux Sandboxes that agents create and run commands in, and SQL or document Databases restorable to any moment of the last 30 days, plus Buckets, Queues and Topics, all driven by one REST control API, one CLI and one remote MCP endpoint, priced per org rather than per seat. Skopik Bot is an AI team of agents that remember your work, and Skopik Build is a home base for coding with AI agents.'
image: https://skopik.com/mark.svg
layout: provider
mcp_servers:
- description: Official single remote Streamable HTTP MCP endpoint for Skopik Platform. Per the docs every platform operation is exposed as an MCP tool with the same schemas, permissions and error codes as the Contr
  name: Skopik Platform MCP Endpoint
  slug: skopik-platform-mcp-endpoint
modified: '2026-11-30'
name: Skopik
nav: Providers
network: true
overview: 'Skopik is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Cloud Platform, and Serverless.


  Skopik''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Skopik Plans Pricing
  plan_count: 2
  slug: skopik-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Skopik Rate Limits
  slug: skopik-com-rate-limits
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 34.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 34.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skopik Authentication
  slug: skopik-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Skopik Domain Security
  slug: skopik-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skopik-com
tags:
- Company
- Artificial Intelligence
- AI Agents
- Cloud Platform
- Serverless
- Sandbox
- Database
- MCP
- Developer Tools
website: https://skopik.com/
---
