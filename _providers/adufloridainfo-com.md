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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides an ADU eligibility check tool via MCP.
  name: ADU Zoning MCP
  slug: adu-zoning-mcp
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/adufloridainfo-com/llms/adufloridainfo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adufloridainfo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/adufloridainfo-com/mcp/adufloridainfo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adufloridainfo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/adufloridainfo-com/hosts/adufloridainfo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adufloridainfo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adufloridainfo-com/vendors/adufloridainfo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adufloridainfo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adufloridainfo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adufloridainfo.com/privacy
- group: auth
  href: https://artifacts.apis.io/adufloridainfo-com/security/adufloridainfo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adufloridainfo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adufloridainfo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.adufloridainfo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.adufloridainfo.com/wizard
- group: commercial
  href: https://artifacts.apis.io/adufloridainfo-com/terms/adufloridainfo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adufloridainfo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adufloridainfo-com/privacy/adufloridainfo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adufloridainfo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adufloridainfo-com/eligibility/adufloridainfo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adufloridainfo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adufloridainfo-com/ai-preferences/adufloridainfo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adufloridainfo-com-ai-preferences.yml
created: '2026-10-31'
description: ADU Florida Info is Florida's independent authority on Accessory Dwelling Units (ADUs). It provides instant zoning eligibility checks, detailed local rules by city and county, and connects users with vetted builders across major Florida markets. Homeowners can enter an address to receive a property‑specific report covering permitted ADU types, size limits, setbacks, and other regulations, helping them navigate Florida’s ADU legislation and construction costs.
image: https://www.adufloridainfo.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.adufloridainfo.com.
  name: ADU Florida Info MCP Server
  slug: adufloridainfo-com-mcp-yml
modified: '2026-10-31'
name: ADU Florida Info
nav: Providers
network: true
overview: 'ADU Florida Info is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Zoning, Florida, ADU, and Housing.


  ADU Florida Info''s developer surface includes engineering blog, getting-started guide, and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adufloridainfo-com/adufloridainfo-com-2026-12-08T091246.png
security:
- kind: authentication
  name: ADU Florida Info Authentication
  slug: adufloridainfo-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ADU Florida Info Domain Security
  slug: adufloridainfo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adufloridainfo-com
tags:
- Real Estate
- Zoning
- Florida
- ADU
- Housing
website: https://adufloridainfo.com/
---
