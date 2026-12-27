---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    error_semantics: documented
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
  score: 39.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The ClosedMCP API reference documents a single remote Model Context Protocol endpoint (POST /mcp for initialize, tools/list and tools/call, GET /mcp for a tool-change event stream) authenticated with '
  name: ClosedMCP API
  slug: closedmcp-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/closedmcp-com/rate-limits/closedmcp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/closedmcp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/closedmcp-com/plans/closedmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/closedmcp-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/closedmcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/closedmcp-com/conventions/closedmcp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/closedmcp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/closedmcp-com/conventions/closedmcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/closedmcp-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/closedmcp-com/sandbox/closedmcp-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/closedmcp-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://closedmcp.com/security
- group: auth
  href: https://artifacts.apis.io/closedmcp-com/authentication/closedmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/closedmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/closedmcp-com/scopes/closedmcp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/closedmcp-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/closedmcp-com/lifecycle/closedmcp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/closedmcp-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/closedmcp-com/errors/closedmcp-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/closedmcp-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/closedmcp-com/conformance/closedmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/closedmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/closedmcp-com/llms/closedmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/closedmcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/closedmcp-com/well-known/closedmcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/closedmcp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/closedmcp-com/well-known/closedmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/closedmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/closedmcp-com/hosts/closedmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/closedmcp-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/closedmcp-com/integrations/closedmcp-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/closedmcp-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/closedmcp-com/packages/closedmcp-com-packages.yml
  title: ''
  type: Packages
  url: packages/closedmcp-com-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://closedmcp.com/console/audit
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@closedmcp/sdk
- group: auth
  href: https://artifacts.apis.io/closedmcp-com/security/closedmcp-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/closedmcp-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/closedmcp-com/security/closedmcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/closedmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/closedmcp-com/security/closedmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/closedmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://closedmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://closedmcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://closedmcp.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://closedmcp.com/docs/connect
- group: start
  title: ''
  type: Login
  url: https://closedmcp.com/login?callbackURL=%2Fconsole%2Fsetup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://closedmcp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://closedmcp.com/terms
- group: auth
  title: ''
  type: Security
  url: https://closedmcp.com/security
- group: commercial
  href: https://artifacts.apis.io/closedmcp-com/terms/closedmcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/closedmcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/closedmcp-com/privacy/closedmcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/closedmcp-com-privacy-policy.yml
created: '2026-11-04'
description: ClosedMCP, operated by CanpAI, is a managed gateway for Model Context Protocol (MCP) servers that gives a company one place to add, approve and control every MCP its team uses across AI apps such as Claude, ChatGPT, Cursor, Claude Code and Codex. Teams connect a single remote MCP endpoint (https://closedmcp.com/mcp) and sign in once; company keys and tokens stay encrypted in ClosedMCP, every tool call runs as the individual user and is logged, and admins can remove a person, block an AI app or turn off an MCP everywhere at once. Its Serverless MCP feature lets an AI build, test and publish a custom MCP that ClosedMCP hosts in a sealed sandbox. It also publishes an API reference and an SDK for builders, and is free during early access.
image: https://closedmcp.com/og-image.png?v=2
layout: provider
mcp_servers:
- description: ''
  name: ClosedMCP MCP Server
  slug: mcp
modified: '2026-11-04'
name: ClosedMCP
nav: Providers
network: true
overview: 'ClosedMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Gateways, and Access Control.


  ClosedMCP''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: ClosedMCP Plans Pricing
  plan_count: 1
  slug: closedmcp-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: ClosedMCP Rate Limits
  slug: closedmcp-com-rate-limits
scopes:
- name: ClosedMCP Scopes
  scope_count: 2
  slug: closedmcp-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    base: 40.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.23
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClosedMCP Authentication
  slug: closedmcp-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ClosedMCP Domain Security
  slug: closedmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ClosedMCP Vulnerability Disclosure
  slug: closedmcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ClosedMCP Trust Center
  slug: closedmcp-com-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: closedmcp-basics
  slug: closedmcp-com-closedmcp-basics
  url: https://artifacts.apis.io/closedmcp-com/skills/closedmcp-com-closedmcp-basics.md
- name: closedmcp-builder
  slug: closedmcp-com-closedmcp-builder
  url: https://artifacts.apis.io/closedmcp-com/skills/closedmcp-com-closedmcp-builder.md
slug: closedmcp-com
tags:
- Company
- MCP
- AI Agents
- Gateways
- Access Control
- Serverless
- Developer Tools
website: https://closedmcp.com/
---
