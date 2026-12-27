---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for EU and UK VAT compliance including VAT rate lookups by country, VAT number validation against VIES and HMRC, currency conversion rates from HMRC and ECB, and generation of VAT-compliant i
  name: VAT API v2
  slug: vat-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/vatapi/security/vatapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vatapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vatapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vatapi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vatapi.onfastspring.com/
- group: company
  title: ''
  type: Blog
  url: https://vatapi.com/news
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/infolution
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/vatapi/refs/heads/main/plans/vatapi-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/vatapi/refs/heads/main/rate-limits/vatapi-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/vatapi/refs/heads/main/finops/vatapi-finops.yml
- group: company
  title: ''
  type: BlogPosts
  url: https://raw.githubusercontent.com/api-evangelist/vatapi/refs/heads/main/blogs/blogs.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/vatapi/refs/heads/main/json-ld/vatapi.json
created: '2026-06-13'
description: EU and UK VAT compliance REST API providing VAT rate retrieval, VAT number validation via the European Commission VIES system and UK HMRC, currency conversion, and VAT-compliant invoice generation. Operated by Eventured Ltd and launched in 2015, it connects directly to authoritative EU and HMRC sources to deliver audit-ready consultation numbers and real-time rate data.
finops:
- has_sources: false
  method: generated
  name: VAT API Finops
  primary_unit: ''
  service_category: ''
  slug: vatapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vatapi.png
layout: provider
modified: '2026-06-13'
name: VAT API
nav: Providers
network: true
overview: 'VAT API is listed with 1 API on the [APIs.io](https://apis.io/) network: v2. Tagged areas include VAT, Tax, EU, United Kingdom, and Compliance.


  VAT API''s developer surface includes documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: VAT API Plans Pricing
  plan_count: 4
  slug: vatapi-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: VAT API Rate Limits
  slug: vatapi-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vatapi/vatapi-2026-06-20T200828.png
security:
- kind: domain-security
  name: VAT API Domain Security
  slug: vatapi-domain-security
  summary_line: TLSv1.2 · DMARC
slug: vatapi
tags:
- VAT
- Tax
- EU
- United Kingdom
- Compliance
- Invoices
- VIES
- Business Verification
website: https://vatapi.com/
---
