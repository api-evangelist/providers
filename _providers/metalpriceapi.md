---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/metalpriceapi/plans/metalpriceapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metalpriceapi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/metalpriceapi/hosts/metalpriceapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metalpriceapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/metalpriceapi/vendors/metalpriceapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metalpriceapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/metalpriceapi/packages/metalpriceapi-packages.yml
  title: ''
  type: SDKs
  url: packages/metalpriceapi-packages.yml
- group: build
  href: https://artifacts.apis.io/metalpriceapi/packages/metalpriceapi-packages.yml
  title: ''
  type: Packages
  url: packages/metalpriceapi-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://metalpriceapi.com/use-cases/media
- group: start
  title: ''
  type: Login
  url: https://metalpriceapi.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metalpriceapi
- group: auth
  href: https://artifacts.apis.io/metalpriceapi/security/metalpriceapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metalpriceapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metalpriceapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://metalpriceapi.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://metalpriceapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://metalpriceapi.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metalpriceapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metalpriceapi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://metalpriceapi.com/#support
- group: commercial
  href: https://artifacts.apis.io/metalpriceapi/terms/metalpriceapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metalpriceapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metalpriceapi/privacy/metalpriceapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metalpriceapi-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/metalpriceapi/data-license/metalpriceapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metalpriceapi-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The provider's documentation site returns HTML pages and redirects for typical spec URLs (e.g., /openapi.json) but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files are available.
  evidence:
  - status: 301
    url: https://metalpriceapi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Metal Price API provides free real-time and historical precious metals and foreign exchange (FOREX) rates via a simple RESTful API. It offers spot prices for gold, silver, platinum, palladium and more, enabling businesses to integrate up-to-date metal pricing data into applications, dashboards, and trading systems. The service includes hourly and daily endpoints, supports multiple currencies, and is designed for easy integration with clear documentation and example code.
image: https://metalpriceapi.com/share.png
layout: provider
modified: '2026-10-27'
name: Metal Price API
nav: Providers
network: true
overview: 'Metal Price API is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Metals, Finance, and Data.


  Metal Price API''s developer surface includes documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Metal Price API Plans Pricing
  plan_count: 9
  slug: metalpriceapi-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 41.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    conformance: unknown
    mcp: unknown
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
screenshot: https://apis.io/screenshots/metalpriceapi/metalpriceapi-2026-11-03T135525.png
security:
- kind: domain-security
  name: Metal Price API Domain Security
  slug: metalpriceapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metalpriceapi
tags:
- Company
- Metals
- Finance
- Data
website: https://metalpriceapi.com/
---
