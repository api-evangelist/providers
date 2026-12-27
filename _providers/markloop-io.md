---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets an AI agent list a user's Markloop workspaces, projects and documents, pull a document with its open comment threads, push new versions that mark addresse
  name: Markloop MCP Server
  slug: markloop-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/markloop-io/rate-limits/markloop-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/markloop-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/markloop-io/plans/markloop-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markloop-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/markloop-io/changelog/markloop-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/markloop-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/markloop-io/conventions/markloop-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/markloop-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/markloop-io/authentication/markloop-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/markloop-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/markloop-io/scopes/markloop-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/markloop-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/markloop-io/lifecycle/markloop-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/markloop-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/markloop-io/errors/markloop-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/markloop-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/markloop-io/conformance/markloop-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/markloop-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/markloop-io/llms/markloop-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markloop-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/markloop-io/mcp/markloop-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/markloop-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/markloop-io/well-known/markloop-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/markloop-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/markloop-io/hosts/markloop-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/markloop-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/markloop-io/integrations/markloop-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/markloop-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/markloop-io/vendors/markloop-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/markloop-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/markloop-io/security/markloop-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markloop-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markloop.io/
- group: docs
  title: ''
  type: Documentation
  url: https://markloop.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://markloop.io/docs/mcp-tools
- group: start
  title: ''
  type: GettingStarted
  url: https://markloop.io/docs/connect
- group: operate
  title: ''
  type: ChangeLog
  url: https://markloop.io/docs/changelog
- group: operate
  title: ''
  type: Support
  url: https://markloop.io/docs/troubleshooting
- group: company
  title: ''
  type: Blog
  url: https://markloop.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://markloop.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.markloop.io/register
- group: start
  title: ''
  type: Login
  url: https://app.markloop.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markloop.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markloop.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://markloop.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://markloop.io/terms-of-service
- group: other
  title: ''
  type: DataResidency
  url: https://markloop.io/docs/data-security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://markloop.io/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://markloop.io/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.markloop.io/api/mcp
  - status: 200
    url: https://markloop.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'Markloop is a review tool for the HTML documents and artifacts people make with AI: an agent publishes a self-contained HTML page to one link, reviewers comment on it in the browser without signing up, and the agent pulls the comment threads back and publishes the next version at the same link. Its developer surface is a remote MCP server (streamable HTTP at app.markloop.io/api/mcp, OAuth sign-in, no API keys) used from Claude, ChatGPT, Codex, Cursor, VS Code, Gemini CLI and Grok. Operated by an independent company based in Krakow, Poland, with data hosted in Europe.'
image: https://markloop.io/og-image.png?v=5
layout: provider
mcp_servers:
- description: Remote MCP server at app.markloop.io over streamable HTTP requiring OAuth; 17 tools listed.
  name: Markloop MCP Server
  slug: markloop
modified: '2026-12-25'
name: Markloop
nav: Providers
network: true
overview: 'Markloop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Document Review, and Collaboration.


  Markloop''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
plans:
- name: Markloop Plans Pricing
  plan_count: 3
  slug: markloop-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 10
  name: Markloop Rate Limits
  slug: markloop-io-rate-limits
scopes:
- name: Markloop Scopes
  scope_count: 4
  slug: markloop-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 36.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Markloop Authentication
  slug: markloop-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Markloop Domain Security
  slug: markloop-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markloop-io
tags:
- Company
- MCP
- AI Agents
- Document Review
- Collaboration
- Comments
- HTML
- Artifacts
website: https://markloop.io/
---
