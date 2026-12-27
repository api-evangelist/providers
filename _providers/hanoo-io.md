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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 32.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hanoo's remote Model Context Protocol server over Streamable HTTP. It gives AI assistants such as Claude, ChatGPT, Cursor and VS Code scoped tools to inspect servers, applications, deployments and job
  name: Hanoo MCP Server
  slug: hanoo-mcp-server
artifact_total: 7
common:
- group: auth
  title: ''
  type: Security
  url: https://hanoo.io/blog/category/security
- group: operate
  href: https://artifacts.apis.io/hanoo-io/rate-limits/hanoo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hanoo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hanoo-io/plans/hanoo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hanoo-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hanoo-io/changelog/hanoo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hanoo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hanoo-io/conventions/hanoo-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hanoo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hanoo-io/conventions/hanoo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hanoo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hanoo-io/authentication/hanoo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hanoo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hanoo-io/scopes/hanoo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hanoo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/hanoo-io/lifecycle/hanoo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hanoo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hanoo-io/errors/hanoo-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hanoo-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hanoo-io/conformance/hanoo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hanoo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hanoo-io/llms/hanoo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hanoo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hanoo-io/mcp/hanoo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hanoo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hanoo-io/well-known/hanoo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hanoo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hanoo-io/hosts/hanoo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hanoo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hanoo-io/integrations/hanoo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hanoo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hanoo-io/vendors/hanoo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hanoo-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hanoo-io/security/hanoo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanoo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hanoo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hanoo.io/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://hanoo.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://hanoo.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hanoo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.hanoo.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.hanoo.io/register
created: '2026-12-25'
description: Hanoo is a hosted control panel from Marengo Knoll Inc. for self-hosting open-source AI and applications on Ubuntu servers the customer owns. It installs one-click open-source AI apps such as Ollama with Open WebUI and ComfyUI, deploys Node.js, Python, Go, PHP (Laravel, WordPress, Magento) and container apps from Git, and manages domains, HTTPS, databases, backups, cron jobs and workers through an outbound-only agent. Its developer surface is a remote MCP server at mcp.hanoo.io secured with OAuth 2.1 or scoped, expiring API tokens, letting AI assistants inspect servers, create applications, deploy and roll back.
image: https://hanoo.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hanoo.io requiring OAuth; 12 tools listed.
  name: Hanoo MCP server
  slug: io-hanoo-hanoo
modified: '2026-12-25'
name: Hanoo
nav: Providers
network: true
overview: 'Hanoo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, Self-Hosting, Server Management, and Deployment.


  Hanoo''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Hanoo Plans Pricing
  plan_count: 4
  slug: hanoo-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Hanoo Rate Limits
  slug: hanoo-io-rate-limits
scopes:
- name: Hanoo Scopes
  scope_count: 9
  slug: hanoo-io-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hanoo Authentication
  slug: hanoo-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hanoo Domain Security
  slug: hanoo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hanoo-io
tags:
- Company
- Hosting
- Self-Hosting
- Server Management
- Deployment
- MCP
- AI Agents
- Platform-as-a-Service
- DevOps
website: https://hanoo.io/
---
