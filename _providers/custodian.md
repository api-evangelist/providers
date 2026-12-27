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
  url: https://getcustodian.com
- group: company
  title: ''
  type: Blog
  url: https://blog.getcustodian.com
- group: operate
  title: ''
  type: Support
  url: https://getcustodian.com/contactanos/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcustodian.com/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcustodian.com/aviso-de-privacidad/
- group: other
  title: ''
  type: iOS App
  url: https://apps.apple.com/mx/app/custodian-coach/id1576452377
- group: other
  title: ''
  type: Android App
  url: https://play.google.com/store/apps/details?id=com.inventivehack.custodian&hl=es
- group: auth
  href: https://artifacts.apis.io/custodian/security/custodian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/custodian-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/custodian/terms/custodian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/custodian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/custodian/privacy/custodian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/custodian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/custodian/eligibility/custodian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/custodian-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/custodian/ai-preferences/custodian-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/custodian-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/custodian/data-license/custodian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/custodian-data-license.yml
created: '2026-07-17'
description: Custodian (getcustodian.com) is a Mexico City-based consumer mobile application and insurtech service that centralizes vehicle documentation and automotive administrative tasks. The app helps drivers organize and store important paperwork, track expiration dates for registration, insurance policies, and health certificates, receive renewal notifications, and get assistance with auto-insurance renewals and claims management. A premium annual subscription (450 MXN) adds full document-handling and verification services (including Mexico City vehicle verification). Custodian is a consumer app distributed via the Apple App Store and Google Play; it does not publish a public developer API, developer portal, or OpenAPI at this time. Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/custodian.png
layout: provider
modified: '2026-07-18'
name: Custodian
nav: Providers
network: true
overview: 'Custodian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Claims Management, and Automotive.


  Custodian''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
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
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/custodian/custodian-2026-07-25T211006.png
security:
- kind: domain-security
  name: Custodian Domain Security
  slug: custodian-domain-security
  summary_line: TLSv1.2 · DMARC
slug: custodian
tags:
- Company
- Insurance
- Insurtech
- Claims Management
- Automotive
- Mobile App
- Mexico
- Consumer
website: https://getcustodian.com
---
