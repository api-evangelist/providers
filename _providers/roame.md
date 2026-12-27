---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable-HTTP MCP server for award flight search. Guests can search recently observed award seats (SkyView cached search) without signing in; members authenticate with OAuth to run live searc
  name: Roame MCP Server
  slug: roame-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/roame/rate-limits/roame-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roame-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roame/plans/roame-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roame-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roame/conventions/roame-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roame-conventions.yml
- group: auth
  href: https://artifacts.apis.io/roame/authentication/roame-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roame-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roame/scopes/roame-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/roame-scopes.yml
- group: agent
  href: https://artifacts.apis.io/roame/llms/roame-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roame-llms.txt
- group: agent
  href: https://artifacts.apis.io/roame/llms/roame-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roame-help-llms.txt
- group: agent
  href: https://artifacts.apis.io/roame/mcp/roame-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roame-mcp.yml
- group: agent
  href: https://artifacts.apis.io/roame/well-known/roame-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roame-well-known.yml
- group: other
  href: https://artifacts.apis.io/roame/hosts/roame-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/roame-hosts.yml
- group: build
  href: https://artifacts.apis.io/roame/integrations/roame-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/roame-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/roame/vendors/roame-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/roame-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.roame.travel/categories/971034-getting-started
- group: auth
  href: https://artifacts.apis.io/roame/security/roame-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roame-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roame.travel/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.roame.travel/
- group: docs
  title: ''
  type: Documentation
  url: https://roame.travel/guides
- group: operate
  title: ''
  type: Support
  url: https://help.roame.travel/
- group: start
  title: ''
  type: Login
  url: https://roame.travel/signin
- group: start
  title: ''
  type: SignUp
  url: https://roame.travel/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roame.travel/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roame.travel/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://roame.travel/subscription
- group: company
  title: ''
  type: Blog
  url: https://roame.travel/blog
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://roame.travel/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://roame.travel/privacy
created: '2026-12-23'
description: Roame provides a search platform that helps users find award flights and hotel stays using airline miles and transferable credit‑card points. The service compares routes, travel dates, cabins, booking programs, points costs and fees, and offers membership‑based hotel rates and flight alerts. Users can explore flight maps, receive daily email deals, and compare cash versus points pricing before booking.
image: https://roame.travel/images/meta_2023_04_12_2x.png
layout: provider
mcp_servers:
- description: Remote Streamable-HTTP MCP server for award flight search (cached SkyView and live search), loyalty program catalog, member guide, usage and flight alerts. Guests can call cached search without signin
  name: Roame MCP server
  slug: roame
modified: '2026-12-23'
name: Roame
nav: Providers
network: true
overview: 'Roame is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Flights, Hotels, Points, Miles, and Travel Search.


  Roame''s developer surface includes authentication, getting-started guide, documentation, support, signup flow, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Roame Plans Pricing
  plan_count: 3
  slug: roame-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 6
  name: Roame Rate Limits
  slug: roame-rate-limits
scopes:
- name: Roame Scopes
  scope_count: 7
  slug: roame-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Roame Authentication
  slug: roame-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Roame Domain Security
  slug: roame-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roame
tags:
- Flights
- Hotels
- Points
- Miles
- Travel Search
- Membership
- Award Travel
website: https://roame.travel/
---
