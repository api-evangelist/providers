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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Nevuno platform API at api.nevuno.io, used by the nevuno CLI and MCP server to manage services, deploys, databases, environment variables, domains, projects and environments. The public docs docum
  name: Nevuno API
  slug: nevuno-api
- description: Local stdio MCP server shipped inside the nevuno CLI (`nevuno mcp`) and published to the official MCP registry as io.nevuno/nevuno (mcpb bundle). It lets an agent create services and databases, deploy
  name: Nevuno MCP Server
  slug: nevuno-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/nevuno-io/rate-limits/nevuno-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nevuno-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nevuno-io/plans/nevuno-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nevuno-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/nevuno-io/cli/nevuno-io-cli.yml
  title: ''
  type: CLI
  url: cli/nevuno-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/nevuno-io/changelog/nevuno-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nevuno-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nevuno-io/conventions/nevuno-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nevuno-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nevuno-io/conventions/nevuno-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nevuno-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.nevuno.io/ajuda/seguranca
- group: auth
  href: https://artifacts.apis.io/nevuno-io/authentication/nevuno-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nevuno-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nevuno.io
- group: design
  href: https://artifacts.apis.io/nevuno-io/lifecycle/nevuno-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nevuno-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nevuno-io/errors/nevuno-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nevuno-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/nevuno-io/llms/nevuno-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevuno-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nevuno-io/mcp/nevuno-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nevuno-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nevuno-io/well-known/nevuno-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nevuno-io-security.txt
- group: agent
  href: https://artifacts.apis.io/nevuno-io/well-known/nevuno-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nevuno-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nevuno-io/hosts/nevuno-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nevuno-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nevuno-io/integrations/nevuno-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nevuno-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nevuno-io/vendors/nevuno-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nevuno-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nevuno-io/packages/nevuno-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nevuno-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nevuno-io/packages/nevuno-io-packages.yml
  title: ''
  type: Packages
  url: packages/nevuno-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://nevuno.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nevuno.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nevuno.io/comecar/primeiro-deploy
- group: commercial
  title: ''
  type: Pricing
  url: https://nevuno.io/#precos
- group: operate
  title: ''
  type: Support
  url: https://docs.nevuno.io/ajuda/suporte
- group: start
  title: ''
  type: Login
  url: https://app.nevuno.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nevuno.io/novidades
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nevuno.io/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nevuno.io/privacidade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nevuno
- group: operate
  title: ''
  type: Discord
  url: https://discord.nevuno.io
- group: auth
  href: https://artifacts.apis.io/nevuno-io/security/nevuno-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nevuno-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nevuno-io/security/nevuno-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevuno-io-domain-security.yml
- group: other
  title: ''
  type: DataResidency
  url: https://docs.nevuno.io/conta/regiao
- group: operate
  title: ''
  type: IncidentNotification
  url: https://docs.nevuno.io/ajuda/seguranca
- group: other
  title: ''
  type: Subprocessors
  url: https://nevuno.io/privacidade
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nevuno.io/privacidade
- group: other
  title: ''
  type: ExitAssistance
  url: https://docs.nevuno.io/guias/como-sair
- group: other
  title: ''
  type: NoticeAndAction
  url: https://docs.nevuno.io/ajuda/abuso
created: '2026-12-25'
description: 'Nevuno is a Brazilian platform-as-a-service that deploys an app from a GitHub repository (with or without a Dockerfile) or a local folder to São Paulo (GRU), with managed Postgres and Valkey databases, custom domains, zero-downtime deploys, and prices in Brazilian reais billed per hour switched on. It is built to be driven by AI coding agents: a first-party CLI (nevuno) with stable --json output, a local stdio MCP server started with `nevuno mcp`, an AGENTS.md, and an llms.txt docs index. Programmatic deploys are also available through a per-service deploy URL and the api.nevuno.io REST endpoint with an nvn_ access token.'
image: https://nevuno.io/og.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 25 tools listed.
  name: Nevuno MCP Server
  slug: io-nevuno-nevuno
modified: '2026-12-25'
name: Nevuno
nav: Providers
network: true
overview: 'Nevuno is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform-as-a-Service, Hosting, Deployment, and Cloud.


  Nevuno''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 32 more developer resources.'
plans:
- name: Nevuno Plans Pricing
  plan_count: 14
  slug: nevuno-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Nevuno Rate Limits
  slug: nevuno-io-rate-limits
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.85
      facet: regulatory
      mean: 15.1
      score: 47.4
      weight: 0.15
    base: 39.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 81.7
    operational_transparency: 61.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nevuno Authentication
  slug: nevuno-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nevuno Domain Security
  slug: nevuno-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Nevuno Vulnerability Disclosure
  slug: nevuno-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nevuno-io
tags:
- Company
- Platform-as-a-Service
- Hosting
- Deployment
- Cloud
- Database
- Brazil
- MCP
- CLI
- Developer Tools
website: https://nevuno.io/
---
