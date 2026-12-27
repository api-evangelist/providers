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
    error_semantics: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) that lets a customer''s AI assistant operate their CDNLive organisation within the signed-in person''s role: read account status, balance, channels, usage, analytics,'
  name: CDNLive MCP Server
  slug: cdnlive-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/cdnlive-io/plans/cdnlive-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cdnlive-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cdnlive-io/changelog/cdnlive-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cdnlive-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cdnlive-io/conventions/cdnlive-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cdnlive-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cdnlive-io/authentication/cdnlive-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cdnlive-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cdnlive-io/scopes/cdnlive-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cdnlive-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/cdnlive-io/lifecycle/cdnlive-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cdnlive-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cdnlive-io/lifecycle/cdnlive-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cdnlive-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cdnlive-io/conformance/cdnlive-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cdnlive-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cdnlive-io/llms/cdnlive-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cdnlive-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cdnlive-io/mcp/cdnlive-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cdnlive-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cdnlive-io/well-known/cdnlive-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cdnlive-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cdnlive-io/hosts/cdnlive-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cdnlive-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cdnlive-io/integrations/cdnlive-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cdnlive-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cdnlive-io/vendors/cdnlive-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cdnlive-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cdnlive-io/security/cdnlive-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cdnlive-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cdnlive.io/
- group: docs
  title: AI Assistants (MCP connector)
  type: Documentation
  url: https://cdnlive.io/ai-assistants
- group: build
  title: ''
  type: Integrations
  url: https://cdnlive.io/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://cdnlive.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://cdnlive.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://cdnlive.io/status
- group: operate
  title: ''
  type: Support
  url: https://cdnlive.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://cdnlive.io/faq
- group: start
  title: ''
  type: SignUp
  url: https://cdnlive.io/register
- group: start
  title: ''
  type: Login
  url: https://cdnlive.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdnlive.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdnlive.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cdnlive.io/llms.txt
- group: agent
  title: ''
  type: LLMsFullTxt
  url: https://cdnlive.io/llms-full.txt
coverage:
  checked: '2026-12-24'
  detail: CDNLive's only API is the MCP server at cdnlive.io/mcp, documented in prose in llms-full.txt and /ai-assistants; its server card (cdnlive.io/mcp/server-card) lists no tools, tools/list answers 401 without an OAuth sign-in, and no OpenAPI, AsyncAPI or GraphQL contract is published (api.cdnlive.io does not resolve).
  evidence:
  - status: 200
    url: https://cdnlive.io/llms-full.txt
  - status: 200
    url: https://cdnlive.io/mcp/server-card
  - status: 401
    url: https://cdnlive.io/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: CDNLive is a pay-as-you-go live-streaming CDN for HLS, MPEG-DASH and CMAF streams, operated as a service of AMTECCO (Antwerp, Belgium). Customers paste the address of a stream that already plays (.m3u8 or .mpd) and share a single viewer link for every screen, to broadcast a match, concert, worship service or 24/7 FAST channel worldwide in minutes. Every channel includes stream protection, per-country geoblocking, viewer and cost analytics and ad insertion, billed per GB delivered in EUR or USD with no contract. Customers can also operate their channels from AI assistants through a documented MCP connector at cdnlive.io/mcp.
image: https://cdnlive.io/brand/og/home.png
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP) that lets a customer's AI assistant operate their CDNLive organisation within the signed-in person's role. It can read account status, channels, usage, ana
  name: CDNLive MCP Server
  slug: io-cdnlive-cdnlive
modified: '2026-12-24'
name: CDNLive
nav: Providers
network: true
overview: 'CDNLive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Streaming, CDN, Video Delivery, and HLS.


  CDNLive''s developer surface includes changelog, authentication, documentation, pricing, support, FAQ, signup flow, and 22 more developer resources.'
plans:
- name: CDNLive Plans Pricing
  plan_count: 2
  slug: cdnlive-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: CDNLive Rate Limits
  slug: cdnlive-io-rate-limits
scopes:
- name: CDNLive Scopes
  scope_count: 2
  slug: cdnlive-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 35.7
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
  name: CDNLive Authentication
  slug: cdnlive-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CDNLive Domain Security
  slug: cdnlive-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cdnlive-io
tags:
- Company
- Live Streaming
- CDN
- Video Delivery
- HLS
- MPEG-DASH
- Media
- MCP
website: https://cdnlive.io/
---
