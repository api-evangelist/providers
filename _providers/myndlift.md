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
  url: https://myndlift.com
- group: start
  title: ''
  type: SignUp
  url: https://signup.myndlift.com/
- group: company
  title: ''
  type: Blog
  url: https://myndlift.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myndlift.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myndlift.com/terms-of-service-individuals
- group: auth
  href: https://artifacts.apis.io/myndlift/security/myndlift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myndlift-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/myndlift/terms/myndlift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myndlift-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/myndlift/eligibility/myndlift-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/myndlift-eligibility.yml
created: '2026-07-17'
description: Myndlift is a digital neurofeedback and mental-health company that pairs a consumer/clinical mobile app with a wearable EEG brain-sensing headband (Muse) to deliver therapist-guided, personalized brain-training programs. The platform provides brain mapping and assessments, gamified real-time neurofeedback sessions, progress tracking, and remote-monitoring dashboards used by both individuals and mental-health practitioners for attention, anxiety, stress, sleep, and peak-performance goals. Backed by 500 Global, the company reports 26,000+ members and more than one million neurofeedback sessions delivered. No public developer API, SDK, or developer portal is currently published; this profile is maintained in the API Evangelist network as a company record with verified identity links.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myndlift.png
layout: provider
modified: '2026-07-20'
name: Myndlift
nav: Providers
network: true
overview: 'Myndlift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neurofeedback, Mental Health, Digital Health, and EEG.


  Myndlift''s developer surface includes signup flow, engineering blog, and 6 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/myndlift/myndlift-2026-08-07T184533.png
security:
- kind: domain-security
  name: Myndlift Domain Security
  slug: myndlift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myndlift
tags:
- Company
- Neurofeedback
- Mental Health
- Digital Health
- EEG
- Brain Training
- Wearables
- Telehealth
website: https://myndlift.com
---
