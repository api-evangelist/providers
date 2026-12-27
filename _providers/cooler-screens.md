---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, OAuth-protected Model Context Protocol endpoint served by CoolerX from its own apex host and discovered through the RFC 9728 protected-resource metadata document at https://coolerx.com/.well-k
  name: CoolerX Website MCP Server
  slug: coolerx-website-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/cooler-screens/security/cooler-screens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooler-screens-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cooler-screens/llms/cooler-screens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cooler-screens-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.coolerx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coolerx.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/cooler-screens/well-known/cooler-screens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cooler-screens-well-known.yml
- group: design
  href: https://artifacts.apis.io/cooler-screens/conformance/cooler-screens-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cooler-screens-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/cooler-screens/plans/cooler-screens-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cooler-screens-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cooler-screens/rate-limits/cooler-screens-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cooler-screens-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cooler-screens/errors/cooler-screens-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cooler-screens-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/cooler-screens/authentication/cooler-screens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cooler-screens-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cooler-screens/scopes/cooler-screens-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cooler-screens-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cooler-screens/mcp/cooler-screens-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cooler-screens-mcp.yml
- group: operate
  title: ''
  type: Support
  url: https://coolerx.com/contact/
created: '2026-08-09'
description: CoolerX — formerly Cooler Screens — is an in-store retail media and merchandising technology company that turns cooler doors, endcaps, checkout coolers and pharmacy fixtures into IoT-connected digital screens. The platform pairs an AI "Intent Engine" for contextual targeting and conversion-funnel optimization with a Dynamic Content Engine for creative optimization, alongside campaign management, real-time measurement, and a data integration hub for product, price, promotion and context data. It is deployed with retailers including Kroger, Walgreens, Giant Eagle's GetGo, Chevron and Western Union, and is built on Microsoft Azure with NVIDIA, BOE, LG, Samsung and Foxconn as hardware and infrastructure partners. CoolerX sells to retailers and brands through a demo and sales motion; as of this profile it publishes no public developer program, API reference, SDK, or machine-readable specification.
image: https://www.coolerx.com/wp-content/uploads/2025/01/white-on-black-coolerX-logo.png
layout: provider
mcp_servers:
- description: CoolerX serves live Model Context Protocol endpoints from its own apex host, coolerx.com. They are published by the WordPress MCP Adapter plugin running on the CoolerX marketing site (WordPress 6.x on
  name: CoolerX Website MCP Server
  slug: coolerx-website-mcp-server
modified: '2026-08-12'
name: CoolerX
nav: Providers
network: true
overview: 'CoolerX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Retail Media, Advertising, and Digital Signage.


  CoolerX''s developer surface includes authentication, support, and 11 more developer resources.'
plans:
- name: CoolerX Plans Pricing
  plan_count: 0
  slug: cooler-screens-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: CoolerX Rate Limits
  slug: cooler-screens-rate-limits
scopes:
- name: CoolerX Scopes
  scope_count: 1
  slug: cooler-screens-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 13.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cooler-screens/cooler-screens-2026-09-02T145143.png
security:
- kind: authentication
  name: CoolerX Authentication
  slug: cooler-screens-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CoolerX Domain Security
  slug: cooler-screens-domain-security
  summary_line: no transport/DNS hardening detected
slug: cooler-screens
tags:
- Company
- Retail
- Retail Media
- Advertising
- Digital Signage
- In-Store Media
- Merchandising
- Artificial Intelligence
- IoT
website: https://www.coolerx.com/
---
