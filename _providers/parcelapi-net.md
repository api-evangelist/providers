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
api_count: 1
apis:
- description: US parcel and building-permit records from cleared public sources.
  name: parcelapi.net API
  slug: parcelapi-net-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/parcelapi-net/conformance/parcelapi-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parcelapi-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parcelapi-net/llms/parcelapi-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcelapi-net-llms.txt
- group: other
  href: https://artifacts.apis.io/parcelapi-net/hosts/parcelapi-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parcelapi-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/parcelapi-net/vendors/parcelapi-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parcelapi-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parcelapi-net/security/parcelapi-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcelapi-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcelapi.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parcelapi.net/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://api.parcelapi.net/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://parcelapi.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parcelapi.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parcelapi.net/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://parcelapi.net/refund
- group: commercial
  href: https://artifacts.apis.io/parcelapi-net/terms/parcelapi-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parcelapi-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parcelapi-net/privacy/parcelapi-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parcelapi-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parcelapi-net/eligibility/parcelapi-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parcelapi-net-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/parcelapi-net/data-license/parcelapi-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parcelapi-net-data-license.yml
created: '2026-10-30'
description: ParcelAPI provides a public US property parcel records API, delivering parcel and building permit data sourced from government assessors and GIS datasets. The service emphasizes privacy by excluding owner personal information, offering credit‑based pricing, and supporting AI agents, developers, and data applications. It operates via API keys, with prepaid or subscription plans, and includes detailed documentation, pricing, terms, privacy, and refund policies.
image: https://parcelapi.net/logo.png
layout: provider
modified: '2026-10-30'
name: parcelapi-net
nav: Providers
network: true
overview: 'parcelapi-net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Data, and US.


  parcelapi-net''s developer surface includes documentation, pricing, and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 18.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parcelapi-net/parcelapi-net-2026-11-03T140937.png
security:
- kind: domain-security
  name: parcelapi-net Domain Security
  slug: parcelapi-net-domain-security
  summary_line: TLSv1.3
slug: parcelapi-net
tags:
- Company
- Real Estate
- Data
- US
website: https://parcelapi.net/
---
