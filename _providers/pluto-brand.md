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
  href: https://artifacts.apis.io/pluto-brand/security/pluto-brand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pluto-brand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plutopillow.com
- group: company
  title: ''
  type: Blog
  url: https://plutopillow.com/journal
- group: operate
  title: ''
  type: Support
  url: https://plutopillow.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://plutopillow.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plutopillow.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plutopillow.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/pluto-brand/terms/pluto-brand-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pluto-brand-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pluto-brand/privacy/pluto-brand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pluto-brand-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pluto-brand/eligibility/pluto-brand-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pluto-brand-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pluto-brand/ai-preferences/pluto-brand-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pluto-brand-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pluto-brand/data-license/pluto-brand-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pluto-brand-data-license.yml
created: '2026-07-17'
description: Pluto (Plutopillow) is a Los Angeles-based direct-to-consumer sleep wellness brand best known for the Pluto Pillow, a made-to-order pillow custom-built around each customer's unique sleep profile via an online sleep quiz. The company also sells the PUFF body pillow, the POD travel pillow, and temperature-regulating bedding, and offers a 125-night risk-free trial with free shipping and returns. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network, Pluto is a consumer e-commerce brand with no public developer platform, API, SDKs, or partner-integration surface at this time; this profile captures its public web properties for discovery.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pluto-brand.png
layout: provider
modified: '2026-07-20'
name: Pluto Brand
nav: Providers
network: true
overview: 'Pluto Brand is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep, Wellness, E-Commerce, and Consumer Products.


  Pluto Brand''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 10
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
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pluto-brand/pluto-brand-2026-09-02T151557.png
security:
- kind: domain-security
  name: Pluto Brand Domain Security
  slug: pluto-brand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pluto-brand
tags:
- Company
- Sleep
- Wellness
- E-Commerce
- Consumer Products
- Direct to Consumer
- Retail
website: https://plutopillow.com
---
