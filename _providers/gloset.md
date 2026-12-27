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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/gloset/security/gloset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gloset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gloset.mx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gloset.mx/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gloset.mx/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://gloset.mx/faq
- group: commercial
  href: https://artifacts.apis.io/gloset/terms/gloset-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gloset-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gloset/privacy/gloset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gloset-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gloset/eligibility/gloset-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gloset-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gloset/data-license/gloset-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gloset-data-license.yml
created: '2026-07-17'
description: Gloset is a Mexican peer-to-peer marketplace for buying and selling pre-owned and new fashion — formal dresses, casual wear, handbags, accessories, footwear, jewelry, watches, sportswear, menswear, and swimwear. The platform offers a seller authentication program, curated collections and trending edits, buyer protection with returns and refunds, and integrated payments and shipping, operating primarily in Mexico. Gloset is backed by 500 Global. As of this profile the company publishes no public developer API, API reference, or technical documentation surface — it is a consumer marketplace web/app product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gloset.png
layout: provider
modified: '2026-07-19'
name: Gloset
nav: Providers
network: true
overview: 'Gloset is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Fashion, E-Commerce, and Resale.


  Gloset''s developer surface includes support and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.5
  provenance: null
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
screenshot: https://apis.io/screenshots/gloset/gloset-2026-07-25T215927.png
security:
- kind: domain-security
  name: Gloset Domain Security
  slug: gloset-domain-security
  summary_line: TLSv1.2 · DMARC
slug: gloset
tags:
- Company
- Marketplace
- Fashion
- E-Commerce
- Resale
- Peer-to-Peer
- Mexico
- Retail
website: https://gloset.mx
---
