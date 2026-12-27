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
- group: company
  title: ''
  type: Website
  url: https://carreirabeauty.com
- group: start
  title: ''
  type: Login
  url: https://carreirabeauty.com/login
- group: operate
  title: ''
  type: HelpCenter
  url: https://carreirabeauty.com/perguntas-frequentes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carreirabeauty.com/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carreirabeauty.com/privacidade
- group: auth
  href: https://artifacts.apis.io/carreira-beauty/security/carreira-beauty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carreira-beauty-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/carreira-beauty/terms/carreira-beauty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carreira-beauty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carreira-beauty/privacy/carreira-beauty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carreira-beauty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carreira-beauty/eligibility/carreira-beauty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carreira-beauty-eligibility.yml
created: '2026-07-17'
description: Carreira Beauty (carreirabeauty.com) is a Brazilian online job marketplace connecting beauty, aesthetics, and wellness professionals with employment and freelance opportunities. The platform operates as a two-sided network that lets professionals — manicurists, hairdressers, estheticians, makeup artists, barbers, masotherapists, eyebrow designers, and salon receptionists — create a free professional profile and discover nearby openings, while salons, aesthetic clinics, spas, and studios post jobs and freelance ("freelas") shifts. It offers geographic filtering to match professionals with local roles, direct employer-to-professional communication over WhatsApp, and one free job posting per business with no credit card required. It is a portfolio company of 500 Global. Carreira Beauty is a consumer web application and does not currently publish a public developer API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carreira-beauty.png
layout: provider
modified: '2026-07-18'
name: Carreira Beauty
nav: Providers
network: true
overview: Carreira Beauty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Wellness, Aesthetics, and Job.
random_paper: 16
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carreira-beauty/carreira-beauty-2026-07-25T204634.png
security:
- kind: domain-security
  name: Carreira Beauty Domain Security
  slug: carreira-beauty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carreira-beauty
tags:
- Company
- Beauty
- Wellness
- Aesthetics
- Job
- Employment
- Marketplace
- Brazil
website: https://carreirabeauty.com
---
