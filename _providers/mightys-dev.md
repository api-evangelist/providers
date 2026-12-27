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
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The plain HTTP ingest endpoint of MightyS Pulse for any platform without an SDK. A client POSTs a JSON array of signals (timestamp and type required; optional sessionId, userHash, value, debug, system
  name: MightyS Pulse Ingest API
  slug: pulse-ingest-api
- description: A read-only remote MCP server (Streamable HTTP, stateless) that lets Claude, Cursor or any MCP client query Pulse analytics with a personal read token. The docs describe eight read-only tools, availab
  name: MightyS Pulse MCP Server
  slug: pulse-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/mightys-dev/rate-limits/mightys-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mightys-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mightys-dev/plans/mightys-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mightys-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mightys-dev/changelog/mightys-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mightys-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/mightys-dev/conventions/mightys-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mightys-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/mightys-dev/conventions/mightys-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mightys-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/mightys-dev/sandbox/mightys-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mightys-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mightys-dev/authentication/mightys-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mightys-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/mightys-dev/lifecycle/mightys-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mightys-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mightys-dev/errors/mightys-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mightys-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mightys-dev/conformance/mightys-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mightys-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mightys-dev/llms/mightys-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mightys-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/mightys-dev/mcp/mightys-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mightys-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/mightys-dev/hosts/mightys-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mightys-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/mightys-dev/packages/mightys-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/mightys-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/mightys-dev/packages/mightys-dev-packages.yml
  title: ''
  type: Packages
  url: packages/mightys-dev-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://mightys.dev/enigma/support/
- group: company
  title: ''
  type: Website
  url: https://pulse.mightys.dev/
- group: auth
  href: https://artifacts.apis.io/mightys-dev/security/mightys-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mightys-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pulse.mightys.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://pulse.mightys.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://pulse.mightys.dev/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pulse.mightys.dev/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pulse.mightys.dev/legal/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://pulse.mightys.dev/trust/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MightyS-dev
created: '2026-12-24'
description: MightyS Pulse is a privacy-first analytics service for mobile apps, web apps and games, built and run by MightyS, an independent software studio (mightys.dev). It counts users, sessions, retention and funnels from the signals an app sends, without cookies or stored IP addresses and with identifiers hashed on the device. Pulse ships SDKs for Swift, Kotlin (Android), Flutter, Unity, JavaScript and .NET, offers a free plan alongside paid plans, and documents an MCP server for setting it up with AI agents.
image: https://pulse.mightys.dev/og.png
layout: provider
mcp_servers:
- description: Official read-only remote MCP server (Streamable HTTP, stateless) for querying MightyS Pulse analytics with a personal read token. Available on every plan.
  name: MightyS Pulse MCP Server
  slug: mightys-pulse-mcp-server
modified: '2026-12-24'
name: MightyS Pulse
nav: Providers
network: true
overview: 'MightyS Pulse is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Product Analytics, Privacy, and Mobile App.


  MightyS Pulse''s developer surface includes changelog, sandbox, authentication, support, documentation, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: MightyS Pulse Plans Pricing
  plan_count: 7
  slug: mightys-dev-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: MightyS Pulse Rate Limits
  slug: mightys-dev-rate-limits
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 37.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MightyS Pulse Authentication
  slug: mightys-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MightyS Pulse Domain Security
  slug: mightys-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mightys-dev
tags:
- Company
- Analytics
- Product Analytics
- Privacy
- Mobile App
- Games
- SDK
- MCP
website: https://pulse.mightys.dev/
---
