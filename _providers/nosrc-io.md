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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server through which AI agents validate SPECs, read the handler contract, deploy, update, roll back, export and delete nosrc.io apps, and read their egress allowlist, secret
  name: nosrc MCP Server
  slug: nosrc-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/nosrc-io/rate-limits/nosrc-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nosrc-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nosrc-io/plans/nosrc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nosrc-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nosrc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nosrc-io/conventions/nosrc-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nosrc-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/nosrc-io/sandbox/nosrc-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nosrc-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/nosrc-io/authentication/nosrc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nosrc-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nosrc-io/scopes/nosrc-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nosrc-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nosrc-io/lifecycle/nosrc-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nosrc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nosrc-io/conformance/nosrc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nosrc-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nosrc-io/mcp/nosrc-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nosrc-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nosrc-io/well-known/nosrc-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nosrc-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nosrc-io/hosts/nosrc-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nosrc-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nosrc-io/integrations/nosrc-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nosrc-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nosrc-io/vendors/nosrc-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nosrc-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nosrc.io/
- group: auth
  href: https://artifacts.apis.io/nosrc-io/security/nosrc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nosrc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nosrc.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://nosrc.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://nosrc.io/#/signup
- group: start
  title: ''
  type: Login
  url: https://nosrc.io/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nosrc.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nosrc.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nosrc-io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/nosrc-io/nosrc-skills
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/nosrc-io/nosrc-examples
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nosrc.io/privacy
created: '2026-12-25'
description: 'nosrc.io, operated by Steady Infrastructure LLC (Albuquerque, New Mexico), is a spec-driven edge runtime for AI agents: an agent writes a SPEC with endpoints and verification cases plus a JavaScript handler over a remote, OAuth-protected MCP server, nosrc runs the SPEC checks before publishing, and the app goes live at https://nosrc.app/a/<slug> with rollback to earlier versions, per-app KV storage, dashboard-managed secrets, allowlisted outbound fetch and an export_app path to self-host on open-source workerd.'
image: https://nosrc.io/logo.png
layout: provider
mcp_servers:
- description: Build, verify, and deploy live endpoints for AI agents over MCP
  name: nosrc.io MCP Server
  slug: io-nosrc-nosrc
modified: '2026-12-25'
name: nosrc.io
nav: Providers
network: true
overview: 'nosrc.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Serverless, and Edge Computing.


  nosrc.io''s developer surface includes sandbox, authentication, pricing, signup flow, documentation, code examples, and 20 more developer resources.'
plans:
- name: nosrc.io Plans Pricing
  plan_count: 4
  slug: nosrc-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 8
  name: nosrc.io Rate Limits
  slug: nosrc-io-rate-limits
scopes:
- name: nosrc.io Scopes
  scope_count: 4
  slug: nosrc-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 36.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: nosrc.io Authentication
  slug: nosrc-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: nosrc.io Domain Security
  slug: nosrc-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: nosrc-apps
  slug: nosrc-io-nosrc-apps
  url: https://artifacts.apis.io/nosrc-io/skills/nosrc-io-nosrc-apps.md
slug: nosrc-io
tags:
- Company
- MCP
- AI Agents
- Serverless
- Edge Computing
- Webhook
- Hosting
- Developer Tools
website: https://nosrc.io/
---
