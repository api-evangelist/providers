---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for A-du marketplace providing ADU rentals, listings, plans, and services.
  name: A-du API
  slug: a-du-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/a-du-homes/conformance/a-du-homes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a-du-homes-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a-du-homes/llms/a-du-homes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a-du-homes-llms.txt
- group: other
  href: https://artifacts.apis.io/a-du-homes/a2a/a-du-homes-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a-du-homes-a2a.yml
- group: build
  href: https://artifacts.apis.io/a-du-homes/mcp/a-du-homes-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/a-du-homes-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/a-du-homes/mcp/a-du-homes-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a-du-homes-mcp.yml
- group: agent
  href: https://artifacts.apis.io/a-du-homes/well-known/a-du-homes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a-du-homes-well-known.yml
- group: other
  href: https://artifacts.apis.io/a-du-homes/hosts/a-du-homes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/a-du-homes-hosts.yml
- group: other
  href: https://artifacts.apis.io/a-du-homes/vendors/a-du-homes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/a-du-homes-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://a-du.homes/press
- group: auth
  href: https://artifacts.apis.io/a-du-homes/security/a-du-homes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a-du-homes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a-du.homes/
- group: docs
  title: ''
  type: APIReference
  url: https://a-du.homes/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://a-du.homes/pricing
- group: company
  title: ''
  type: Blog
  url: https://a-du.homes/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a-du.homes/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a-du.homes/privacy
- group: commercial
  href: https://artifacts.apis.io/a-du-homes/terms/a-du-homes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/a-du-homes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/a-du-homes/privacy/a-du-homes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/a-du-homes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/a-du-homes/eligibility/a-du-homes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/a-du-homes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/a-du-homes/ai-preferences/a-du-homes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/a-du-homes-ai-preferences.yml
created: '2026-10-31'
description: A-du is a marketplace built around Accessory Dwelling Units (ADUs), operating in Los Angeles County, San Francisco, San Diego County and New York City. Rent or list a permit-verified ADU, a house or a room; manage the tenancy; or choose a pre-approved ADU plan, test it on your lot, estimate permit fees and hire licensed professionals directly. A-du does not design, permit or build ADUs.
image: https://a-du.homes/og-horton-house.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at a-du.homes.
  name: A-du, LLC MCP Server
  slug: a-du-homes-mcp-yml
modified: '2026-10-31'
name: A-du, LLC
nav: Providers
network: true
overview: 'A-du, LLC is listed with 1 API on the [APIs.io](https://apis.io/) network: A-du API. Tagged areas include Real Estate, Property Management, ADU, Rentals, and Construction.


  A-du, LLC''s developer surface includes API reference, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: A-du, LLC Plans Pricing
  plan_count: 0
  slug: a-du-homes-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: A-du, LLC Rate Limits
  slug: a-du-homes-rate-limits
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 9.3
    discoverability: 86.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a-du-homes/a-du-homes-2026-12-08T090733.png
security:
- kind: authentication
  name: A-du, LLC Authentication
  slug: a-du-homes-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: A-du, LLC Domain Security
  slug: a-du-homes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: a-du-homes
tags:
- Real Estate
- Property Management
- ADU
- Rentals
- Construction
website: https://a-du.homes/
---
