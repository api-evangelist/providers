---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: templated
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
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The EveryApp Gateway is self-hosted in each customer''s own Cloudflare account, so there is no shared API host: its documented machine surfaces are one MCP address per Gateway (https://<gateway>/mcp, e'
  name: EveryApp Gateway
  slug: everyapp-gateway
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/everyapp/rate-limits/everyapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everyapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/everyapp/plans/everyapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everyapp-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/everyapp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/everyapp/cli/everyapp-cli.yml
  title: ''
  type: CLI
  url: cli/everyapp-cli.yml
- group: operate
  href: https://artifacts.apis.io/everyapp/changelog/everyapp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/everyapp-changelog.yml
- group: design
  href: https://artifacts.apis.io/everyapp/conventions/everyapp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/everyapp-conventions.yml
- group: design
  href: https://artifacts.apis.io/everyapp/conventions/everyapp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everyapp-conventions.yml
- group: start
  href: https://artifacts.apis.io/everyapp/sandbox/everyapp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/everyapp-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/everyapp/authentication/everyapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everyapp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everyapp/scopes/everyapp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everyapp-scopes.yml
- group: design
  href: https://artifacts.apis.io/everyapp/lifecycle/everyapp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/everyapp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everyapp/errors/everyapp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/everyapp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/everyapp/conformance/everyapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everyapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everyapp/llms/everyapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everyapp-llms.txt
- group: agent
  href: https://artifacts.apis.io/everyapp/mcp/everyapp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everyapp-mcp.yml
- group: other
  href: https://artifacts.apis.io/everyapp/hosts/everyapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everyapp-hosts.yml
- group: build
  href: https://artifacts.apis.io/everyapp/integrations/everyapp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/everyapp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/everyapp/vendors/everyapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everyapp-vendors.yml
- group: build
  href: https://artifacts.apis.io/everyapp/packages/everyapp-packages.yml
  title: ''
  type: SDKs
  url: packages/everyapp-packages.yml
- group: build
  href: https://artifacts.apis.io/everyapp/packages/everyapp-packages.yml
  title: ''
  type: Packages
  url: packages/everyapp-packages.yml
- group: auth
  href: https://artifacts.apis.io/everyapp/security/everyapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everyapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everyapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://everyapp.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://everyapp.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://everyapp.com/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://everyapp.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everyapp.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/every-app
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/every-app/every-app
- group: auth
  title: ''
  type: Security
  url: https://github.com/every-app/every-app/security/advisories/new
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/c9uGs3cFXr
- group: agent
  title: ''
  type: LLMsTxt
  url: https://everyapp.com/llms.txt
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/everyapp
created: '2026-12-15'
description: EveryApp is a Y Combinator-backed, fully open source platform for running a team's business tools in the team's own Cloudflare account. It installs ready-made open source apps (OpenSEO, OpenCRM, OpenAnalytics, OpenMail, OpenScribe) with one command, or lets a coding agent create or customize an app, and supplies the sign-in, database, sharing and AI provider connections those apps need, so the apps and their data stay with the customer, who pays Cloudflare for usage instead of paying per seat.
image: https://everyapp.com/og/home.png
layout: provider
mcp_servers:
- description: Each self-hosted EveryApp Gateway (deployed in the customer's own Cloudflare account) serves one MCP connector at https://<gateway>/mcp, exposing built-in everyapp_* tools, the workspace tools the cal
  name: EveryApp Gateway MCP server
  slug: everyapp-gateway-mcp-server
modified: '2026-12-16'
name: EveryApp
nav: Providers
network: true
overview: 'EveryApp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Self-Hosting, Cloudflare, and AI Agents.


  EveryApp''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: EveryApp Plans Pricing
  plan_count: 1
  slug: everyapp-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: EveryApp Rate Limits
  slug: everyapp-rate-limits
scopes:
- name: EveryApp Scopes
  scope_count: 2
  slug: everyapp-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.62
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.3
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 60.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EveryApp Authentication
  slug: everyapp-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: EveryApp Domain Security
  slug: everyapp-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: build-every-app
  slug: everyapp-build-every-app
  url: https://artifacts.apis.io/everyapp/skills/everyapp-build-every-app.md
- name: everyapp
  slug: everyapp-everyapp
  url: https://artifacts.apis.io/everyapp/skills/everyapp-everyapp.md
slug: everyapp
tags:
- Company
- Open Source
- Self-Hosting
- Cloudflare
- AI Agents
- Business Software
- Developer Tools
website: https://everyapp.com
---
