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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://coderbuds.com/api/v1
  baseurl_source: declared
  description: 'Coderbuds API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Coderbuds API
  slug: coderbuds-com-api
- description: Remote MCP server (streamable HTTP) that lets a coding agent read a team's Coderbuds delivery data -- review queue, deploy state, shipping norms -- while it works. Authenticated by OAuth (scope mcp:us
  name: Coderbuds MCP Server
  slug: coderbuds-mcp-server
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/coderbuds-com/rate-limits/coderbuds-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coderbuds-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coderbuds-com/plans/coderbuds-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coderbuds-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coderbuds-com/rules/coderbuds-com-rules.yml
  title: ''
  type: Spectral
  url: rules/coderbuds-com-rules.yml
- group: design
  href: https://artifacts.apis.io/coderbuds-com/vocabulary/coderbuds-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coderbuds-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coderbuds-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coderbuds-com/conventions/coderbuds-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coderbuds-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coderbuds-com/authentication/coderbuds-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coderbuds-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coderbuds-com/scopes/coderbuds-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coderbuds-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/coderbuds-com/lifecycle/coderbuds-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coderbuds-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coderbuds-com/lifecycle/coderbuds-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coderbuds-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coderbuds-com/errors/coderbuds-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coderbuds-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coderbuds-com/conformance/coderbuds-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coderbuds-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/coderbuds-com/overlays/coderbuds-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coderbuds-com-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coderbuds-com/llms/coderbuds-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coderbuds-com-llms.txt
- group: build
  href: https://artifacts.apis.io/coderbuds-com/mcp/coderbuds-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coderbuds-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coderbuds-com/mcp/coderbuds-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coderbuds-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coderbuds-com/well-known/coderbuds-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coderbuds-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coderbuds-com/hosts/coderbuds-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coderbuds-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coderbuds-com/integrations/coderbuds-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coderbuds-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coderbuds-com/vendors/coderbuds-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coderbuds-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/coderbuds-com/packages/coderbuds-com-packages.yml
  title: ''
  type: SDKs
  url: packages/coderbuds-com-packages.yml
- group: build
  href: https://artifacts.apis.io/coderbuds-com/packages/coderbuds-com-packages.yml
  title: ''
  type: Packages
  url: packages/coderbuds-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/coderbuds-com/security/coderbuds-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coderbuds-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coderbuds.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coderbuds.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://coderbuds.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://coderbuds.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://coderbuds.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://coderbuds.com/docs/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://coderbuds.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://coderbuds.com/register
- group: start
  title: ''
  type: Login
  url: https://coderbuds.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coderbuds
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/coderbuds
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coderbuds.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coderbuds.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://coderbuds.com/docs/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://coderbuds.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/coderbuds-com/terms/coderbuds-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coderbuds-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coderbuds-com/privacy/coderbuds-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coderbuds-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coderbuds-com/eligibility/coderbuds-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coderbuds-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coderbuds/claude-plugin
created: '2026-11-04'
description: Coderbuds is a delivery-insight platform for engineering teams that measures DORA and SPACE metrics, runs AI code review, and publishes shipping standards that coding agents can read. It connects to GitHub, Bitbucket, Jira, Linear, Slack and Microsoft Teams, exposes an MCP server and Claude Code plugin for agents such as Cursor, Codex and Copilot, and offers a REST API (monthly metrics endpoint at coderbuds.com/api/v1) authenticated with API tokens.
image: https://coderbuds.com/og-image/e4dac729f7b809483673647460392119.jpeg
layout: provider
mcp_servers:
- description: Official remote MCP server (streamable HTTP) operated by Coderbuds at https://coderbuds.com/mcp/insights. Tools, prompts and auth requirement are taken verbatim from the provider's published server ca
  name: Coderbuds MCP Server
  slug: coderbuds-mcp-server
modified: '2026-11-04'
name: Coderbuds
nav: Providers
network: true
overview: 'Coderbuds is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DORA Metrics, Engineering Metrics, Developer Productivity, and Code Review.


  The Coderbuds catalog on APIs.io includes 1 Spectral governance ruleset.


  Coderbuds'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Coderbuds Plans Pricing
  plan_count: 2
  slug: coderbuds-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Coderbuds Rate Limits
  slug: coderbuds-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Coderbuds API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: coderbuds-com-rules
scopes:
- name: Coderbuds Scopes
  scope_count: 1
  slug: coderbuds-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    base: 44.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.7
  coverage:
    artifact_dirs: 29
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 13.5
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    conformance: first-party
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
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coderbuds Authentication
  slug: coderbuds-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Coderbuds Domain Security
  slug: coderbuds-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: check-change-fit
  slug: check-change-fit
- name: report-ai-usage
  slug: report-ai-usage
- name: set-up-repository
  slug: set-up-repository
- name: team-status
  slug: team-status
slug: coderbuds-com
tags:
- Company
- DORA Metrics
- Engineering Metrics
- Developer Productivity
- Code Review
- AI Agents
- MCP
- Software Engineering Intelligence
website: https://coderbuds.com/
---
