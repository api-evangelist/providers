---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only remote MCP server (Streamable HTTP) for HubTub Pulse that lets AI assistants read the YouTube Analytics reports Pulse keeps for a user''s channels: channel lists with 7/28-day totals, full ch'
  name: HubTub Pulse MCP Server
  slug: hubtub-pulse-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/hubtub-io/plans/hubtub-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubtub-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hubtub-io/conventions/hubtub-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hubtub-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hubtub-io/authentication/hubtub-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubtub-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hubtub-io/scopes/hubtub-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hubtub-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/hubtub-io/llms/hubtub-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubtub-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hubtub-io/mcp/hubtub-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hubtub-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hubtub-io/well-known/hubtub-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubtub-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hubtub-io/hosts/hubtub-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hubtub-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hubtub-io/integrations/hubtub-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hubtub-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hubtub-io/vendors/hubtub-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hubtub-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hubtub-io/security/hubtub-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubtub-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hubtub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hubtub.io/pulse/ai
- group: company
  title: ''
  type: Blog
  url: https://hubtub.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hubtub-io
- group: start
  title: ''
  type: Login
  url: https://app.hubtub.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hubtub.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hubtub.io/terms
- group: auth
  title: ''
  type: Security
  url: https://hubtub.io/pay/security
- group: operate
  title: ''
  type: Support
  url: https://hubtub.io/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://hubtub.io/pulse/mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hubtub.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://hubtub.io/api/mcp
  - status: 401
    url: https://app.hubtub.io/api/mcp
  - status: 200
    url: https://hubtub.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'HubTub (Hubtub Network FZ-LLC, a UAE free-zone company) is a YouTube partner network (multi-channel network) that connects creators'' channels to monetization through YouTube''s partner systems, manages Content ID claims and strike appeals, and pays out earnings worldwide through HubTub Pay. Its free HubTub Pulse app gives creators analytics for all their YouTube channels, and Pulse exposes a read-only remote MCP server (io.hubtub/youtube-analytics at https://app.hubtub.io/api/mcp, OAuth 2.1 with PKCE) that lets AI assistants such as Claude read a channel''s YouTube Analytics reports: revenue, views, audience, retention and thumbnail impressions.'
image: https://hubtub.io/hubtub-icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.hubtub.io over streamable HTTP requiring OAuth; 4 tools listed.
  name: HubTub Pulse MCP server
  slug: io-hubtub-youtube-analytics
modified: '2026-12-25'
name: HubTub
nav: Providers
network: true
overview: 'HubTub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, YouTube, Creator Economy, Analytics, and MCP.


  HubTub''s developer surface includes authentication, documentation, engineering blog, support, pricing, and 17 more developer resources.'
plans:
- name: HubTub Plans Pricing
  plan_count: 1
  slug: hubtub-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: HubTub Rate Limits
  slug: hubtub-io-rate-limits
scopes:
- name: HubTub Scopes
  scope_count: 1
  slug: hubtub-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 27.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HubTub Authentication
  slug: hubtub-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HubTub Domain Security
  slug: hubtub-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hubtub-io
tags:
- Company
- YouTube
- Creator Economy
- Analytics
- MCP
- Multi-Channel Network
- Payouts
- Content ID
website: https://hubtub.io/
---
