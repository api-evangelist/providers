---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST APIs from BlueScope''s Developer Centre that enable EDI trading with BlueScope business units (Orrcon, BlueScope Steel Distribution/BSFP, BlueScope Buildings/BBC, CIPA): sending purchase orders in'
  name: BlueScope EDI Trading APIs
  slug: bluescope-edi-apis
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/bluescope/conventions/bluescope-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bluescope-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bluescope/authentication/bluescope-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluescope-authentication.yml
- group: design
  href: https://artifacts.apis.io/bluescope/conformance/bluescope-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluescope-conformance.yml
- group: other
  href: https://artifacts.apis.io/bluescope/hosts/bluescope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluescope-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluescope/vendors/bluescope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluescope-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.bluescope.com/
- group: auth
  href: https://artifacts.apis.io/bluescope/security/bluescope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluescope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluescope.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bluescope.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.bluescope.com/contact
- group: company
  title: ''
  type: Investors
  url: https://www.bluescope.com/investors
- group: company
  title: ''
  type: Careers
  url: https://www.bluescope.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluescope.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluescope.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bluescope-steel
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/tvbluescope
- group: commercial
  href: https://artifacts.apis.io/bluescope/terms/bluescope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluescope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluescope/eligibility/bluescope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluescope-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bluescope/data-license/bluescope-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluescope-data-license.yml
coverage:
  checked: '2026-10-21'
  detail: BlueScope's Developer Centre (Azure API Management) returns an empty API and product list to anonymous visitors (/developer/apis -> {"value":[]}); API definitions appear only after sign-up and an admin-approved product subscription, so no OpenAPI could be fetched, though GS1 JSON Schemas and examples are public in the welcome-pack zips.
  evidence:
  - status: 200
    url: https://developer.apiaut.bluescope.com/
  - status: 200
    url: https://developer.apiaut.bluescope.com/developer/apis?api-version=2022-04-01-preview
  - status: 200
    url: https://developer.apiaut.bluescope.com/developer/products?api-version=2022-04-01-preview
  - status: 200
    url: https://developer.apiaut.bluescope.com/apis
  - status: 200
    url: https://developer.apiaut.bluescope.com/content/GS1POA.zip
  - status: 404
    url: https://www.bluescope.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-21'
description: 'BlueScope (BlueScope Steel Limited, ASX-listed, headquartered in Australia) is a steel supplier and manufacturer for the building and construction industries, producing flat and painted steel products sold under brands including COLORBOND, ZINCALUME, LYSAGHT, TRUECORE and Butler, with operations across Australia, New Zealand, North America, ASEAN and China. BlueScope runs a Developer Centre (developer.apiaut.bluescope.com, an Azure API Management portal) for B2B EDI trading with its business units: REST APIs accepting XML or JSON for purchase orders, order responses, shipment notifications, invoices, test certificates and GS1 transport messages, with the API list visible only after sign-up and approved product subscription. dev.bluescope.com is a staging copy of the corporate site, not the developer portal.'
examples:
- key_count: 5
  name: BlueScope Asi Test Certificate Example
  slug: bluescope-asi-test-certificate-example
- key_count: 5
  name: BlueScope Gs1 Cipa Purchase Order Example
  slug: bluescope-gs1-cipa-purchase-order-example
- key_count: 1
  name: BlueScope Gs1 Distribution Purchase Order Example
  slug: bluescope-gs1-distribution-purchase-order-example
- key_count: 5
  name: BlueScope Gs1 Order Response Example
  slug: bluescope-gs1-order-response-example
image: https://www.bluescope.com/content/dam/bluescope/corporate/bluescope-com/global/assets/Header_Logo.svg
json_schemas:
- name: The Root Schema
  property_count: 5
  slug: bluescope-gs1-despatch-advice
- name: Bluescope Gs1 Invoice
  property_count: 5
  slug: bluescope-gs1-invoice
- name: The Root Schema
  property_count: 5
  slug: bluescope-gs1-order-response
layout: provider
modified: '2026-10-21'
name: BlueScope
nav: Providers
network: true
overview: 'BlueScope is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Steel, Manufacturing, Building Materials, and Construction.


  BlueScope''s developer surface includes authentication, documentation, support, YouTube channel, and 15 more developer resources.'
plans:
- name: BlueScope Plans Pricing
  plan_count: 0
  slug: bluescope-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: BlueScope Rate Limits
  slug: bluescope-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluescope/bluescope-2026-11-03T122049.png
security:
- kind: authentication
  name: BlueScope Authentication
  slug: bluescope-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BlueScope Domain Security
  slug: bluescope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluescope
tags:
- Company
- Steel
- Manufacturing
- Building Materials
- Construction
- Australia
- ASX
website: https://www.bluescope.com/
---
