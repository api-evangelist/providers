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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Streamable HTTP Model Context Protocol server exposing gateway tools to search the engineering solver catalog, read a solver parameter schema, run a solver at one operating point or across a 1D
  name: EngKit.io MCP Server
  slug: engkit-io-mcp-server
- description: REST companion to the MCP server, documented on the EngKit.io developer portal at /api/v1/tools and /api/v1/constants, authenticated with an ek_live_ API key passed as Authorization Bearer or X-API-Ke
  name: EngKit.io REST API v1
  slug: engkit-io-rest-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/engkit-io/rate-limits/engkit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/engkit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/engkit-io/plans/engkit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engkit-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/engkit-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/engkit-io/changelog/engkit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/engkit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/engkit-io/conventions/engkit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/engkit-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/engkit-io/authentication/engkit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/engkit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/engkit-io/scopes/engkit-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/engkit-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/engkit-io/errors/engkit-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/engkit-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/engkit-io/llms/engkit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engkit-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/engkit-io/mcp/engkit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/engkit-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/engkit-io/well-known/engkit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/engkit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/engkit-io/hosts/engkit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/engkit-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/engkit-io/vendors/engkit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/engkit-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/engkit-io/security/engkit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engkit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engkit.io/
- group: start
  title: ''
  type: Portal
  url: https://engkit.io/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://engkit.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://engkit.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://engkit.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engkit.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engkit.io/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/BenDNKennedy/engkit.io-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://engkit.io/privacy
created: '2026-12-24'
description: EngKit.io (EngKit.io Engineering Solvers) publishes deterministic, unit-checked physical and applied engineering solvers, NIST/CODATA physical and material constants, and code-referenced calculators (ASCE 7, ACI 318, AISC 360, IPC-2221A, API 520, ASME, TEMA) as free browser workbenches and as a remote Streamable HTTP MCP server at mcp.engkit.io/v1, with a companion REST API v1 for tools and constants. Discovery tools are open without authentication; solver runs and parameter sweeps use OAuth 2.1 (PKCE) or ek_live_ API keys metered by Free, Pro and Builder plans.
image: https://engkit.io/og-image.jpg?v=2
layout: provider
mcp_servers:
- description: EngKit.io operates an official remote Streamable HTTP MCP server at https://mcp.engkit.io/v1 (also served at https://engkit.io/api/mcp), registered in the official MCP Registry as io.engkit/mcp. initi
  name: EngKit.io MCP Server
  slug: engkit-mcp
modified: '2026-12-25'
name: EngKit.io
nav: Providers
network: true
overview: 'EngKit.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering, Calculators, MCP, and Physical Constants.


  EngKit.io''s developer surface includes changelog, authentication, developer portal, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: EngKit.io Plans Pricing
  plan_count: 4
  slug: engkit-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 6
  name: EngKit.io Rate Limits
  slug: engkit-io-rate-limits
scopes:
- name: EngKit.io Scopes
  scope_count: 1
  slug: engkit-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 18.4
      score: 29.3
      weight: 0.15
    base: 32.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EngKit.io Authentication
  slug: engkit-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: EngKit.io Domain Security
  slug: engkit-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: electronics-power-signal
  slug: engkit-io-electronics-power-signal
  url: https://artifacts.apis.io/engkit-io/skills/engkit-io-electronics-power-signal.md
- name: structural-mechanics-checks
  slug: engkit-io-structural-mechanics-checks
  url: https://artifacts.apis.io/engkit-io/skills/engkit-io-structural-mechanics-checks.md
- name: thermo-fluid-process
  slug: engkit-io-thermo-fluid-process
  url: https://artifacts.apis.io/engkit-io/skills/engkit-io-thermo-fluid-process.md
slug: engkit-io
tags:
- Company
- Engineering
- Calculators
- MCP
- Physical Constants
- Unit Conversion
- Structural Engineering
- STEM Education
website: https://engkit.io/
---
