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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: The Pillar Agentic Access
  operation_count: 6
  slug: thepillar-io-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://thepillar.io/api/v1
  baseurl_source: declared
  description: The Leases API from The Pillar — 3 operation(s) for leases.
  name: The Pillar Leases API
  slug: thepillar-io-leases-api
- baseURL: https://thepillar.io/api/v1
  baseurl_source: declared
  description: The Prices API from The Pillar — 1 operation(s) for prices.
  name: The Pillar Prices API
  slug: thepillar-io-prices-api
- baseURL: https://thepillar.io/api/v1
  baseurl_source: declared
  description: The Windows API from The Pillar — 2 operation(s) for windows.
  name: The Pillar Windows API
  slug: thepillar-io-windows-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/thepillar-io/agentic-access/thepillar-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thepillar-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thepillar-io/rate-limits/thepillar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thepillar-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/thepillar-io/rules/thepillar-io-rules.yml
  title: ''
  type: Spectral
  url: rules/thepillar-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/thepillar-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thepillar-io/errors/thepillar-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thepillar-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thepillar-io/conformance/thepillar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thepillar-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thepillar-io/llms/thepillar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thepillar-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/thepillar-io/mcp/thepillar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thepillar-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thepillar-io/well-known/thepillar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thepillar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/thepillar-io/hosts/thepillar-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thepillar-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/thepillar-io/vendors/thepillar-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thepillar-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thepillar.io/legal/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://thepillar.io/developers
- group: auth
  href: https://artifacts.apis.io/thepillar-io/scopes/thepillar-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thepillar-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/thepillar-io/authentication/thepillar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thepillar-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thepillar-io/security/thepillar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thepillar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thepillar.io/
- group: company
  title: ''
  type: Blog
  url: https://thepillar.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://thepillar.io/advertise
- group: operate
  title: ''
  type: Support
  url: https://thepillar.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thepillar.io/legal/license
created: '2026-11-26'
description: The Pillar is a 3D open‑world browser game that doubles as an advertising marketplace. Players explore a city built around an 80‑floor tower where each window and billboard represents licensed ad space. Brands can purchase virtual windows to display their logos and links, turning the game world into a dynamic ad canvas. The platform offers tools for advertisers to manage placements, pricing, and creative assets, while gamers enjoy immersive exploration, missions, and loot boxes.
image: https://thepillar.io/og-landscape-v2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at thepillar.io.
  name: The Pillar MCP Server
  slug: thepillar-io-mcp-yml
modified: '2026-11-26'
name: The Pillar
nav: Providers
network: true
overview: 'The Pillar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Leases API, Prices API, and Windows API. Tagged areas include Gaming, Advertising, Marketplace, 3D, and Browser.


  The The Pillar catalog on APIs.io includes 1 Spectral governance ruleset.


  The Pillar''s developer surface includes API reference, authentication, engineering blog, documentation, support, and 16 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 1
  name: The Pillar Rate Limits
  slug: thepillar-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: The Pillar API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: thepillar-io-rules
scopes:
- name: The Pillar Scopes
  scope_count: 1
  slug: thepillar-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: The Pillar Authentication
  slug: thepillar-io-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: The Pillar Domain Security
  slug: thepillar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: thepillar-io-api
  slug: thepillar-io-api
  url: https://artifacts.apis.io/thepillar-io/skills/thepillar-io-api.md
slug: thepillar-io
tags:
- Gaming
- Advertising
- Marketplace
- 3D
- Browser
website: https://thepillar.io/
---
