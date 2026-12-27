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
  url: https://medall.org
- group: start
  title: ''
  type: SignUp
  url: https://app.medall.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medall.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medall.org/privacy
- group: auth
  href: https://artifacts.apis.io/medall/security/medall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medall-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/medall/terms/medall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medall/privacy/medall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medall/eligibility/medall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medall-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/medall/ai-preferences/medall-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/medall-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/medall/data-license/medall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medall-data-license.yml
created: '2026-07-17'
description: MedAll is a UK-founded healthcare education platform on a mission to make medical education radically accessible. It hosts live and on-demand courses, conferences, workshops, webinars and training sessions for healthcare professionals, students and organisations, and provides event management tooling for registrations, feedback forms, certificates, abstracts, schedules and digital poster halls, alongside CME (continuing medical education), question banks and mobile apps for iOS and Android. The platform is used by clinicians and institutions worldwide. As of this enrichment pass MedAll publishes no public API, developer portal, SDKs or webhooks; this profile captures its public identity and domain-security posture. Backed by Seedcamp.
image: https://medall.org/lib_aHdYKDVyntNTXkuN/0qn5wqfencthnohu.png?w=1200&h=630&fit=crop
layout: provider
modified: '2026-07-20'
name: MedAll
nav: Providers
network: true
overview: 'MedAll is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Education, Education, and Training.


  MedAll''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/medall/medall-2026-08-07T172312.png
security:
- kind: domain-security
  name: MedAll Domain Security
  slug: medall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medall
tags:
- Company
- Healthcare
- Medical Education
- Education
- Training
- Event
- Continuing Medical Education
- Health Tech
website: https://medall.org
---
