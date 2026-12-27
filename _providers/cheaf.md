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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://cheaf.com
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.cheaf.com/
- group: operate
  title: ''
  type: Support
  url: https://cheaf.com/contacto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cheaf.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cheaf.com/aviso-de-privacidad
- group: auth
  href: https://artifacts.apis.io/cheaf/security/cheaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheaf-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cheaf/terms/cheaf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cheaf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cheaf/privacy/cheaf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cheaf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cheaf/eligibility/cheaf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cheaf-eligibility.yml
created: '2026-07-17'
description: Cheaf is a mobile food-rescue marketplace that connects supermarkets, restaurants, bakeries, and food retailers holding surplus inventory with consumers who buy it as discounted "surprise packages" at pickup, cutting food waste while helping merchants recover value on stock that would otherwise be thrown away. Founded in Mexico in 2020, the consumer app operates across Mexico, Chile, and Argentina, has more than 3.5 million users, and reports millions of kilograms of food rescued and greenhouse-gas emissions avoided. Businesses list surplus through a merchant onboarding portal and pay a commission on sales; consumers browse and reserve packages through the mobile app. This API Evangelist profile tracks Cheaf's public web and developer surface; Cheaf is a consumer/merchant mobile platform and does not currently publish a public developer API, SDKs, or documentation.
image: https://framerusercontent.com/images/4h9crLDsifVi0ceCmKZXKwezdCI.png
layout: provider
modified: '2026-07-18'
name: Cheaf
nav: Providers
network: true
overview: 'Cheaf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Marketplace, Food Waste, and Sustainability.


  Cheaf''s developer surface includes signup flow, support, and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.6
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
screenshot: https://apis.io/screenshots/cheaf/cheaf-2026-07-25T205129.png
security:
- kind: domain-security
  name: Cheaf Domain Security
  slug: cheaf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cheaf
tags:
- Company
- Food Tech
- Marketplace
- Food Waste
- Sustainability
- Retail
- Mobile App
- Latin America
website: https://cheaf.com
---
