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
    auth_clarity: served
    cli: half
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server that gives agents structured access to a DeepWind workspace: creating and updating work items and Briefs, querying the backlog, linking epics to features and objectiv'
  name: DeepWind MCP Server
  slug: deepwind-mcp-server
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/pm-33-io/conventions/pm-33-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pm-33-io-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/pm-33-io/plans/pm-33-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pm-33-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/pm-33-io/cli/pm-33-io-cli.yml
  title: ''
  type: CLI
  url: cli/pm-33-io-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://deepwind.ai/security
- group: auth
  href: https://artifacts.apis.io/pm-33-io/authentication/pm-33-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pm-33-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pm-33-io/scopes/pm-33-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pm-33-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pm-33-io/lifecycle/pm-33-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pm-33-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pm-33-io/conformance/pm-33-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pm-33-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pm-33-io/llms/pm-33-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pm-33-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pm-33-io/mcp/pm-33-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pm-33-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pm-33-io/well-known/pm-33-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pm-33-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pm-33-io/well-known/pm-33-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pm-33-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pm-33-io/hosts/pm-33-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pm-33-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pm-33-io/integrations/pm-33-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pm-33-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pm-33-io/vendors/pm-33-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pm-33-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pm-33-io/packages/pm-33-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pm-33-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pm-33-io/packages/pm-33-io-packages.yml
  title: ''
  type: Packages
  url: packages/pm-33-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://deepwind.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://deepwind.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://deepwind.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeepWindAI
- group: start
  title: ''
  type: SignUp
  url: https://deepwind.ai/start
- group: start
  title: ''
  type: Login
  url: https://app.deepwind.ai/login
- group: operate
  title: ''
  type: Support
  url: https://deepwind.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deepwind.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepwind.ai/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://deepwind.ai/curriculum/harness-setup
- group: auth
  href: https://artifacts.apis.io/pm-33-io/security/pm-33-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pm-33-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pm-33-io/security/pm-33-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pm-33-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://deepwind.ai/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://deepwind.ai/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://deepwind.ai/ccpa
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://pm-33.io/mcp
  - status: 401
    url: https://pm-33.io/api/graphql
  - status: 401
    url: https://app.deepwind.ai/mcp
  - status: 200
    url: https://pm-33.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'DeepWind (formerly PM33, at pm-33.io, and Capeable; DeepWind, LLC, Miami, Florida) is an AI-native product management platform that connects customer signal, strategy and execution: voice-of-customer triage, multi-framework prioritization (WSJF, SAFe, SVPG), probabilistic delivery forecasting, outcome attribution and bidirectional sync with Jira, Linear, Asana and Monday.com. Its agent surface is a remote Model Context Protocol server at app.deepwind.ai/mcp (listed in the MCP Registry as io.pm-33/mcp-server), secured with OAuth 2.0 or an API key, plus a free MIT-licensed harness of Claude Code and Codex skills.'
image: https://app.deepwind.ai/deepwind-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.deepwind.ai over streamable HTTP requiring OAuth; 40 tools listed.
  name: DeepWind MCP Server
  slug: io-pm-33-mcp-server
modified: '2026-12-25'
name: DeepWind
nav: Providers
network: true
overview: 'DeepWind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Management, Artificial Intelligence, MCP, and Roadmapping.


  DeepWind''s developer surface includes CLI, authentication, pricing, engineering blog, signup flow, support, getting-started guide, and 25 more developer resources.'
plans:
- name: DeepWind Plans Pricing
  plan_count: 2
  slug: pm-33-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: DeepWind Rate Limits
  slug: pm-33-io-rate-limits
scopes:
- name: DeepWind Scopes
  scope_count: 35
  slug: pm-33-io-scopes
  summary_line: 35 scopes
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.9
      facet: regulatory
      mean: 15.1
      score: 47.8
      weight: 0.15
    base: 34.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DeepWind Authentication
  slug: pm-33-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DeepWind Domain Security
  slug: pm-33-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DeepWind Vulnerability Disclosure
  slug: pm-33-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pm-33-io
tags:
- Company
- Product Management
- Artificial Intelligence
- MCP
- Roadmapping
- Prioritization
- Forecasting
- Agents
website: https://deepwind.ai/
---
