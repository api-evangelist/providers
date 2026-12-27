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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted streamable-HTTP Model Context Protocol server that gives AI clients such as Claude, ChatGPT and Cursor access to the signed-in user's Dactic agents, skills, company terminology, department poli
  name: Dactic MCP Server
  slug: dactic-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/dactic-io/plans/dactic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dactic-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dactic-io/conventions/dactic-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dactic-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/dactic-io/conventions/dactic-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dactic-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dactic-io/authentication/dactic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dactic-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dactic-io/scopes/dactic-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dactic-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dactic.io/
- group: design
  href: https://artifacts.apis.io/dactic-io/lifecycle/dactic-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dactic-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dactic-io/llms/dactic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dactic-io-llms.txt
- group: build
  href: https://artifacts.apis.io/dactic-io/mcp/dactic-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dactic-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dactic-io/mcp/dactic-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dactic-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dactic-io/well-known/dactic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dactic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dactic-io/hosts/dactic-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dactic-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dactic-io/integrations/dactic-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dactic-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dactic-io/vendors/dactic-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dactic-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dactic-io/packages/dactic-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dactic-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dactic-io/packages/dactic-io-packages.yml
  title: ''
  type: Packages
  url: packages/dactic-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/dactic-io/security/dactic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dactic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dactic.io/
- group: company
  title: ''
  type: Blog
  url: https://dactic.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://dactic.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dactic.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dactic.io/terms
- group: operate
  title: ''
  type: Support
  url: https://dactic.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://dactic.io/faq
- group: start
  title: ''
  type: Login
  url: https://app.dactic.io
- group: start
  title: ''
  type: SignUp
  url: https://app.dactic.io/signup?role=admin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dactic-Monday
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Dactic-Monday/dactic-mcp
- group: other
  title: ''
  type: Subprocessors
  url: https://dactic.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dactic.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://dactic.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://dactic.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://dactic.io/security
created: '2026-12-24'
description: Dactic is a context layer for AI agents built by Valere Labs LLC (a Valere company, Boston). It combines a company's data from Google Workspace, Slack and monday.com with structured interviews that capture its team's unwritten know-how, then packages instructions and skill files and deploys agents into monday.com, Claude, OpenAI or a custom MCP setup. Developers and AI clients reach it through a hosted, OAuth-protected Model Context Protocol server listed in the official MCP registry.
image: https://dactic.io/__l5e/assets-v1/38f2cee5-71ae-46ee-8db5-91e1abfe1ce8/dactic-social-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.app.dactic.io over streamable HTTP requiring OAuth; 37 tools listed.
  name: Dactic MCP
  slug: dactic-mcp
modified: '2026-12-24'
name: Dactic
nav: Providers
network: true
overview: 'Dactic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Context Engineering, Knowledge Management, and MCP.


  Dactic''s developer surface includes authentication, engineering blog, pricing, support, FAQ, signup flow, documentation, and 26 more developer resources.'
plans:
- name: Dactic Plans Pricing
  plan_count: 8
  slug: dactic-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Dactic Rate Limits
  slug: dactic-io-rate-limits
scopes:
- name: Dactic Scopes
  scope_count: 7
  slug: dactic-io-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.19
      facet: regulatory
      mean: 15.1
      score: 43.0
      weight: 0.15
    base: 29.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dactic Authentication
  slug: dactic-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dactic Domain Security
  slug: dactic-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dactic-io
tags:
- Company
- AI Agents
- Context Engineering
- Knowledge Management
- MCP
- Enterprise AI
website: https://dactic.io/
---
