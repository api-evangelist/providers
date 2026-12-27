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
  band: agent-aware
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
    idempotency: documented
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Single Streamable HTTP MCP endpoint (JSON-RPC 2.0 over POST) over CongressMCP's independently operated federal and 50-state legislative data snapshot; the docs say it starts with fifty-six research to
  name: CongressMCP MCP Server
  slug: congressmcp-mcp-server
- description: The docs state the saved-research rows are also available over REST with a session or API key (GET/POST /api/v1/workspaces/:wsId/research, GET /api/v1/workspaces/:wsId/research/search?q=, and GET/PATC
  name: CongressMCP Workspace Research REST API
  slug: congressmcp-workspace-research-rest-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/congressmcp-com/rate-limits/congressmcp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/congressmcp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/congressmcp-com/plans/congressmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/congressmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/congressmcp-com/conventions/congressmcp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/congressmcp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/congressmcp-com/conventions/congressmcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/congressmcp-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.congressmcp.com/support#security
- group: auth
  href: https://artifacts.apis.io/congressmcp-com/authentication/congressmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/congressmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/congressmcp-com/scopes/congressmcp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/congressmcp-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/congressmcp-com/conformance/congressmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/congressmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/congressmcp-com/mcp/congressmcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/congressmcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/congressmcp-com/well-known/congressmcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/congressmcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/congressmcp-com/well-known/congressmcp-com-congressmcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/congressmcp-com-congressmcp-security.txt
- group: auth
  href: https://artifacts.apis.io/congressmcp-com/well-known/congressmcp-com-components-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/congressmcp-com-components-security.txt
- group: agent
  href: https://artifacts.apis.io/congressmcp-com/well-known/congressmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/congressmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/congressmcp-com/hosts/congressmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/congressmcp-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/congressmcp-com/integrations/congressmcp-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/congressmcp-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/congressmcp-com/vendors/congressmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/congressmcp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/congressmcp-com/security/congressmcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/congressmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/congressmcp-com/security/congressmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/congressmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://congressmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://congressmcp.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://congressmcp.com/connect
- group: operate
  title: ''
  type: Support
  url: https://www.congressmcp.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://congressmcp.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://congressmcp.com/start
- group: start
  title: ''
  type: Login
  url: https://congressmcp.com/start?mode=signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://congressmcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://congressmcp.com/privacy
- group: commercial
  href: https://artifacts.apis.io/congressmcp-com/terms/congressmcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/congressmcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/congressmcp-com/privacy/congressmcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/congressmcp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/congressmcp-com/eligibility/congressmcp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/congressmcp-com-eligibility.yml
created: '2026-11-04'
description: CongressMCP is an independently operated legislative-data service that connects Claude, ChatGPT, Cursor, VS Code, Codex, Grok or any MCP client to federal (Congress.gov) and 50-state plus District of Columbia legislative research, bill tracking and an AI-maintained workspace. It exposes a single Streamable HTTP MCP endpoint (https://www.congressmcp.com/mcp) with OAuth sign-in, serving tools such as bill, member and vote context, state bills, legislators and votes, and dataset query/search over its own snapshot of more than 600,000 federal and state bills. A free plan covers federal records; paid plans add states, intelligence and tracking.
image: https://congressmcp.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: CongressMCP's official hosted Streamable HTTP MCP server over its owned federal and 50-state + DC legislative snapshot. The docs say it starts with fifty-six research tools and expands to 221 tools wh
  name: CongressMCP MCP Server
  slug: congressmcp-mcp-server
modified: '2026-11-04'
name: CongressMCP
nav: Providers
network: true
overview: 'CongressMCP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legislation, Government, Congress, and State Legislatures.


  CongressMCP''s developer surface includes authentication, documentation, getting-started guide, support, pricing, signup flow, and 24 more developer resources.'
plans:
- name: CongressMCP Plans Pricing
  plan_count: 7
  slug: congressmcp-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: CongressMCP Rate Limits
  slug: congressmcp-com-rate-limits
scopes:
- name: CongressMCP Scopes
  scope_count: 7
  slug: congressmcp-com-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.46
      facet: regulatory
      mean: 13.3
      score: 36.4
      weight: 0.15
    base: 35.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 70.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CongressMCP Authentication
  slug: congressmcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CongressMCP Domain Security
  slug: congressmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CongressMCP Vulnerability Disclosure
  slug: congressmcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: congressmcp-com
tags:
- Company
- Legislation
- Government
- Congress
- State Legislatures
- Bill Tracking
- MCP
- Artificial Intelligence
- Policy Research
website: https://congressmcp.com/
---
