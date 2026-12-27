---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only REST fallback for tools without MCP: send a personal or service token as a bearer token to GET https://corpole.com/api/context, which returns the solution''s Authority records as JSON, or as '
  name: CorPole Context REST API
  slug: corpole-context-rest-api
- description: Remote MCP server (Streamable HTTP) at https://corpole.com/api/mcp that hands coding agents such as Claude Code and Cursor the requirements, criteria, decisions and constraints in force for a task. Cl
  name: CorPole MCP Server
  slug: corpole-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/corpole-com/rate-limits/corpole-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corpole-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corpole-com/plans/corpole-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corpole-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/corpole-com/cli/corpole-com-cli.yml
  title: ''
  type: CLI
  url: cli/corpole-com-cli.yml
- group: design
  href: https://artifacts.apis.io/corpole-com/conventions/corpole-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corpole-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/corpole-com/sandbox/corpole-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/corpole-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/corpole-com/authentication/corpole-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corpole-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corpole-com/scopes/corpole-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corpole-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/corpole-com/errors/corpole-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corpole-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corpole-com/conformance/corpole-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corpole-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corpole-com/llms/corpole-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corpole-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/corpole-com/mcp/corpole-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corpole-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/corpole-com/well-known/corpole-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corpole-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/corpole-com/hosts/corpole-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corpole-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/corpole-com/integrations/corpole-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corpole-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corpole-com/vendors/corpole-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corpole-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/corpole-com/packages/corpole-com-packages.yml
  title: ''
  type: SDKs
  url: packages/corpole-com-packages.yml
- group: build
  href: https://artifacts.apis.io/corpole-com/packages/corpole-com-packages.yml
  title: ''
  type: Packages
  url: packages/corpole-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/corpole-com/security/corpole-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corpole-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corpole.com/
- group: docs
  title: ''
  type: Documentation
  url: https://corpole.com/learn
- group: docs
  title: ''
  type: APIReference
  url: https://corpole.com/support/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://corpole.com/support/for/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://corpole.com/support/getting-started
- group: operate
  title: ''
  type: Support
  url: https://corpole.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://corpole.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://corpole.com/request-access
- group: start
  title: ''
  type: Login
  url: https://corpole.com/login
- group: auth
  title: ''
  type: Security
  url: https://corpole.com/support/for/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corpole.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corpole.com/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://corpole.com/legal
created: '2026-11-04'
description: CorPole is a governance platform for teams building with AI coding agents. It keeps a solution's requirements, decisions and constraints as records that each carry a state (Draft, Approved, Authority, Retired), hands the agent only what is in force today through its MCP server and Claude Code plugin, and keeps every change with who, what and why for traceability and quality. CorPole is operated by Projera Partners Eğitim Danışmanlık Koçluk ve Dijital Hizmetleri AŞ.
image: https://corpole.com/brand/corpole-og.jpg
layout: provider
mcp_servers:
- description: 'Official remote MCP server (Streamable HTTP) operated by CorPole (Projera Partners) that hands coding agents the requirements, decisions and constraints in force for a solution, and lets them propose '
  name: CorPole MCP Server
  slug: corpole-mcp-server
modified: '2026-11-04'
name: CorPole
nav: Providers
network: true
overview: 'CorPole is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Coding Agents, MCP, and Requirements Management.


  CorPole''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, support, and 24 more developer resources.'
plans:
- name: CorPole Plans Pricing
  plan_count: 3
  slug: corpole-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: CorPole Rate Limits
  slug: corpole-com-rate-limits
scopes:
- name: CorPole Scopes
  scope_count: 2
  slug: corpole-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    base: 42.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.24
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.7
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CorPole Authentication
  slug: corpole-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CorPole Domain Security
  slug: corpole-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corpole-com
tags:
- Company
- AI Agents
- Coding Agents
- MCP
- Requirements Management
- Governance
- Traceability
- Developer Tools
website: https://corpole.com/
---
