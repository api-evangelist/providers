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
api_count: 2
apis:
- description: Free, read-only remote MCP server over Streamable HTTP that lets AI assistants search festivals, read festival details, lineups and venue-local set times, find where an artist is playing, and plan a c
  name: LYNEUP MCP Server
  slug: lyneup-mcp-server
- description: Signed-in remote MCP server that adds tools to read a user's saved festivals and schedule and to add or remove artists on it. Clients authenticate with OAuth (authorization code with PKCE, dynamic cli
  name: LYNEUP Account MCP Server
  slug: lyneup-account-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/lyneup-io/plans/lyneup-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyneup-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lyneup-io/conventions/lyneup-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lyneup-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lyneup-io/authentication/lyneup-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lyneup-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lyneup-io/scopes/lyneup-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lyneup-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/lyneup-io/llms/lyneup-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyneup-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lyneup-io/mcp/lyneup-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lyneup-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lyneup-io/well-known/lyneup-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyneup-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lyneup-io/hosts/lyneup-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lyneup-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyneup-io/vendors/lyneup-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lyneup-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lyneup-io/security/lyneup-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyneup-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lyneup.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lyneup.io/ai
- group: start
  title: ''
  type: Login
  url: https://app.lyneup.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lyneup.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lyneup.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.lyneup.io/privacy
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/lyneup.io
created: '2026-12-25'
description: LYNEUP is a free festival lineup app for iOS and the web that turns a music festival lineup into a swipeable deck with track previews, builds a personal day-by-day schedule with stage clashes flagged, and lets friends share plans. It publishes festival guides with lineups and set times, and runs a free, anonymous, read-only remote MCP server (Streamable HTTP) for AI assistants, plus a signed-in MCP server using OAuth email-code sign-in.
image: https://www.lyneup.io/opengraph-image?720578307fc7f17a
layout: provider
mcp_servers:
- description: Remote MCP server at www.lyneup.io over streamable HTTP; 10 tools listed.
  name: LYNEUP MCP server
  slug: lyneup
modified: '2026-12-25'
name: LYNEUP
nav: Providers
network: true
overview: 'LYNEUP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Festivals, Event, and Mobile App.


  LYNEUP''s developer surface includes authentication, documentation, and 15 more developer resources.'
plans:
- name: LYNEUP Plans Pricing
  plan_count: 1
  slug: lyneup-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: LYNEUP Rate Limits
  slug: lyneup-io-rate-limits
scopes:
- name: LYNEUP Scopes
  scope_count: 4
  slug: lyneup-io-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.75
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LYNEUP Authentication
  slug: lyneup-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LYNEUP Domain Security
  slug: lyneup-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lyneup-io
tags:
- Company
- Music
- Festivals
- Event
- Mobile App
- MCP
- Agents
website: https://www.lyneup.io/
---
