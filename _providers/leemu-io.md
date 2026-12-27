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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.leemu.io
  baseurl_source: declared
  description: 'Leemu public REST API v1 for reading OKR data: list objectives, key results and check-ins with pagination and filtering, authenticated with bearer API tokens generated in workspace settings; webhooks '
  name: Leemu OKRs API
  slug: leemu-io-api
- description: Remote MCP server (streamable HTTP) that lets Claude, Cursor and other MCP clients read OKRs, submit key-result check-ins, create objectives and generate progress reports with the signed-in user's per
  name: Leemu OKRs MCP Server
  slug: leemu-mcp-server
artifact_total: 13
asyncapis:
- description: ''
  name: Leemu Io Webhooks
  slug: leemu-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/leemu-io/rate-limits/leemu-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leemu-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leemu-io/plans/leemu-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leemu-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leemu-io/rules/leemu-io-rules.yml
  title: ''
  type: Spectral
  url: rules/leemu-io-rules.yml
- group: design
  href: https://artifacts.apis.io/leemu-io/vocabulary/leemu-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leemu-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leemu-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leemu-io/asyncapi/leemu-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leemu-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leemu-io/conventions/leemu-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leemu-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://leemu.io/security
- group: auth
  href: https://artifacts.apis.io/leemu-io/authentication/leemu-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leemu-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leemu-io/scopes/leemu-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leemu-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/leemu-io/lifecycle/leemu-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leemu-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leemu-io/conformance/leemu-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leemu-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/leemu-io/mcp/leemu-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/leemu-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/leemu-io/mcp/leemu-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leemu-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leemu-io/well-known/leemu-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leemu-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/leemu-io/hosts/leemu-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leemu-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/leemu-io/integrations/leemu-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/leemu-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/leemu-io/vendors/leemu-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leemu-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leemu-io/security/leemu-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leemu-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leemu-io/security/leemu-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leemu-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leemu-io/security/leemu-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leemu-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leemu.io/
- group: docs
  title: ''
  type: Documentation
  url: https://leemu.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://leemu.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://leemu.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://leemu.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.leemu.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.leemu.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leemu.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leemu.io/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://leemu.io/security
- group: operate
  title: ''
  type: HelpCenter
  url: https://leemu.tawk.help/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leemu/
- group: other
  title: ''
  type: X
  url: https://x.com/LeemuOKR
- group: company
  title: ''
  type: About
  url: https://leemu.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://leemu.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://leemu.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://leemu.io/security
- group: other
  title: ''
  type: AITransparency
  url: https://leemu.io/docs/mcp
- group: other
  href: https://artifacts.apis.io/leemu-io/regulatory/leemu-io-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/leemu-io-regulatory-posture.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.leemu.io/api/mcp
  - status: 200
    url: https://leemu.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Leemu is an AI-powered OKR platform for startups and small teams, developed and operated by ULTER Solutions Inc. (Vancouver, BC). It drafts objectives and key results with an AI Co-Author, tracks progress through check-ins, and connects to Slack, Microsoft Teams, Jira and Google Calendar. Developers can reach it through a remote MCP server for AI assistants (OAuth sign-in) and a token-authenticated public REST API (v1) with signed webhooks.
image: https://leemu.io/images/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.leemu.io over streamable HTTP requiring OAuth; 1 tool listed.
  name: Leemu OKRs MCP server
  slug: leemu-okrs-mcp-server
modified: '2026-12-25'
name: Leemu
nav: Providers
network: true
overview: 'Leemu is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including OKRs API, and 1 more. Tagged areas include Company, OKRs, Goal Management, Productivity, and MCP.


  The Leemu catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Leemu''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Leemu Plans Pricing
  plan_count: 3
  slug: leemu-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Leemu Rate Limits
  slug: leemu-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Leemu API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: leemu-io-rules
scopes:
- name: Leemu Scopes
  scope_count: 15
  slug: leemu-io-scopes
  summary_line: 15 scopes
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.06
      facet: regulatory
      mean: 15.1
      score: 55.5
      weight: 0.15
    base: 45.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.27
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 20.3
    developer_ergonomics: 41.3
    discoverability: 68.3
    operational_transparency: 45.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Leemu Authentication
  slug: leemu-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Leemu Domain Security
  slug: leemu-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Leemu Vulnerability Disclosure
  slug: leemu-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Leemu Trust Center
  slug: leemu-io-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: review-okr-progress
  slug: leemu-io-review-okr-progress
  url: https://artifacts.apis.io/leemu-io/skills/leemu-io-review-okr-progress.md
slug: leemu-io
tags:
- Company
- OKRs
- Goal Management
- Productivity
- MCP
- Artificial Intelligence
- Performance Management
website: https://leemu.io/
---
