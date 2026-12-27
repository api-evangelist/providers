---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: na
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/alabamapower-com/hosts/alabamapower-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alabamapower-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/alabamapower-com/vendors/alabamapower-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alabamapower-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alabamapower.com/business/pricing-and-rates.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.alabamapower.com/news/company.html
- group: auth
  href: https://artifacts.apis.io/alabamapower-com/security/alabamapower-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alabamapower-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alabamapower.com
coverage:
  checked: '2026-10-13'
  detail: No public API surface found. Contract discovery on www, outagemap and api.alabamapower.com found no OpenAPI, AsyncAPI or GraphQL; /mcp answers 403 on both hosts with the same 403 for a control path (opaque, not an MCP server). api.alabamapower.com and developer.alabamapower.com did not resolve or connect. Guessed Green Button pages returned 404 and a web search found no Alabama Power Green Button Download My Data or Connect My Data page. Usage data appears to be available only through the logged-in customer account.
  evidence:
  - status: unresolved
    url: https://api.alabamapower.com/
  - status: unresolved
    url: https://developer.alabamapower.com/
  - status: 404
    url: https://www.alabamapower.com/mcp
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Alabama Power is an investor-owned electric utility serving Alabama and a subsidiary of Southern Company. No public developer portal, API, or Green Button Connect My Data program was found.
image: https://www.alabamapower.com/content/dam/alabama-power/images/logos/apc-logo-social.jpg
layout: provider
modified: '2026-10-13'
name: Alabama Power
nav: Providers
network: true
overview: 'Alabama Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, and Utilities.


  Alabama Power''s developer surface includes pricing and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 32.1
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alabamapower-com/alabamapower-com-2026-11-03T120602.png
security:
- kind: domain-security
  name: Alabama Power Domain Security
  slug: alabamapower-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alabamapower-com
tags:
- Company
- Energy
- Utilities
website: https://www.alabamapower.com
---
