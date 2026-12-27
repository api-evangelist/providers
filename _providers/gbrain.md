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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GBrain Cloud's remote MCP server at https://gbrain.io/mcp (streamable HTTP), one of the two documented ways into a GBrain workspace alongside the gbrainio command line. An AI connected to it reaches o
  name: GBrain Cloud MCP Server
  slug: gbrain-cloud-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/gbrain/rate-limits/gbrain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gbrain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gbrain/plans/gbrain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gbrain-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/gbrain/cli/gbrain-cli.yml
  title: ''
  type: CLI
  url: cli/gbrain-cli.yml
- group: operate
  href: https://artifacts.apis.io/gbrain/changelog/gbrain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gbrain-changelog.yml
- group: design
  href: https://artifacts.apis.io/gbrain/conventions/gbrain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gbrain-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gbrain.io/trust/security
- group: auth
  title: ''
  type: Security
  url: https://gbrain.io/trust/security
- group: auth
  href: https://artifacts.apis.io/gbrain/authentication/gbrain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gbrain-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gbrain/scopes/gbrain-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gbrain-scopes.yml
- group: design
  href: https://artifacts.apis.io/gbrain/lifecycle/gbrain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gbrain-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gbrain/errors/gbrain-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gbrain-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gbrain/conformance/gbrain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gbrain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gbrain/llms/gbrain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gbrain-llms.txt
- group: auth
  href: https://artifacts.apis.io/gbrain/well-known/gbrain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gbrain-security.txt
- group: agent
  href: https://artifacts.apis.io/gbrain/well-known/gbrain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gbrain-well-known.yml
- group: other
  href: https://artifacts.apis.io/gbrain/hosts/gbrain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gbrain-hosts.yml
- group: build
  href: https://artifacts.apis.io/gbrain/integrations/gbrain-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gbrain-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/gbrain/packages/gbrain-packages.yml
  title: ''
  type: SDKs
  url: packages/gbrain-packages.yml
- group: build
  href: https://artifacts.apis.io/gbrain/packages/gbrain-packages.yml
  title: ''
  type: Packages
  url: packages/gbrain-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/garrytan
- group: auth
  href: https://artifacts.apis.io/gbrain/security/gbrain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gbrain-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gbrain/security/gbrain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gbrain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gbrain/security/gbrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gbrain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gbrain.io
- group: docs
  title: ''
  type: Documentation
  url: https://gbrain.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://gbrain.io/docs/workspace/start
- group: commercial
  title: ''
  type: Pricing
  url: https://gbrain.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://gbrain.io/support
- group: start
  title: ''
  type: SignUp
  url: https://gbrain.io/start
- group: start
  title: ''
  type: Login
  url: https://gbrain.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gbrain.io/trust/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gbrain.io/trust/privacy
- group: other
  title: ''
  type: Leadership
  url: https://gbrain.io/about
- group: operate
  title: ''
  type: FAQ
  url: https://gbrain.io/faq
- group: build
  title: ''
  type: CLI
  url: https://gbrain.io/cli
- group: agent
  title: ''
  type: MCPServer
  url: https://gbrain.io/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://gbrain.io/llms.txt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/garrytan/gbrain
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gbrainio/
- group: other
  title: ''
  type: X
  url: https://x.com/gbrainio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@gbrainio
coverage:
  checked: '2026-12-16'
  detail: GBrain documents only an OAuth-gated remote MCP server (https://gbrain.io/mcp answers 401 to an anonymous call) and the gbrainio command line; no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is served on gbrain.io (/openapi.json 404), named in llms.txt or the manual, or present in the garrytan/gbrain repository.
  evidence:
  - status: 401
    url: https://gbrain.io/mcp
  - status: 404
    url: https://gbrain.io/openapi.json
  - status: 200
    url: https://gbrain.io/llms.txt
  - status: 200
    url: https://gbrain.io/.well-known/oauth-protected-resource
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: GBrain (gbrain.io) is a Y Combinator-backed team memory workspace co-founded by Brad Gessler, Garry Tan and Jamie Mercurio. It keeps one shared memory for a team as plain files the team owns, with skills for daily work and connected accounts such as Gmail, calendar and Slack, and exposes them inside the AI tools people already use (Claude, ChatGPT, Cursor, Codex) through an MCP server and a command line, with permission levels, expiring access and an activity log for every action.
image: https://ugw44luu.ogplus.net/
layout: provider
mcp_servers:
- description: ''
  name: GBrain MCP Server
  slug: mcp
modified: '2026-12-16'
name: GBrain
nav: Providers
network: true
overview: 'GBrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Management, Memory, and MCP.


  GBrain''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 34 more developer resources.'
plans:
- name: GBrain Plans Pricing
  plan_count: 3
  slug: gbrain-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: GBrain Rate Limits
  slug: gbrain-rate-limits
scopes:
- name: GBrain Scopes
  scope_count: 52
  slug: gbrain-scopes
  summary_line: 52 scopes
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    base: 43.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.6
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 86.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GBrain Authentication
  slug: gbrain-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: GBrain Domain Security
  slug: gbrain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GBrain Vulnerability Disclosure
  slug: gbrain-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GBrain Trust Center
  slug: gbrain-trust-center
  summary_line: GDPR
slug: gbrain
tags:
- Company
- Artificial Intelligence
- Knowledge Management
- Memory
- MCP
- Collaboration
- Command Line
website: https://gbrain.io
---
