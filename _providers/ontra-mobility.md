---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
- description: 'Remote Model Context Protocol server for the Ontra Mobility transit planning platform, advertised through the oauth-protected-resource well-known document on www.ontramobility.com. Access requires an '
  name: Ontra Planning MCP Server
  slug: ontra-planning-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/ontra-mobility/authentication/ontra-mobility-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ontra-mobility-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ontra-mobility/scopes/ontra-mobility-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ontra-mobility-scopes.yml
- group: design
  href: https://artifacts.apis.io/ontra-mobility/conformance/ontra-mobility-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontra-mobility-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ontra-mobility/llms/ontra-mobility-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontra-mobility-llms.txt
- group: agent
  href: https://artifacts.apis.io/ontra-mobility/mcp/ontra-mobility-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ontra-mobility-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ontra-mobility/well-known/ontra-mobility-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ontra-mobility-well-known.yml
- group: other
  href: https://artifacts.apis.io/ontra-mobility/hosts/ontra-mobility-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ontra-mobility-hosts.yml
- group: other
  href: https://artifacts.apis.io/ontra-mobility/vendors/ontra-mobility-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ontra-mobility-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ontra-mobility/security/ontra-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontra-mobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ontramobility.com
- group: company
  title: ''
  type: Blog
  url: https://www.ontramobility.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.ontramobility.com/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.ontramobility.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ontramobility.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ontramobility.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.ontramobility.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mobility-solutions-inc
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ontramobility.com/data-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ontra-mobility
created: '2026-12-23'
description: Ontra Mobility (the trade name of Mobility Solutions Inc.) is a Y Combinator-backed AI platform for public transit planning. Transit agencies use it to model travel demand, optimize fixed-route networks and microtransit zones, and compare the ridership, access and cost of service scenarios, alongside transit operations tools and a white-label rider app built on GTFS, GTFS-RT and GBFS feeds. It exposes an OAuth-protected remote MCP server for its planning platform.
image: https://dodx62b0kg4z3.cloudfront.net/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.ontramobility.com over streamable HTTP requiring OAuth.
  name: Ontra planning MCP server
  slug: ontra-planning
modified: '2026-12-23'
name: Ontra Mobility
nav: Providers
network: true
overview: 'Ontra Mobility is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transit, Transportation Planning, Public Transit, and Mobility.


  Ontra Mobility''s developer surface includes authentication, engineering blog, support, and 16 more developer resources.'
plans:
- name: Ontra Mobility Plans Pricing
  plan_count: 0
  slug: ontra-mobility-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Ontra Mobility Rate Limits
  slug: ontra-mobility-rate-limits
scopes:
- name: Ontra Mobility Scopes
  scope_count: 4
  slug: ontra-mobility-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 15.1
      score: 31.6
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.21
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ontra Mobility Authentication
  slug: ontra-mobility-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ontra Mobility Domain Security
  slug: ontra-mobility-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ontra-mobility
tags:
- Company
- Transit
- Transportation Planning
- Public Transit
- Mobility
- GTFS
- Artificial Intelligence
- MCP
website: https://www.ontramobility.com
---
