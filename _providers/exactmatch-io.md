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
  - sandbox
  trial: false
  try_now: false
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
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server (streamable HTTP, JSON-RPC 2.0) exposing Exact Match audience discovery, identity resolution, enrichment, ICP analysis, export and account tools. Callable from MCP clients via OAuth '
  name: Exact Match MCP Server
  slug: exact-match-mcp-server
- description: Free developer sandbox of the Exact Match MCP server returning invented sample records with the real trait catalogue, authenticated with emdev_ sandbox keys or connector sign-in.
  name: Exact Match MCP Developer Sandbox
  slug: exact-match-mcp-sandbox
artifact_total: 9
common:
- group: auth
  title: ''
  type: Security
  url: https://mcp.exactmatch.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/exactmatch-io/security/exactmatch-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exactmatch-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/exactmatch-io/rate-limits/exactmatch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exactmatch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exactmatch-io/plans/exactmatch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exactmatch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exactmatch-io/conventions/exactmatch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exactmatch-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/exactmatch-io/sandbox/exactmatch-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/exactmatch-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/exactmatch-io/authentication/exactmatch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exactmatch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exactmatch-io/scopes/exactmatch-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/exactmatch-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/exactmatch-io/lifecycle/exactmatch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exactmatch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exactmatch-io/errors/exactmatch-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/exactmatch-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/exactmatch-io/llms/exactmatch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exactmatch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/exactmatch-io/mcp/exactmatch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exactmatch-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/exactmatch-io/well-known/exactmatch-io-mcpdev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exactmatch-io-mcpdev-security.txt
- group: auth
  href: https://artifacts.apis.io/exactmatch-io/well-known/exactmatch-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exactmatch-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/exactmatch-io/well-known/exactmatch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exactmatch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/exactmatch-io/hosts/exactmatch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exactmatch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/exactmatch-io/integrations/exactmatch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/exactmatch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exactmatch-io/vendors/exactmatch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exactmatch-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exactmatch-io/security/exactmatch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exactmatch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exactmatch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.exactmatch.io/docs/v2
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.exactmatch.io/docs/v2
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.exactmatch.io/docs/v2/tools/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.exactmatch.io/docs/v2/quickstart
- group: company
  title: ''
  type: Blog
  url: https://exactmatch.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://exactmatch.io/pricing
- group: start
  title: ''
  type: Login
  url: https://exactmatch.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.exactmatch.io/auth/signup/affiliate
- group: operate
  title: ''
  type: Support
  url: https://exactmatch.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exactmatch.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exactmatch.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://exactmatch.io/legal/customer-data-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://exactmatch.io/legal/customer-data-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://exactmatch.io/legal/data-processing
- group: other
  title: ''
  type: ExitAssistance
  url: https://exactmatch.io/legal/data-processing
created: '2026-12-25'
description: Exact Match (Exact Match Marketing, Inc.) is a US consumer and business data platform for identity resolution, audience building and contact enrichment, sold as four products (Audience ID, Clean ID, Predict ID, Site ID) on a shared data graph. Its developer surface is a remote Model Context Protocol server at mcp.exactmatch.io/mcp/v2, callable from MCP clients over OAuth 2.0 or as a plain JSON-RPC HTTP API with an X-API-Key, with tools for trait search, audience counts, identity resolution, enrichment, ICP lift analysis and async exports, plus a free developer sandbox with synthetic records.
image: https://exactmatch.io/opengraph-image?b87692ad37ea0dc8
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.exactmatch.io over streamable HTTP requiring OAuth; 40 tools listed.
  name: Exact Match MCP Server
  slug: io-exactmatch-mcp-exact-match
modified: '2026-12-25'
name: Exact Match
nav: Providers
network: true
overview: 'Exact Match is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Data, Identity Resolution, Data Enrichment, and Audience Intelligence.


  Exact Match''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Exact Match Plans Pricing
  plan_count: 5
  slug: exactmatch-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Exact Match Rate Limits
  slug: exactmatch-io-rate-limits
scopes:
- name: Exact Match Scopes
  scope_count: 1
  slug: exactmatch-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.13
      facet: regulatory
      mean: 15.1
      score: 49.3
      weight: 0.15
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.48
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Exact Match Authentication
  slug: exactmatch-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Exact Match Domain Security
  slug: exactmatch-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Exact Match Vulnerability Disclosure
  slug: exactmatch-io-vulnerability-disclosure
  summary_line: contact published
slug: exactmatch-io
tags:
- Company
- Consumer Data
- Identity Resolution
- Data Enrichment
- Audience Intelligence
- Marketing
- MCP
- B2B Data
website: https://exactmatch.io/
---
