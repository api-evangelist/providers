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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: One GraphQL endpoint for everything the Skiffly dashboard, CLI and MCP server do (workspaces, projects, environments, services, deployments, variables, domains, volumes, databases, tokens). Schema fol
  name: Skiffly GraphQL API
  slug: skiffly-graphql-api
- description: Remote MCP server exposing 41 documented tools (account, projects, services, deployments, variables, domains, databases) over the same Skiffly API; destructive tools carry destructiveHint. The endpoin
  name: Skiffly MCP Server
  slug: skiffly-mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/skiffly-dev/rate-limits/skiffly-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skiffly-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skiffly-dev/plans/skiffly-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skiffly-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/skiffly-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/skiffly-dev/cli/skiffly-dev-cli.yml
  title: ''
  type: CLI
  url: cli/skiffly-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/skiffly-dev/conventions/skiffly-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skiffly-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://skiffly.dev/aup
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/authentication/skiffly-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skiffly-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/scopes/skiffly-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skiffly-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/skiffly-dev/lifecycle/skiffly-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skiffly-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skiffly-dev/errors/skiffly-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skiffly-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/skiffly-dev/conformance/skiffly-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skiffly-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skiffly-dev/llms/skiffly-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skiffly-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/skiffly-dev/mcp/skiffly-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skiffly-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skiffly-dev/mcp/skiffly-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skiffly-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/well-known/skiffly-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skiffly-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/well-known/skiffly-dev-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skiffly-dev-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/well-known/skiffly-dev-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skiffly-dev-app-security.txt
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/well-known/skiffly-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skiffly-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/skiffly-dev/well-known/skiffly-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skiffly-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/skiffly-dev/hosts/skiffly-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skiffly-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/skiffly-dev/integrations/skiffly-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skiffly-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/skiffly-dev/packages/skiffly-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/skiffly-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/skiffly-dev/packages/skiffly-dev-packages.yml
  title: ''
  type: Packages
  url: packages/skiffly-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/security/skiffly-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skiffly-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skiffly-dev/security/skiffly-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skiffly-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skiffly.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://skiffly.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://skiffly.dev/docs/reference/graphql
- group: start
  title: ''
  type: GettingStarted
  url: https://skiffly.dev/docs/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skiffly
- group: commercial
  title: ''
  type: Pricing
  url: https://skiffly.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.skiffly.dev/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skiffly.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skiffly.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skiffly.dev/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skiffly.dev/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skiffly/skiffly-plugin
created: '2026-11-25'
description: 'Skiffly is a self-serve platform-as-a-service for deploying apps and databases: connect a GitHub repository or Docker image (or run `skiffly up`) and get a Railpack build, a service isolated in its own gVisor or Kata sandbox, and a domain with TLS. Postgres, MySQL, Redis and MongoDB are one click away, billing is per minute from a prepaid balance with spend limits, and it runs on EU nodes. Its CLI, GraphQL API and remote MCP server are compatible with Railway''s. Skiffly is provided by Fluenta SAS, a company organized under the laws of Uruguay.'
image: https://skiffly.dev/site/en/opengraph-image-1iuo3w?a339cded3dc75b77
layout: provider
mcp_servers:
- description: The official Skiffly MCP server. It is hosted at https://mcp.skiffly.dev/mcp over Streamable HTTP with OAuth 2.1 (PKCE, dynamic client registration) or a bearer workspace or account token. The CLI als
  name: Skiffly MCP Server
  slug: skiffly-mcp-server
modified: '2026-11-25'
name: Skiffly
nav: Providers
network: true
overview: 'Skiffly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform-as-a-Service, Hosting, Deployment, and Database.


  Skiffly''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Skiffly Plans Pricing
  plan_count: 3
  slug: skiffly-dev-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 7
  name: Skiffly Rate Limits
  slug: skiffly-dev-rate-limits
scopes:
- name: Skiffly Scopes
  scope_count: 2
  slug: skiffly-dev-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 53.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 40.2
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skiffly Authentication
  slug: skiffly-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Skiffly Domain Security
  slug: skiffly-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skiffly Vulnerability Disclosure
  slug: skiffly-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: skiffly-debug
  slug: skiffly-dev-debug
  url: https://artifacts.apis.io/skiffly-dev/skills/skiffly-dev-debug.md
- name: skiffly-deploy
  slug: skiffly-dev-deploy
  url: https://artifacts.apis.io/skiffly-dev/skills/skiffly-dev-deploy.md
- name: skiffly-migrate
  slug: skiffly-dev-migrate
  url: https://artifacts.apis.io/skiffly-dev/skills/skiffly-dev-migrate.md
slug: skiffly-dev
tags:
- Company
- Platform-as-a-Service
- Hosting
- Deployment
- Database
- GraphQL
- MCP
- CLI
- Containers
website: https://skiffly.dev/
---
