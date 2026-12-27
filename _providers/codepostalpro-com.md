---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only JSON API for postal-code lookup, place search, nearby localities by coordinates, US area codes, US address geocoding, and region/group/locality records. Every record carries its sources, ver
  name: CodePostalPro API
  slug: codepostalpro-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/codepostalpro-com/rate-limits/codepostalpro-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codepostalpro-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codepostalpro-com/plans/codepostalpro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codepostalpro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codepostalpro-com/conventions/codepostalpro-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codepostalpro-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/codepostalpro-com/conventions/codepostalpro-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codepostalpro-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codepostalpro-com/authentication/codepostalpro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codepostalpro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/codepostalpro-com/lifecycle/codepostalpro-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codepostalpro-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codepostalpro-com/errors/codepostalpro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codepostalpro-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/codepostalpro-com/mcp/codepostalpro-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codepostalpro-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codepostalpro-com/mcp/codepostalpro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codepostalpro-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/codepostalpro-com/hosts/codepostalpro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codepostalpro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/codepostalpro-com/vendors/codepostalpro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codepostalpro-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/codepostalpro-com/security/codepostalpro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codepostalpro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codepostalpro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://codepostalpro.com/api/
- group: operate
  title: ''
  type: Support
  url: https://codepostalpro.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codepostalpro.com/privacy/
- group: company
  title: ''
  type: About
  url: https://codepostalpro.com/about/
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=codepostalpro
- group: other
  href: https://artifacts.apis.io/codepostalpro-com/privacy/codepostalpro-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codepostalpro-com-privacy-policy.yml
created: '2026-11-04'
description: CodePostalPro (codepostalpro.com) is a global directory of postal and ZIP codes and geographic data. Originally a French-language postal-code reference, it was rebuilt in 2026 on a single normalised database. It covers localities, administrative divisions, coordinates, time zones and, for the US, demographics and telephone area codes, and ties every value to a documented source and a verification status. The site offers a free, read-only, CORS-enabled JSON API at api.codepostalpro.com (curated and bulk GeoNames tiers, 1,000 requests a day per IP with no key, and higher limits with a free or Pro key). The same data is available through a Streamable HTTP MCP server, listed in the official MCP Registry as com.codepostalpro/postal-codes.
image: https://codepostalpro.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.codepostalpro.com over streamable HTTP; 7 tools listed.
  name: CodePostalPro MCP Server
  slug: codepostalpro
modified: '2026-11-04'
name: CodePostalPro
nav: Providers
network: true
overview: 'CodePostalPro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Postal Codes, ZIP Codes, Geocoding, and Geographic Data.


  CodePostalPro''s developer surface includes authentication, documentation, support, and 16 more developer resources.'
plans:
- name: CodePostalPro Plans Pricing
  plan_count: 3
  slug: codepostalpro-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 6
  name: CodePostalPro Rate Limits
  slug: codepostalpro-com-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 13.3
      score: 10.4
      weight: 0.15
    base: 23.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodePostalPro Authentication
  slug: codepostalpro-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CodePostalPro Domain Security
  slug: codepostalpro-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: codepostalpro-com
tags:
- Company
- Postal Codes
- ZIP Codes
- Geocoding
- Geographic Data
- Open Data
- MCP
website: https://codepostalpro.com/
---
