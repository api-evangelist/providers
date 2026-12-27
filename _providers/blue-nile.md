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
- group: auth
  href: https://artifacts.apis.io/blue-nile/security/blue-nile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-nile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluenile.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bluenile.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.bluenile.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluenile.com/policies/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluenile.com/policies/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/blue-nile/terms/blue-nile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-nile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-nile/privacy/blue-nile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blue-nile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blue-nile/eligibility/blue-nile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-nile-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blue-nile/ai-preferences/blue-nile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blue-nile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blue-nile/data-license/blue-nile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blue-nile-data-license.yml
created: '2026-07-17'
description: Blue Nile is an online retailer of diamonds and fine jewelry, founded in 1999 and headquartered in Seattle, Washington. It pioneered the direct-to-consumer model for engagement rings and loose diamonds, letting shoppers search and compare certified diamonds by cut, color, clarity, and carat and build custom rings, wedding bands, and gifts online. The company is now part of Signet Jewelers. Blue Nile is included in the API Evangelist network as a consumer / e-commerce company profile; it was originally surfaced as a portfolio company of Bessemer Venture Partners, Lightspeed Venture Partners, and Trinity Ventures. No public developer API, OpenAPI specification, or SDK surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blue-nile.png
layout: provider
modified: '2026-07-18'
name: Blue Nile
nav: Providers
network: true
overview: 'Blue Nile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Retail, and Jewelry.


  Blue Nile''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance: null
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
screenshot: https://apis.io/screenshots/blue-nile/blue-nile-2026-07-25T203434.png
security:
- kind: domain-security
  name: Blue Nile Domain Security
  slug: blue-nile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blue-nile
tags:
- Company
- Consumer
- E-Commerce
- Retail
- Jewelry
- Diamonds
- Direct to Consumer
website: https://www.bluenile.com/
---
