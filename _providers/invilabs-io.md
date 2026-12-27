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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Invi Labs Agentic Access
  operation_count: 6
  slug: invilabs-io-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf, Gemini CLI and other MCP clients take screenshots, tap, swipe, type and open apps on
  name: Invi Labs MCP Server
  slug: invilabs-io-mcp-server
- baseURL: https://api.invilabs.io
  baseurl_source: declared
  description: The auth API from Invi Labs, for auth.
  name: Invi Labs Auth API
  slug: invilabs-io-auth-api
- baseURL: https://api.invilabs.io
  baseurl_source: declared
  description: The billing API from Invi Labs, for billing.
  name: Invi Labs Billing API
  slug: invilabs-io-billing-api
- baseURL: https://api.invilabs.io
  baseurl_source: declared
  description: The system API from Invi Labs, for system.
  name: Invi Labs System API
  slug: invilabs-io-system-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/invilabs-io/agentic-access/invilabs-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invilabs-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/invilabs-io/rate-limits/invilabs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invilabs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/invilabs-io/plans/invilabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invilabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/rules/invilabs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/invilabs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/json-ld/invilabs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invilabs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/invilabs-io/vocabulary/invilabs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invilabs-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/data-model/invilabs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invilabs-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/invilabs-io/changelog/invilabs-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/invilabs-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/conventions/invilabs-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/invilabs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/conventions/invilabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/invilabs-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/invilabs-io/scopes/invilabs-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/invilabs-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/invilabs-io/lifecycle/invilabs-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/invilabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/lifecycle/invilabs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invilabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/errors/invilabs-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/invilabs-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/errors/invilabs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invilabs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invilabs-io/conformance/invilabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invilabs-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/invilabs-io/overlays/invilabs-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/invilabs-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/invilabs-io/llms/invilabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invilabs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/invilabs-io/mcp/invilabs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/invilabs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/invilabs-io/mcp/invilabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/invilabs-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/invilabs-io/well-known/invilabs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invilabs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/invilabs-io/hosts/invilabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/invilabs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/invilabs-io/integrations/invilabs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/invilabs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/invilabs-io/vendors/invilabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/invilabs-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/invilabs-io/packages/invilabs-io-packages.yml
  title: ''
  type: SDKs
  url: packages/invilabs-io-packages.yml
- group: build
  href: https://artifacts.apis.io/invilabs-io/packages/invilabs-io-packages.yml
  title: ''
  type: Packages
  url: packages/invilabs-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/invilabs-io/authentication/invilabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invilabs-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://invilabs.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://invilabs.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://sdk.invilabs.io/
- group: docs
  title: ''
  type: APIReference
  url: https://sdk.invilabs.io/reference/actions/
- group: start
  title: ''
  type: GettingStarted
  url: https://sdk.invilabs.io/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://invilabs.io/pricing.md
- group: start
  title: ''
  type: Login
  url: https://panel.invilabs.io/login
- group: start
  title: ''
  type: SignUp
  url: https://panel.invilabs.io/signup?next=%2Fwelcome%3Fintent%3Dengineer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invilabs.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invilabs.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://sdk.invilabs.io/downloads/
- group: auth
  href: https://artifacts.apis.io/invilabs-io/security/invilabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invilabs-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://invilabs.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.invilabs.io/openapi.json
  - status: 401
    url: https://api.invilabs.io/mcp
  - status: 401
    url: https://api.invilabs.io/v1/graphql
  - status: 200
    url: https://invilabs.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Invi Labs connects physical iPhones to one web dashboard so people and AI agents can control real Apple devices remotely. Customers connect their own stock iPhones with the Invi Dongle hardware, link jailbroken iPhones with the Invi Link tweak, or rent a hosted iPhone. Developers drive the phones through a hosted Model Context Protocol server at api.invilabs.io/mcp (OAuth sign-in or Bearer API key) and the invilabs Python SDK on PyPI, which expose screenshots, taps, swipes, typing, app launching, OCR and optional AI actions billed in AI credits. The control-plane API (internally named iosframe) publishes an OpenAPI 3.1 document covering health checks, authentication and billing top-ups.
image: https://invilabs.io/opengraph-image?161e662c634d8da6
json_schemas:
- name: handlers.DepositRequest
  property_count: 2
  slug: invilabs-io-handlers-deposit-request
- name: handlers.DepositResponse
  property_count: 4
  slug: invilabs-io-handlers-deposit-response
- name: handlers.LoginRequest
  property_count: 2
  slug: invilabs-io-handlers-login-request
- name: handlers.LoginResponse
  property_count: 3
  slug: invilabs-io-handlers-login-response
- name: handlers.SignupRequest
  property_count: 4
  slug: invilabs-io-handlers-signup-request
- name: handlers.SignupResponse
  property_count: 2
  slug: invilabs-io-handlers-signup-response
jsonld:
- class_count: 7
  name: Invilabs Io Context
  property_count: 14
  slug: invilabs-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.invilabs.io over streamable HTTP requiring OAuth; 12 tools listed.
  name: Invi Labs iPhones
  slug: invi-labs-iphones
modified: '2026-12-25'
name: Invi Labs
nav: Providers
network: true
overview: 'Invi Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auth API, Billing API, System API, and 1 more. Tagged areas include Company, I Phone, Mobile Devices, Device Automation, and MCP.


  The Invi Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Invi Labs'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Invi Labs Plans Pricing
  plan_count: 3
  slug: invilabs-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Invi Labs Rate Limits
  slug: invilabs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Invi Labs API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: invilabs-io-rules
scopes:
- name: Invi Labs Scopes
  scope_count: 3
  slug: invilabs-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.94
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Invi Labs Authentication
  slug: invilabs-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Invi Labs Domain Security
  slug: invilabs-io-domain-security
  summary_line: TLSv1.3
slug: invilabs-io
tags:
- Company
- I Phone
- Mobile Devices
- Device Automation
- MCP
- AI Agents
- Remote Access
- Python SDK
website: https://invilabs.io/
---
