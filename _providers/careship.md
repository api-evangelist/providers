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
  href: https://artifacts.apis.io/careship/security/careship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careship-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.careship.de/
- group: company
  title: ''
  type: Blog
  url: https://www.careship.de/senioren-ratgeber/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.careship.de/preise
- group: operate
  title: ''
  type: Support
  url: https://www.careship.de/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.careship.de/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.careship.de/datenschutz/
- group: commercial
  href: https://artifacts.apis.io/careship/terms/careship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careship/privacy/careship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/careship/eligibility/careship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careship-eligibility.yml
created: '2026-07-17'
description: Careship (operated by Care Companion GmbH, Berlin) is a German senior-care marketplace that connects elderly people and their families with vetted, non-medical everyday helpers ("Alltagshilfen") from their own neighborhoods. The platform covers companionship, shopping, household support, mobility and leisure, light personal care, and dementia support, and helps families finance care through statutory long-term care insurance (Pflegekasse). Careship operates across 20+ German cities including Berlin, Hamburg, Munich, Cologne, Frankfurt, Stuttgart, and Dresden. It was added to the API Evangelist network as a portfolio company of Creandum; it is a consumer care-services business with no public developer or API surface at this time.
image: https://www.careship.de/favicon.ico
layout: provider
modified: '2026-07-18'
name: Careship
nav: Providers
network: true
overview: 'Careship is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Elder Care, Senior Care, and Caregiving.


  Careship''s developer surface includes engineering blog, pricing, support, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.54
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/careship/careship-2026-07-25T204558.png
security:
- kind: domain-security
  name: Careship Domain Security
  slug: careship-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: careship
tags:
- Company
- Healthcare
- Elder Care
- Senior Care
- Caregiving
- Marketplace
- Germany
- Home Care
website: https://www.careship.de/
---
