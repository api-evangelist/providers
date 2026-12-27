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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Wular Agentic Access
  operation_count: 9
  slug: wular-ai-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://auth.wular.ai
  baseurl_source: declared
  description: The Events API from Wular, for events.
  name: Wular Events API
  slug: wular-ai-events-api
- baseURL: https://auth.wular.ai
  baseurl_source: declared
  description: The Me API from Wular, for me.
  name: Wular Me API
  slug: wular-ai-me-api
- baseURL: https://auth.wular.ai
  baseurl_source: declared
  description: The Organizations API from Wular, for organizations.
  name: Wular Organizations API
  slug: wular-ai-organizations-api
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/wular-ai/integrations/wular-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wular-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/wular-ai/agentic-access/wular-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wular-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wular-ai/rate-limits/wular-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wular-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wular-ai/plans/wular-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wular-ai-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/wular-ai/plans/wular-ai-coder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wular-ai-coder-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wular-ai/rules/wular-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/wular-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/wular-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/wular-ai/cli/wular-ai-cli.yml
  title: ''
  type: CLI
  url: cli/wular-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/wular-ai/conventions/wular-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wular-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/wular-ai/conventions/wular-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wular-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/wular-ai/sandbox/wular-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wular-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wular-ai/errors/wular-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wular-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wular-ai/errors/wular-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wular-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wular-ai/conformance/wular-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wular-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/wular-ai/overlays/wular-ai-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wular-ai-auth-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wular-ai/llms/wular-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wular-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/wular-ai/llms/wular-ai-coder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wular-ai-coder-llms.txt
- group: build
  href: https://artifacts.apis.io/wular-ai/mcp/wular-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wular-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/wular-ai/well-known/wular-ai-coder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wular-ai-coder-security.txt
- group: auth
  href: https://artifacts.apis.io/wular-ai/well-known/wular-ai-auth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wular-ai-auth-security.txt
- group: agent
  href: https://artifacts.apis.io/wular-ai/well-known/wular-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wular-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wular-ai/hosts/wular-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wular-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wular-ai/vendors/wular-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wular-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/wular-ai/packages/wular-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/wular-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/wular-ai/packages/wular-ai-packages.yml
  title: ''
  type: Packages
  url: packages/wular-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/wular-ai/scopes/wular-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wular-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wular-ai/authentication/wular-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wular-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wular-ai/security/wular-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wular-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wular.ai/
- group: docs
  title: Wular Auth Docs
  type: Documentation
  url: https://auth.wular.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://auth.wular.ai/docs/quickstart
- group: docs
  title: Wular Auth Workspaces API
  type: APIReference
  url: https://auth.wular.ai/docs/workspaces-api
- group: docs
  title: Wular Auth Admin API
  type: APIReference
  url: https://auth.wular.ai/docs/admin-api
- group: operate
  title: ''
  type: RateLimits
  url: https://auth.wular.ai/docs/limits
- group: agent
  title: Wular Auth MCP server docs
  type: MCPServer
  url: https://auth.wular.ai/docs/mcp
- group: commercial
  title: Wular Auth Pricing
  type: Pricing
  url: https://auth.wular.ai/pricing
- group: docs
  title: Wular Coder Docs
  type: Documentation
  url: https://coder.wular.ai/docs
- group: commercial
  title: Wular Coder Pricing
  type: Pricing
  url: https://coder.wular.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://auth.wular.ai/auth/sign-in?cb=https%3A%2F%2Fapp.wular.ai%2Fhome
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wular.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wular.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:contact@wular.ai
created: '2026-12-24'
description: 'Wular (wular.ai) builds an agent-first workspace for data, execution and intelligence: a self-hostable platform bringing data sources, a common warehouse and file store, dashboards and reports, scripts, notebooks and pipelines, private models and agents into one workspace, currently in invite-only closed alpha with an enterprise self-host licence. Its hosted services include Wular Auth, an OpenID Connect sign-in service ("Sign in with Wular") that gives people and AI agents a Wular ID, with test mode, app verification, scopes, a Workspaces API, an Admin API and a remote MCP server (ai.wular/auth in the MCP registry), and Wular Coder, a runtime that turns any model into an agent you own, run in Coder Cloud or self-hosted, with a CLI, SDK and npm-distributed MCP server.'
image: https://www.wular.ai/logo-light.svg
layout: provider
mcp_servers:
- description: ''
  name: Wular Auth MCP server docs
  slug: wular-auth-mcp-server-docs
- description: Read the docs and test mode, and manage workspaces, members, apps and agents.
  name: Wular Auth MCP server
  slug: ai-wular-auth
modified: '2026-12-24'
name: Wular
nav: Providers
network: true
overview: 'Wular publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Events API, Me API, and Organizations API. Tagged areas include Company, Authentication, OpenID Connect, Identity, and AI Agents.


  The Wular catalog on APIs.io includes 1 Spectral governance ruleset.


  Wular''s developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, API reference, pricing, and 35 more developer resources.'
plans:
- name: Wular Coder Plans Pricing
  plan_count: 3
  slug: wular-ai-coder-plans-pricing
- name: Wular Plans Pricing
  plan_count: 3
  slug: wular-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 8
  name: Wular Rate Limits
  slug: wular-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Wular API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: wular-ai-rules
scopes:
- name: Wular Scopes
  scope_count: 6
  slug: wular-ai-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.08
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wular Authentication
  slug: wular-ai-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Wular Domain Security
  slug: wular-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: wular-auth-sign-in
  slug: wular-ai-auth-sign-in
  url: https://artifacts.apis.io/wular-ai/skills/wular-ai-auth-sign-in.md
- name: coder
  slug: wular-ai-coder
  url: https://artifacts.apis.io/wular-ai/skills/wular-ai-coder.md
- name: wular-ai-manage-app-users
  slug: wular-ai-manage-app-users
  url: https://artifacts.apis.io/wular-ai/skills/wular-ai-manage-app-users.md
- name: wular-ai-read-workspace-roles
  slug: wular-ai-read-workspace-roles
  url: https://artifacts.apis.io/wular-ai/skills/wular-ai-read-workspace-roles.md
- name: wular-ai-track-agent-activity
  slug: wular-ai-track-agent-activity
  url: https://artifacts.apis.io/wular-ai/skills/wular-ai-track-agent-activity.md
slug: wular-ai
tags:
- Company
- Authentication
- OpenID Connect
- Identity
- AI Agents
- MCP
- Data Platform
- Self-Hosted
website: https://wular.ai/
---
