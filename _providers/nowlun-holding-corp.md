---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth-protected Model Context Protocol server exposing Nowlun freight-forwarding capabilities to agents. Requires an access token holding the "mcp" scope.
  name: Nowlun MCP Server
  slug: nowlun-mcp-server
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/nowlun-holding-corp/mcp/nowlun-holding-corp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nowlun-holding-corp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nowlun-holding-corp/well-known/nowlun-holding-corp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowlun-holding-corp-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nowlun-holding-corp/authentication/nowlun-holding-corp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nowlun-holding-corp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nowlun-holding-corp/scopes/nowlun-holding-corp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nowlun-holding-corp-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nowlun-holding-corp/security/nowlun-holding-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowlun-holding-corp-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://nowlun.com/en/users/register/sign_up
- group: start
  title: ''
  type: Login
  url: https://nowlun.com/en/users/login
- group: company
  title: ''
  type: Blog
  url: https://nowlun.com/en/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nowlun.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://wa.me/201014176458
- group: company
  title: ''
  type: Website
  url: https://nowlun.com
- group: other
  href: https://artifacts.apis.io/nowlun-holding-corp/privacy/nowlun-holding-corp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nowlun-holding-corp-privacy-policy.yml
created: '2026-07-17'
description: Nowlun is a digital freight-forwarding platform serving the Middle East and North Africa that lets businesses compare instant ocean-freight quotes from 30+ shipping lines, book FCL and bulk sea shipments, arrange inland trucking to and from ports, track cargo through transit, and handle customs clearance. Beyond its shipper-facing web application, Nowlun operates a live, OAuth-protected Model Context Protocol (MCP) server at https://nowlun.com/mcp, secured with RFC 8414 authorization-server and RFC 9728 protected-resource discovery (Authorization Code + PKCE, "mcp" scope). Surfaced as a 500 Global portfolio company and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nowlun-holding-corp.png
layout: provider
mcp_servers:
- description: Remote MCP server at nowlun.com over HTTP.
  name: Nowlun MCP Server
  slug: nowlun
modified: '2026-07-20'
name: Nowlun
nav: Providers
network: true
overview: 'Nowlun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight Forwarding, Shipping, and Supply Chain.


  Nowlun''s developer surface includes authentication, signup flow, engineering blog, support, and 8 more developer resources.'
random_paper: 22
scopes:
- name: Nowlun Scopes
  scope_count: 3
  slug: nowlun-holding-corp-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nowlun-holding-corp/nowlun-holding-corp-2026-08-07T185638.png
security:
- kind: authentication
  name: Nowlun Authentication
  slug: nowlun-holding-corp-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nowlun Domain Security
  slug: nowlun-holding-corp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nowlun-holding-corp
tags:
- Company
- Logistics
- Freight Forwarding
- Shipping
- Supply Chain
- Ocean Freight
- Customs
- MENA
- MCP
website: https://nowlun.com
---
