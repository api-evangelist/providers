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
- group: agent
  href: https://artifacts.apis.io/fitco/llms/fitco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitco-llms.txt
- group: auth
  href: https://artifacts.apis.io/fitco/security/fitco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitcolatam.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fitcolatam.com/precios/
- group: company
  title: ''
  type: Blog
  url: https://www.fitcolatam.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fitcolatam.com/terminos-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fitcolatam.com/politica-de-privacidad/
- group: commercial
  href: https://artifacts.apis.io/fitco/terms/fitco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fitco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fitco/privacy/fitco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fitco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fitco/eligibility/fitco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fitco-eligibility.yml
created: '2026-07-17'
description: Fitco is the leading management software for boutique fitness studios and gyms in Latin America. It lets centers administer reservations, memberships, payments, online classes and check-in, and provides a custom website and mobile app for each studio's members. It specializes in pilates, barre, indoor cycling, yoga, functional training, strength, sports academies and wellness centers. Fitco operates in Mexico, Peru, Colombia, Chile, Argentina and the United States; as of May 2026 more than 1,400 fitness centers use it. It integrates online payments via Stripe and Mercado Pago and customer acquisition via Wellhub and TotalPass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fitco.png
layout: provider
modified: '2026-07-19'
name: FITCO
nav: Providers
network: true
overview: 'FITCO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Gym Management, Software-as-a-Service, and Latin America.


  FITCO''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 13.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fitco/fitco-2026-07-25T214630.png
security:
- kind: domain-security
  name: FITCO Domain Security
  slug: fitco-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fitco
tags:
- Company
- Fitness
- Gym Management
- Software-as-a-Service
- Latin America
- Booking
- Membership
- Payments
- Wellness
- Boutique Fitness
website: https://fitcolatam.com
---
