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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CoreSpeed's stateless Streamable HTTP MCP endpoint. One JSON-RPC call per HTTP request serves every connector and built-in tool family (memory, drive, media, web, social, tasks, routines and account m
  name: CoreSpeed MCP Server
  slug: corespeed-mcp
- baseURL: https://api.corespeed.io
  baseurl_source: declared
  description: CoreSpeed API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: CoreSpeed API
  slug: corespeed-io-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/corespeed-io/rate-limits/corespeed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corespeed-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corespeed-io/plans/corespeed-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corespeed-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corespeed-io/rules/corespeed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/corespeed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/corespeed-io/json-ld/corespeed-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corespeed-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/corespeed-io/vocabulary/corespeed-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corespeed-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corespeed-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corespeed-io/data-model/corespeed-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corespeed-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/corespeed-io/cli/corespeed-io-cli.yml
  title: ''
  type: CLI
  url: cli/corespeed-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/corespeed-io/changelog/corespeed-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corespeed-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/corespeed-io/conventions/corespeed-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/corespeed-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/corespeed-io/conventions/corespeed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corespeed-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corespeed-io/authentication/corespeed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corespeed-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corespeed-io/scopes/corespeed-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corespeed-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://corespeed.io/docs/reference/errors
- group: design
  href: https://artifacts.apis.io/corespeed-io/lifecycle/corespeed-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corespeed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corespeed-io/errors/corespeed-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corespeed-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corespeed-io/conformance/corespeed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corespeed-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corespeed-io/llms/corespeed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corespeed-io-llms.txt
- group: build
  href: https://artifacts.apis.io/corespeed-io/mcp/corespeed-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/corespeed-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corespeed-io/mcp/corespeed-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corespeed-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/corespeed-io/well-known/corespeed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corespeed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/corespeed-io/hosts/corespeed-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/corespeed-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/corespeed-io/integrations/corespeed-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/corespeed-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corespeed-io/vendors/corespeed-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/corespeed-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/corespeed-io/packages/corespeed-io-packages.yml
  title: ''
  type: SDKs
  url: packages/corespeed-io-packages.yml
- group: build
  href: https://artifacts.apis.io/corespeed-io/packages/corespeed-io-packages.yml
  title: ''
  type: Packages
  url: packages/corespeed-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/corespeed-io/security/corespeed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corespeed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corespeed.io/
- group: docs
  title: ''
  type: Documentation
  url: https://corespeed.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://corespeed.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://corespeed.io/docs
- group: company
  title: ''
  type: Blog
  url: https://corespeed.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://corespeed.io/tie/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corespeed-io
- group: commercial
  title: ''
  type: Pricing
  url: https://corespeed.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corespeed.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corespeed.io/terms
- group: operate
  title: ''
  type: Support
  url: https://support.corespeed.io/
- group: start
  title: ''
  type: Login
  url: https://app.corespeed.io/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/NdBHBvDRXX
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corespeedhq/
- group: other
  title: ''
  type: X
  url: https://x.com/CoreSpeedHQ
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://corespeed.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://corespeed.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.corespeed.io/graphql
  - status: 401
    url: https://api.corespeed.io/mcp
  - status: 401
    url: https://app.corespeed.io/api/mcp
  - status: 200
    url: https://corespeed.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'CoreSpeed Inc. builds an agent-native cloud: a single authenticated remote MCP endpoint (https://api.corespeed.io/mcp) that gives AI agents such as Claude Code, Codex and Cursor the apps a user has connected over OAuth (Gmail, Slack, GitHub, Notion, Linear, HubSpot and more), persistent team memory, Drive file storage, media generation, web search and scraping, social-platform data, tasks and routines, with spend caps, approvals and an activity log. It also ships the cs command-line tool and Tie, a desktop app that lets agents use a computer.'
image: https://corespeed.io/opengraph-image.png
json_schemas:
- name: GetWellKnownOauthProtectedResourceMcpResponse
  property_count: 3
  slug: corespeed-io-get-well-known-oauth-protected-resource-mcp-response
jsonld:
- class_count: 2
  name: Corespeed Io Context
  property_count: 4
  slug: corespeed-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.corespeed.io requiring OAuth; 120 tools listed.
  name: CoreSpeed MCP server
  slug: mcp-gateway
modified: '2026-12-24'
name: CoreSpeed
nav: Providers
network: true
overview: 'CoreSpeed is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Agent Memory, and Connectors.


  The CoreSpeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoreSpeed''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 37 more developer resources.'
plans:
- name: CoreSpeed Plans Pricing
  plan_count: 4
  slug: corespeed-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: CoreSpeed Rate Limits
  slug: corespeed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: CoreSpeed API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: corespeed-io-rules
scopes:
- name: CoreSpeed Scopes
  scope_count: 4
  slug: corespeed-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 47.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoreSpeed Authentication
  slug: corespeed-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CoreSpeed Domain Security
  slug: corespeed-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: corespeed
  slug: corespeed-io-corespeed
  url: https://artifacts.apis.io/corespeed-io/skills/corespeed-io-corespeed.md
slug: corespeed-io
tags:
- Company
- MCP
- AI Agents
- Agent Memory
- Connectors
- OAuth
- Media Generation
- Web Scraping
- CLI
website: https://corespeed.io/
---
