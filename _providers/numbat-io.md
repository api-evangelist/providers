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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only remote Model Context Protocol server that lets Claude, ChatGPT and other MCP clients query a Numbat workspace's traffic, visitors, ad signals, CRM status and install status. Authenticated by
  name: Numbat MCP Server
  slug: numbat-mcp-server
- description: Browser JavaScript API for the Numbat website tracking script, documented as numbat("track", name), numbat("identify", fields) and numbat("consent", value) plus the data-numbat-ignore and data-numbat-
  name: Numbat JavaScript API
  slug: numbat-javascript-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/numbat-io/rate-limits/numbat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/numbat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/numbat-io/plans/numbat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numbat-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/numbat-io/conventions/numbat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/numbat-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/numbat-io/authentication/numbat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numbat-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/numbat-io/scopes/numbat-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/numbat-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/numbat-io/lifecycle/numbat-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/numbat-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/numbat-io/errors/numbat-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/numbat-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/numbat-io/conformance/numbat-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numbat-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numbat-io/llms/numbat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numbat-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/numbat-io/mcp/numbat-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/numbat-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/numbat-io/well-known/numbat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numbat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/numbat-io/hosts/numbat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/numbat-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/numbat-io/integrations/numbat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/numbat-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/numbat-io/vendors/numbat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/numbat-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/numbat-io/security/numbat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numbat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numbat.io/
- group: docs
  title: ''
  type: Documentation
  url: https://numbat.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://numbat.io/docs/get-started/quick-start
- group: docs
  title: JavaScript API
  type: APIReference
  url: https://numbat.io/docs/tracking/javascript-api
- group: company
  title: ''
  type: Blog
  url: https://numbat.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://numbat.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://numbat.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.numbat.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.numbat.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numbat.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numbat.io/privacy
coverage:
  checked: '2026-12-25'
  detail: Numbat's docs (llms.txt, llms-full.txt and markdown pages) describe only a browser JavaScript tracker API and a remote MCP server at mcp.numbat.io/mcp, and neither publishes a contract; the MCP server returns 401 invalid_token to an anonymous initialize and tools/list.
  evidence:
  - status: 200
    url: https://numbat.io/llms-full.txt
  - status: 200
    url: https://numbat.io/docs/integrations/ai-assistants.md
  - status: 200
    url: https://numbat.io/docs/tracking/javascript-api.md
  - status: 401
    url: https://mcp.numbat.io/mcp
  - status: 200
    url: https://mcp.numbat.io/.well-known/oauth-protected-resource/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Numbat (Numbat Analytics, numbat.io) is ad analytics and attribution for B2B companies with long sales cycles. A website tracking script grades every visitor's engagement from Bounced to High intent, shows which ad campaigns bring highly engaged visitors, sends those visitors back to Google Ads, Meta and LinkedIn as conversions (ad signals), and ties HubSpot deals and Stripe revenue back to the campaigns that earned them. Numbat documents a browser JavaScript API for its tracker and a read-only remote MCP server (https://mcp.numbat.io/mcp) that lets Claude, ChatGPT and other AI assistants query traffic, visitors, ad signals, CRM and install status.
image: https://numbat.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.numbat.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: Numbat MCP Server
  slug: numbat
modified: '2026-12-25'
name: Numbat
nav: Providers
network: true
overview: 'Numbat is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Analytics, Attribution, and B2B Marketing.


  Numbat''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: Numbat Plans Pricing
  plan_count: 3
  slug: numbat-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Numbat Rate Limits
  slug: numbat-io-rate-limits
scopes:
- name: Numbat Scopes
  scope_count: 2
  slug: numbat-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 34.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.31
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.7
    operational_transparency: 28.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Numbat Authentication
  slug: numbat-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Numbat Domain Security
  slug: numbat-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: numbat-io
tags:
- Company
- Advertising
- Analytics
- Attribution
- B2B Marketing
- Conversion Tracking
- MCP
website: https://numbat.io/
---
