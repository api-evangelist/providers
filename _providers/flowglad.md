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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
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
  score: 34.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP with OAuth) that connects Claude, ChatGPT or another MCP-compatible agent to Flowglad to find and edit Pages, read files and connected records, create Tasks, send no
  name: Flowglad MCP Server
  slug: flowglad-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/flowglad/rate-limits/flowglad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flowglad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flowglad/plans/flowglad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowglad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flowglad/changelog/flowglad-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flowglad-changelog.yml
- group: design
  href: https://artifacts.apis.io/flowglad/conventions/flowglad-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flowglad-conventions.yml
- group: design
  href: https://artifacts.apis.io/flowglad/conventions/flowglad-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flowglad-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flowglad/authentication/flowglad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowglad-authentication.yml
- group: operate
  href: https://artifacts.apis.io/flowglad/lifecycle/flowglad-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flowglad-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flowglad/lifecycle/flowglad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flowglad-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flowglad/errors/flowglad-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowglad-error-codes.yml
- group: design
  href: https://artifacts.apis.io/flowglad/conformance/flowglad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowglad-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowglad/llms/flowglad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowglad-llms.txt
- group: agent
  href: https://artifacts.apis.io/flowglad/mcp/flowglad-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flowglad-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flowglad/well-known/flowglad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowglad-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowglad/hosts/flowglad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowglad-hosts.yml
- group: build
  href: https://artifacts.apis.io/flowglad/integrations/flowglad-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flowglad-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flowglad/vendors/flowglad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowglad-vendors.yml
- group: build
  href: https://artifacts.apis.io/flowglad/packages/flowglad-packages.yml
  title: ''
  type: SDKs
  url: packages/flowglad-packages.yml
- group: build
  href: https://artifacts.apis.io/flowglad/packages/flowglad-packages.yml
  title: ''
  type: Packages
  url: packages/flowglad-packages.yml
- group: auth
  href: https://artifacts.apis.io/flowglad/security/flowglad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowglad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flowglad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flowglad.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://flowglad.com/docs/agents/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.flowglad.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowglad
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flowglad.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.flowglad.com/
- group: auth
  title: ''
  type: Security
  url: https://flowglad.com/docs/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://flowglad.com/docs/updates
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.flowglad.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.flowglad.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowglad.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowglad.com/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/servers/flowglad-1273695198639161364
- group: company
  title: ''
  type: Twitter
  url: https://x.com/flowglad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flowglad/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Flowglad
created: '2026-12-16'
description: Flowglad is a Y Combinator-backed company that builds coordinated teams of AI agents to build, launch and grow businesses. Its platform connects a team's AI agents to the business apps and data they run on, giving agents shared context, connectors, tools, skills, browser use and automations, with permissions and controls managed in one place. It also publishes an MCP server for agent clients, templates, and a security overview in its documentation.
image: https://framerusercontent.com/images/CjHDM2XAm6z0UCaU9TGXT9MoN8o.png
json_schemas:
- name: Flowglad Uploaded Connector Command Data.Schema
  property_count: 2
  slug: flowglad-uploaded-connector-command-data.schema
layout: provider
mcp_servers:
- description: Official remote MCP server published by Flowglad. Connects Claude, ChatGPT, Codex or another MCP client to a Flowglad organization to find and edit Pages, read files and connected records, create Task
  name: Flowglad MCP Server
  slug: flowglad-mcp-server
modified: '2026-12-16'
name: Flowglad
nav: Providers
network: true
overview: 'Flowglad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Automation, Workflows, and MCP.


  Flowglad''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, signup flow, YouTube channel, and 29 more developer resources.'
plans:
- name: Flowglad Plans Pricing
  plan_count: 3
  slug: flowglad-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Flowglad Rate Limits
  slug: flowglad-rate-limits
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    base: 43.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.0
    catalog_earned_first_party: 20.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.7
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flowglad Authentication
  slug: flowglad-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flowglad Domain Security
  slug: flowglad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowglad
tags:
- Company
- AI Agents
- Automation
- Workflows
- MCP
- Integration
- Y Combinator
website: https://www.flowglad.com/
---
