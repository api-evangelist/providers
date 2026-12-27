---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that connects Claude, ChatGPT, Cursor, Codex and other AI apps to GooseWorks, exposing the Goose Growth tools (account, brands, campaigns, ad creation and approval,
  name: GooseWorks MCP Server
  slug: gooseworks-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/gooseworks/plans/gooseworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gooseworks-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/gooseworks/cli/gooseworks-cli.yml
  title: ''
  type: CLI
  url: cli/gooseworks-cli.yml
- group: operate
  href: https://artifacts.apis.io/gooseworks/changelog/gooseworks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gooseworks-changelog.yml
- group: design
  href: https://artifacts.apis.io/gooseworks/conventions/gooseworks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gooseworks-conventions.yml
- group: design
  href: https://artifacts.apis.io/gooseworks/conventions/gooseworks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gooseworks-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gooseworks/authentication/gooseworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gooseworks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gooseworks/scopes/gooseworks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gooseworks-scopes.yml
- group: operate
  href: https://artifacts.apis.io/gooseworks/lifecycle/gooseworks-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gooseworks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gooseworks/lifecycle/gooseworks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gooseworks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gooseworks/conformance/gooseworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gooseworks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gooseworks/llms/gooseworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gooseworks-llms.txt
- group: other
  href: https://artifacts.apis.io/gooseworks/a2a/gooseworks-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gooseworks-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gooseworks/mcp/gooseworks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gooseworks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gooseworks/well-known/gooseworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gooseworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/gooseworks/hosts/gooseworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gooseworks-hosts.yml
- group: build
  href: https://artifacts.apis.io/gooseworks/integrations/gooseworks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gooseworks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gooseworks/vendors/gooseworks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gooseworks-vendors.yml
- group: build
  href: https://artifacts.apis.io/gooseworks/packages/gooseworks-packages.yml
  title: ''
  type: SDKs
  url: packages/gooseworks-packages.yml
- group: build
  href: https://artifacts.apis.io/gooseworks/packages/gooseworks-packages.yml
  title: ''
  type: Packages
  url: packages/gooseworks-packages.yml
- group: auth
  href: https://artifacts.apis.io/gooseworks/security/gooseworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gooseworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gooseworks.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gooseworks.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gooseworks.ai/connections/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gooseworks.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.gooseworks.ai/help-center/credits-and-billing
- group: operate
  title: ''
  type: Support
  url: https://docs.gooseworks.ai/help-center/troubleshooting
- group: start
  title: ''
  type: SignUp
  url: https://make.gooseworks.ai/
- group: company
  title: ''
  type: Blog
  url: https://gooseworks.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gooseworks-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gooseworks.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gooseworks.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gooseworks-ai
- group: other
  title: ''
  type: X
  url: https://x.com/GooseworksAI
created: '2026-12-16'
description: GooseWorks (operated by Athina AI, Inc., San Francisco, founded 2022, Y Combinator W23) builds Goose, a proactive growth agent for e-commerce and online brands. Goose reads a brand's ads, store and email, finds what to fix and where it can sell more, and does the work. It connects to AI apps such as Claude, ChatGPT and Cursor through an MCP connector and the GooseWorks CLI (npx gooseworks), and ships a library of skills, automations, memory and a mailbox for agent workflows.
image: https://gooseworks.ai/og-image.png
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP) connecting AI apps such as Claude, ChatGPT, Cursor and Codex to GooseWorks Goose Growth tools. Tool list is as DOCUMENTED by GooseWorks (Tool-column tables
  name: GooseWorks MCP Server
  slug: gooseworks-mcp-server
modified: '2026-12-16'
name: GooseWorks
nav: Providers
network: true
overview: 'GooseWorks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, E-Commerce, Growth, and Marketing.


  GooseWorks'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 26 more developer resources.'
plans:
- name: GooseWorks Plans Pricing
  plan_count: 5
  slug: gooseworks-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: GooseWorks Rate Limits
  slug: gooseworks-rate-limits
scopes:
- name: GooseWorks Scopes
  scope_count: 1
  slug: gooseworks-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 36.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.1
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GooseWorks Authentication
  slug: gooseworks-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: GooseWorks Domain Security
  slug: gooseworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gooseworks
tags:
- Company
- AI Agents
- E-Commerce
- Growth
- Marketing
- Advertising
- MCP
website: https://gooseworks.ai/
---
