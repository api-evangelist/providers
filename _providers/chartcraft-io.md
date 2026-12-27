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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote, stateless Streamable HTTP MCP server that exposes ChartCraft Forge to agents: forge designed Power BI projects from templates or bound to your own semantic model, list and re-forge your report'
  name: ChartCraft MCP Server
  slug: chartcraft-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/chartcraft-io/rate-limits/chartcraft-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chartcraft-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chartcraft-io/plans/chartcraft-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chartcraft-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chartcraft-io/changelog/chartcraft-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chartcraft-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chartcraft-io/conventions/chartcraft-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chartcraft-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/chartcraft-io/sandbox/chartcraft-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chartcraft-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/chartcraft-io/authentication/chartcraft-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chartcraft-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chartcraft-io/scopes/chartcraft-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chartcraft-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/chartcraft-io/lifecycle/chartcraft-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chartcraft-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chartcraft-io/errors/chartcraft-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chartcraft-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chartcraft-io/conformance/chartcraft-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chartcraft-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chartcraft-io/mcp/chartcraft-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chartcraft-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chartcraft-io/well-known/chartcraft-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chartcraft-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chartcraft-io/hosts/chartcraft-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chartcraft-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chartcraft-io/integrations/chartcraft-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chartcraft-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chartcraft-io/vendors/chartcraft-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chartcraft-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://chartcraft.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chartcraft.io/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://chartcraft.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://chartcraft.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://chartcraft.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://chartcraft.io/changelog
- group: operate
  title: ''
  type: Support
  url: https://chartcraft.io/contact
- group: company
  title: ''
  type: About
  url: https://chartcraft.io/about
- group: other
  title: ''
  type: Leadership
  url: https://chartcraft.io/team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chartcraft.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chartcraft.io/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://chartcraft.io/cookies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chartcraftio/
- group: other
  title: ''
  type: AITransparency
  url: https://chartcraft.io/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://chartcraft.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chartcraft.io/privacy
- group: auth
  href: https://artifacts.apis.io/chartcraft-io/security/chartcraft-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chartcraft-io-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://chartcraft.io/api/mcp
  - status: 200
    url: https://chartcraft.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: ChartCraft is a design platform for Power BI, run by a small French studio, that turns a brief or an existing semantic model into a designed Power BI project (.pbip, PBIR report plus TMDL model). Its Forge compiles multi-page reports from curated palettes, layouts and KPI card styles, and a remote MCP server exposes Forge and a designed-report workflow to Claude, ChatGPT, Cursor, VS Code and other MCP clients over OAuth 2.1 or a bearer API key. It also sells a library of finished Power BI reports, bespoke report and data-app builds on Microsoft Fabric and Databricks, and AI dashboard generation and analysis.
image: https://chartcraft.io/opengraph-image?155b5c87f3016bf0
layout: provider
mcp_servers:
- description: Remote MCP server at chartcraft.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: ChartCraft MCP
  slug: chartcraft-mcp
modified: '2026-12-24'
name: ChartCraft
nav: Providers
network: true
overview: 'ChartCraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Intelligence, Data Visualization, Power BI, Dashboards, and MCP.


  ChartCraft''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: ChartCraft Plans Pricing
  plan_count: 4
  slug: chartcraft-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: ChartCraft Rate Limits
  slug: chartcraft-io-rate-limits
scopes:
- name: ChartCraft Scopes
  scope_count: 1
  slug: chartcraft-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.2
      score: 31.9
      weight: 0.15
    base: 35.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 70.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ChartCraft Authentication
  slug: chartcraft-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ChartCraft Domain Security
  slug: chartcraft-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: chartcraft
  slug: chartcraft-io-chartcraft-skill
  url: https://artifacts.apis.io/chartcraft-io/skills/chartcraft-io-chartcraft-skill.md
slug: chartcraft-io
tags:
- Business Intelligence
- Data Visualization
- Power BI
- Dashboards
- MCP
- Artificial Intelligence
- Reporting
website: https://chartcraft.io/
---
