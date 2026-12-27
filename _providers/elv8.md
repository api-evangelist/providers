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
  type: Blog
  url: https://www.scout-financial.com/blog
- group: auth
  href: https://artifacts.apis.io/elv8/security/elv8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elv8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scout-financial.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://s3.us-east-1.amazonaws.com/scout.prod.public.documents/legal/Scout+Terms+of+Use+(10.29.2024).pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s3.us-east-1.amazonaws.com/scout.prod.public.documents/legal/Scout+Privacy+Policy+2025.pdf
- group: commercial
  href: https://artifacts.apis.io/elv8/terms/elv8-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elv8-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elv8/privacy/elv8-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elv8-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elv8/eligibility/elv8-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elv8-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elv8/ai-preferences/elv8-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elv8-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elv8/data-license/elv8-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elv8-data-license.yml
created: '2026-07-17'
description: ELV8 Inc. operates Scout, a financial platform built for college athletes and athletic departments navigating Name, Image, and Likeness (NIL) income. Scout provides NIL income tracking and management, financial education with one-on-one coaching, payment processing for schools (per diems, bonuses, and NIL payments), roster cap-management and compliance tooling, and business-setup assistance such as LLC formation and tax filing. ELV8 Inc. is an SEC-registered investment adviser and works with 30-plus college athletic programs serving thousands of athletes. It was surfaced as a Techstars-backed portfolio company and added to the API Evangelist network. Scout is a consumer/institutional fintech product and does not currently publish a public developer API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elv8.png
layout: provider
modified: '2026-10-06'
name: ELV8
nav: Providers
network: true
overview: 'ELV8 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, NIL, and College Athletics.


  ELV8''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elv8/elv8-2026-07-25T213212.png
security:
- kind: domain-security
  name: ELV8 Domain Security
  slug: elv8-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elv8
tags:
- Company
- Fintech
- Financial Services
- NIL
- College Athletics
- Payments
- Investment Advisory
- Compliance
website: https://www.scout-financial.com/
---
