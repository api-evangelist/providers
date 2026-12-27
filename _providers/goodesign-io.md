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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, protocol 2025-11-25) that gives Claude, Cursor, Codex or a custom agent access to Goodesign's room-editing and product-scene tools (list_tools, l
  name: Goodesign MCP Server
  slug: goodesign-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/goodesign-io/rate-limits/goodesign-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goodesign-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goodesign-io/plans/goodesign-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodesign-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goodesign-io/conventions/goodesign-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goodesign-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/goodesign-io/security/goodesign-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/goodesign-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goodesign-io/authentication/goodesign-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodesign-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/goodesign-io/scopes/goodesign-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/goodesign-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/goodesign-io/lifecycle/goodesign-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goodesign-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goodesign-io/conformance/goodesign-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodesign-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/goodesign-io/llms/goodesign-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodesign-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/goodesign-io/mcp/goodesign-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goodesign-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/goodesign-io/well-known/goodesign-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodesign-io-security.txt
- group: auth
  href: https://artifacts.apis.io/goodesign-io/well-known/goodesign-io-goodesign-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodesign-io-goodesign-security.txt
- group: agent
  href: https://artifacts.apis.io/goodesign-io/well-known/goodesign-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodesign-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodesign-io/hosts/goodesign-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/goodesign-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/goodesign-io/integrations/goodesign-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/goodesign-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/goodesign-io/vendors/goodesign-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/goodesign-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/goodesign-io/packages/goodesign-io-packages.yml
  title: ''
  type: SDKs
  url: packages/goodesign-io-packages.yml
- group: build
  href: https://artifacts.apis.io/goodesign-io/packages/goodesign-io-packages.yml
  title: ''
  type: Packages
  url: packages/goodesign-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/goodesign-io/security/goodesign-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goodesign-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goodesign-io/security/goodesign-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodesign-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodesign.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.goodesign.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodesign.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.goodesign.io/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.goodesign.io/help
- group: start
  title: ''
  type: SignUp
  url: https://www.goodesign.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.goodesign.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodesign.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodesign.io/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.goodesign.io/about
- group: operate
  title: ''
  type: Contact
  url: https://www.goodesign.io/contact
- group: agent
  title: ''
  type: LLMsTxt
  url: https://goodesign.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goodesign-io/
coverage:
  checked: '2026-12-25'
  detail: Goodesign's only developer surface is the remote MCP server documented at www.goodesign.io/mcp (endpoint www.goodesign.io/api/mcp, 405 to GET and 401 to an anonymous MCP call in pre-flight); the docs, llms.txt, server card and the showhoo/goodesign-mcp repo publish no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://www.goodesign.io/mcp
  - status: 200
    url: https://goodesign.io/llms.txt
  - status: 200
    url: https://www.goodesign.io/.well-known/mcp/server-card.json
  - status: 405
    url: https://www.goodesign.io/api/mcp
  - status: 404
    url: https://www.goodesign.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: 'Goodesign (Goodesign AI, goodesign.io) is an AI interior design and real-estate photo toolkit that redesigns a room from a single photo: virtual staging, restyles, renovation previews, object removal, sky replacement, upscaling and AI product scenes that place e-commerce product cutouts into photorealistic rooms. It publishes a remote Model Context Protocol server (Streamable HTTP) with API-key and OAuth 2.1 access so agents such as Claude, Cursor and Codex can call its editing tools. The site states it is designed and operated by Henan Showhoo Industrial Co., Ltd. (Ruzhou, Henan, China).'
image: https://www.goodesign.io/og-default.png
layout: provider
mcp_servers:
- description: Official Goodesign AI MCP server for AI virtual staging, interior redesign, photo enhancement, exterior edits and e-commerce product scene generation from a single photo. Offered both as a hosted Stre
  name: Goodesign MCP Server
  slug: goodesign-mcp-server
modified: '2026-12-25'
name: Goodesign
nav: Providers
network: true
overview: 'Goodesign is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Interior Design, Virtual Staging, and Real Estate.


  Goodesign''s developer surface includes authentication, documentation, pricing, engineering blog, support, signup flow, and 27 more developer resources.'
plans:
- name: Goodesign Plans Pricing
  plan_count: 6
  slug: goodesign-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 6
  name: Goodesign Rate Limits
  slug: goodesign-io-rate-limits
scopes:
- name: Goodesign Scopes
  scope_count: 3
  slug: goodesign-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 17.9
      score: 38.4
      weight: 0.15
    base: 35.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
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
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Goodesign Authentication
  slug: goodesign-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Goodesign Domain Security
  slug: goodesign-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Goodesign Vulnerability Disclosure
  slug: goodesign-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: goodesign-io
tags:
- Company
- Artificial Intelligence
- Interior Design
- Virtual Staging
- Real Estate
- Image Generation
- Product Photography
- MCP
website: https://www.goodesign.io/
---
