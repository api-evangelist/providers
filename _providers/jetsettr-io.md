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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server that lets an AI assistant add, update and delete trips, keep city notes, list friends, fetch an invite link and find when the user and their friend
  name: Jetsettr MCP Server
  slug: jetsettr-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/jetsettr-io/plans/jetsettr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jetsettr-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/jetsettr-io/authentication/jetsettr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jetsettr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jetsettr-io/scopes/jetsettr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jetsettr-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/jetsettr-io/conformance/jetsettr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jetsettr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jetsettr-io/mcp/jetsettr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jetsettr-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jetsettr-io/well-known/jetsettr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jetsettr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jetsettr-io/hosts/jetsettr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jetsettr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jetsettr-io/integrations/jetsettr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jetsettr-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jetsettr-io/vendors/jetsettr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jetsettr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jetsettr-io/security/jetsettr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetsettr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jetsettr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jetsettr.io/support
- group: operate
  title: ''
  type: Support
  url: https://jetsettr.io/support
- group: start
  title: ''
  type: Login
  url: https://jetsettr.io/login
- group: start
  title: ''
  type: SignUp
  url: https://jetsettr.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jetsettr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jetsettr.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jetsettr.io/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://jetsettr.io/mcp
  - status: 200
    url: https://jetsettr.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Jetsettr is a travel-overlap service that emails you when your travel plans line up with a friend's, even when one of you is home. Users add trips by chat through a remote OAuth-protected MCP connector for Claude, ChatGPT or any MCP client, import trips from a TripIt calendar feed, save private contacts and city notes, and ask who is around on a trip. Friends see only the cities and dates of current and upcoming stays, and any trip can be marked private.
image: https://jetsettr.io/opengraph-image.png
layout: provider
mcp_servers:
- description: Manage trips, find overlapping travel dates with friends and save city recommendations.
  name: Jetsettr MCP server
  slug: io-github-crskbr-jetsettr
modified: '2026-12-25'
name: Jetsettr
nav: Providers
network: true
overview: 'Jetsettr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Trips, Social, MCP, and AI Connectors.


  Jetsettr''s developer surface includes authentication, documentation, support, signup flow, and 14 more developer resources.'
plans:
- name: Jetsettr Plans Pricing
  plan_count: 1
  slug: jetsettr-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Jetsettr Rate Limits
  slug: jetsettr-io-rate-limits
scopes:
- name: Jetsettr Scopes
  scope_count: 1
  slug: jetsettr-io-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 23.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Jetsettr Authentication
  slug: jetsettr-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jetsettr Domain Security
  slug: jetsettr-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jetsettr-io
tags:
- Travel
- Trips
- Social
- MCP
- AI Connectors
- Consumer
website: https://jetsettr.io/
---
