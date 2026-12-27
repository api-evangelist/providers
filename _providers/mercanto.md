---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://mercanto.mx/blog
- group: company
  title: ''
  type: Website
  url: https://mercanto.mx/
- group: start
  title: ''
  type: SignUp
  url: https://forms.gle/HBkJEAG1ZQjpHyM99
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mercanto.mx/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mercanto.mx/politicas-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://api.whatsapp.com/send/?phone=525561469874
- group: agent
  href: https://artifacts.apis.io/mercanto/well-known/mercanto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mercanto-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mercanto/well-known/mercanto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mercanto-security.txt
- group: auth
  href: https://artifacts.apis.io/mercanto/security/mercanto-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mercanto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mercanto/security/mercanto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mercanto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mercanto/security/mercanto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercanto-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mercanto/terms/mercanto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mercanto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mercanto/privacy/mercanto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mercanto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mercanto/eligibility/mercanto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mercanto-eligibility.yml
created: '2026-07-17'
description: Mercanto (mercanto.mx) is a Mexican B2B wholesale marketplace that supplies restaurants, cafeterias, and food-service businesses with ingredients, groceries, cleaning supplies, and packaging bought at wholesale from vetted suppliers, with negotiated pricing and next-day delivery. Buyers order across categories including produce, groceries and pantry, dairy and eggs, proteins and cold cuts, bakery and desserts, beverages, frozen foods, and non-food items, while Mercanto handles supplier selection, negotiation, and fulfillment. The company is backed by Bain Capital Ventures. Its customer-facing storefront runs on a private backend (api.mercanto.mx) that is not publicly documented for third-party developers, so there is no public API product, developer portal, or SDK surface at this time.
image: https://mercanto.mx/favicon.ico
layout: provider
modified: '2026-10-06'
name: Mercanto
nav: Providers
network: true
overview: 'Mercanto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Marketplace, Wholesale, and Food and Beverage.


  Mercanto''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mercanto/mercanto-2026-08-07T172548.png
security:
- kind: domain-security
  name: Mercanto Domain Security
  slug: mercanto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mercanto Vulnerability Disclosure
  slug: mercanto-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mercanto
tags:
- Company
- Commerce
- Marketplace
- Wholesale
- Food and Beverage
- Restaurant
- B2B
- Supply Chain
- Grocery
- Mexico
website: https://mercanto.mx/
---
