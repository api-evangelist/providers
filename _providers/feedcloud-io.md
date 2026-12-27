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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant run a customer''s Feed Cloud account: create and control SRT inputs, add and edit outputs to destinations, put a test ca'
  name: Feed Cloud MCP Server
  slug: feed-cloud-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/feedcloud-io/plans/feedcloud-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedcloud-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/feedcloud-io/authentication/feedcloud-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedcloud-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/feedcloud-io/scopes/feedcloud-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/feedcloud-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/feedcloud-io/lifecycle/feedcloud-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/feedcloud-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/feedcloud-io/conformance/feedcloud-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedcloud-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedcloud-io/llms/feedcloud-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedcloud-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/feedcloud-io/mcp/feedcloud-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/feedcloud-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/feedcloud-io/well-known/feedcloud-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedcloud-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedcloud-io/hosts/feedcloud-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/feedcloud-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/feedcloud-io/integrations/feedcloud-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/feedcloud-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/feedcloud-io/vendors/feedcloud-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/feedcloud-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://feedcloud.io/status
- group: company
  title: ''
  type: Website
  url: https://feedcloud.io/
- group: auth
  href: https://artifacts.apis.io/feedcloud-io/security/feedcloud-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedcloud-io-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://feedcloud.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://feedcloud.io/tutorials
- group: start
  title: ''
  type: GettingStarted
  url: https://feedcloud.io/tutorials/ep02-sign-up-and-spin-up-your-server
- group: other
  title: ''
  type: KnowledgeBase
  url: https://feedcloud.io/learn
- group: operate
  title: ''
  type: Support
  url: https://feedcloud.io/support/tickets/create
- group: operate
  title: ''
  type: Contact
  url: https://feedcloud.io/contact
- group: start
  title: ''
  type: Login
  url: https://feedcloud.io/login
- group: start
  title: ''
  type: SignUp
  url: https://feedcloud.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedcloud.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedcloud.io/privacy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCZiiDz1W0YIptz13GucZ35A
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://feedcloud.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://feedcloud.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://feedcloud.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://feedcloud.io/mcp
  - status: 200
    url: https://feedcloud.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'Feed Cloud (formerly SRT Cloud) is AMTECCO''s hosted SRT distribution service: a broadcaster sends one live SRT feed and Feed Cloud delivers a bit-exact copy to each destination, with no hardware, media servers or re-encoding on the standard plans, priced per output. Add-ons include Time shift (a delayed output for another time zone), Airlog recording and Enterprise Launchpad standby outputs. Customers'' accounts can be operated by AI assistants through a remote Model Context Protocol server secured with OAuth 2.1 or scoped personal access keys; billing stays human-only.'
image: https://feedcloud.io/images/og/home.png?v=1798027257
layout: provider
mcp_servers:
- description: Remote MCP server at feedcloud.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: Feed Cloud MCP Server
  slug: io-feedcloud-feed-cloud
modified: '2026-12-25'
name: Feed Cloud
nav: Providers
network: true
overview: 'Feed Cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SRT, Live Streaming, Broadcast, and Video Distribution.


  Feed Cloud''s developer surface includes authentication, pricing, documentation, getting-started guide, support, signup flow, YouTube channel, and 21 more developer resources.'
plans:
- name: Feed Cloud Plans Pricing
  plan_count: 3
  slug: feedcloud-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Feed Cloud Rate Limits
  slug: feedcloud-io-rate-limits
scopes:
- name: Feed Cloud Scopes
  scope_count: 9
  slug: feedcloud-io-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 31.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.92
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Feed Cloud Authentication
  slug: feedcloud-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Feed Cloud Domain Security
  slug: feedcloud-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: feedcloud-io
tags:
- Company
- SRT
- Live Streaming
- Broadcast
- Video Distribution
- Streaming
- MCP
- AI Agents
website: https://feedcloud.io/
---
