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
  href: https://artifacts.apis.io/1acre-in/hosts/1acre-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/1acre-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/1acre-in/vendors/1acre-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/1acre-in-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1acre.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1acre.in/privacy-policy
- group: auth
  href: https://artifacts.apis.io/1acre-in/security/1acre-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1acre-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1acre.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.1acre.in/
- group: company
  title: ''
  type: Blog
  url: https://1acre.in/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.1acre.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.1acre.in/
- group: operate
  title: ''
  type: Support
  url: https://wa.me/918341109311?text=Hello%201acre.in
- group: commercial
  href: https://artifacts.apis.io/1acre-in/terms/1acre-in-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1acre-in-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1acre-in/eligibility/1acre-in-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1acre-in-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/1acre-in/ai-preferences/1acre-in-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/1acre-in-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/1acre-in/data-license/1acre-in-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1acre-in-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: The provider offers a developer portal but no public API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://developers.1acre.in/
  reason: no-developer-program
  state: none
created: '2026-10-31'
description: 1acre offers a digital marketplace that aggregates verified land parcels across India, enabling buyers, sellers, and developers to discover, evaluate, and transact on premium real‑estate assets. The platform provides extensive data layers, mapping tools, and a subscription‑based developer dashboard that supports joint‑development projects and outright purchases, with pricing plans for individuals and enterprises.
image: https://1acre.in/static/images/icons/logo.png
layout: provider
modified: '2026-10-31'
name: 1acre
nav: Providers
network: true
overview: '1acre is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Land Marketplace, Data Layers, India, and Developer Tools.


  1acre''s developer surface includes engineering blog, documentation, pricing, support, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/1acre-in/1acre-in-2026-12-08T090420.png
security:
- kind: domain-security
  name: 1acre Domain Security
  slug: 1acre-in-domain-security
  summary_line: TLSv1.3
slug: 1acre-in
tags:
- Real Estate
- Land Marketplace
- Data Layers
- India
- Developer Tools
website: https://1acre.in/
---
