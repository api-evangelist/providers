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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration) that gives coding agents typed tools to set up Simulithic end to end: create a workspace, map the product, stor'
  name: Simulithic MCP Server
  slug: simulithic-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/simulithic/plans/simulithic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simulithic-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/simulithic/cli/simulithic-cli.yml
  title: ''
  type: CLI
  url: cli/simulithic-cli.yml
- group: auth
  href: https://artifacts.apis.io/simulithic/authentication/simulithic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simulithic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simulithic/scopes/simulithic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simulithic-scopes.yml
- group: agent
  href: https://artifacts.apis.io/simulithic/llms/simulithic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simulithic-llms.txt
- group: agent
  href: https://artifacts.apis.io/simulithic/llms/simulithic-agent-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simulithic-agent-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/simulithic/mcp/simulithic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simulithic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simulithic/well-known/simulithic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simulithic-well-known.yml
- group: other
  href: https://artifacts.apis.io/simulithic/hosts/simulithic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simulithic-hosts.yml
- group: build
  href: https://artifacts.apis.io/simulithic/integrations/simulithic-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simulithic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simulithic/vendors/simulithic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simulithic-vendors.yml
- group: build
  href: https://artifacts.apis.io/simulithic/packages/simulithic-packages.yml
  title: ''
  type: SDKs
  url: packages/simulithic-packages.yml
- group: build
  href: https://artifacts.apis.io/simulithic/packages/simulithic-packages.yml
  title: ''
  type: Packages
  url: packages/simulithic-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.simulithic.com
- group: auth
  href: https://artifacts.apis.io/simulithic/security/simulithic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simulithic-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.simulithic.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.simulithic.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.simulithic.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simulithic.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simulithic.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.simulithic.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.simulithic.com/login
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.simulithic.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simulithic
- group: other
  title: ''
  type: X
  url: https://x.com/simulithic
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.simulithic.com/mcp
  - status: 200
    url: https://simulithic.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Simulithic (Y Combinator-backed) sends simulated users through a product before real ones get there: AI agents map every journey in a web, mobile or desktop app, drive it in real browsers and on real phones, run as an end-to-end check on every pull request (comparing the PR build with production), and monitor production on a schedule. It ships a Behavior SDK script tag that captures how real visitors use the product, a CLI, a GitHub App, and a remote MCP server (OAuth) that lets coding agents set up and run it. Accounts are invite-only while design partners are onboarded.'
image: https://www.simulithic.com/images/simulithic-opengraph.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.simulithic.com over streamable HTTP requiring OAuth; 45 tools listed.
  name: Simulithic
  slug: simulithic
modified: '2026-12-23'
name: Simulithic
nav: Providers
network: true
overview: 'Simulithic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, End-to-End Testing, AI Agents, and Quality Assurance.


  Simulithic''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Simulithic Plans Pricing
  plan_count: 3
  slug: simulithic-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Simulithic Rate Limits
  slug: simulithic-rate-limits
scopes:
- name: Simulithic Scopes
  scope_count: 1
  slug: simulithic-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 28.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.33
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Simulithic Authentication
  slug: simulithic-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Simulithic Domain Security
  slug: simulithic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simulithic
tags:
- Company
- Testing
- End-to-End Testing
- AI Agents
- Quality Assurance
- Monitoring
- MCP
- Developer Tools
website: https://www.simulithic.com
---
