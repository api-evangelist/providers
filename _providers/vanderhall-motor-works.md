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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An OAuth-protected Model Context Protocol endpoint served from the Vanderhall Admin Portal at https://portal.vanderhallusa.com/mcp. The endpoint is live and speaks JSON-RPC 2.0, but every method — inc
  name: Vanderhall Admin Portal MCP Server
  slug: vanderhall-admin-portal-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://vanderhallusa.com/blog/
- group: company
  title: ''
  type: Website
  url: https://vanderhallusa.com/
- group: start
  title: ''
  type: Login
  url: https://dealer.vanderhallusa.com/
- group: operate
  title: ''
  type: Support
  url: https://dealer.vanderhallusa.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vanderhallusa.com/privacy-policy-2023/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vanderhall
- group: agent
  href: https://artifacts.apis.io/vanderhall-motor-works/mcp/vanderhall-motor-works-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vanderhall-motor-works-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vanderhall-motor-works/well-known/vanderhall-motor-works-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vanderhall-motor-works-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vanderhall-motor-works/authentication/vanderhall-motor-works-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vanderhall-motor-works-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vanderhall-motor-works/scopes/vanderhall-motor-works-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vanderhall-motor-works-scopes.yml
- group: design
  href: https://artifacts.apis.io/vanderhall-motor-works/conformance/vanderhall-motor-works-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vanderhall-motor-works-conformance.yml
- group: design
  href: https://artifacts.apis.io/vanderhall-motor-works/errors/vanderhall-motor-works-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vanderhall-motor-works-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vanderhall-motor-works/conventions/vanderhall-motor-works-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vanderhall-motor-works-conventions.yml
- group: design
  href: https://artifacts.apis.io/vanderhall-motor-works/lifecycle/vanderhall-motor-works-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vanderhall-motor-works-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vanderhall-motor-works/rate-limits/vanderhall-motor-works-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vanderhall-motor-works-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vanderhall-motor-works/plans/vanderhall-motor-works-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vanderhall-motor-works-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/vanderhall-motor-works/packages/vanderhall-motor-works-packages.yml
  title: ''
  type: Packages
  url: packages/vanderhall-motor-works-packages.yml
- group: agent
  href: https://artifacts.apis.io/vanderhall-motor-works/llms/vanderhall-motor-works-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanderhall-motor-works-llms.txt
- group: auth
  href: https://artifacts.apis.io/vanderhall-motor-works/security/vanderhall-motor-works-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanderhall-motor-works-domain-security.yml
- group: other
  href: https://artifacts.apis.io/vanderhall-motor-works/privacy/vanderhall-motor-works-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vanderhall-motor-works-privacy-policy.yml
created: '2026-09-02'
description: 'Vanderhall Motor Works is a privately held American vehicle manufacturer founded in 2010 by Steve Hall and headquartered in Provo, Utah. The company hand-builds three-wheeled autocycles — the Laguna, Venice, Venice Speedster, Carmel and Santarosa — alongside the all-electric Edison and the quad-motor Brawley off-road UTV, selling through an independent dealer network rather than direct to consumers. Its software footprint is internal rather than commercial: Vanderhall runs a dealer portal, an admin portal and a parts/accessory shop on its own domain, and the admin portal publishes an OAuth-protected Model Context Protocol (MCP) endpoint at https://portal.vanderhallusa.com/mcp with RFC 8414 authorization-server metadata, RFC 9728 protected-resource metadata and RFC 7591 dynamic client registration. There is no public developer program, no published OpenAPI, and no public API reference.'
image: https://dealer.vanderhallusa.com/android-icon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at portal.vanderhallusa.com over HTTP requiring OAuth.
  name: Vanderhall Admin Portal MCP Server
  slug: vanderhall-admin-portal-mcp-server
modified: '2026-10-06'
name: Vanderhall Motor Works
nav: Providers
network: true
overview: 'Vanderhall Motor Works is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Manufacturing, Electric Vehicles, and Power-Sports.


  Vanderhall Motor Works'' developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: Vanderhall Motor Works Plans Pricing
  plan_count: 0
  slug: vanderhall-motor-works-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Vanderhall Motor Works Rate Limits
  slug: vanderhall-motor-works-rate-limits
scopes:
- name: Vanderhall Motor Works Scopes
  scope_count: 1
  slug: vanderhall-motor-works-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 13.2
      score: 21.4
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vanderhall-motor-works/vanderhall-motor-works-2026-10-11T131611.png
security:
- kind: authentication
  name: Vanderhall Motor Works Authentication
  slug: vanderhall-motor-works-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vanderhall Motor Works Domain Security
  slug: vanderhall-motor-works-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vanderhall-motor-works
tags:
- Company
- Automotive
- Manufacturing
- Electric Vehicles
- Power-Sports
- Autocycles
- Dealer Network
- MCP
- Utah
website: https://vanderhallusa.com/
---
