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
  url: https://www.synapticure.com
- group: company
  title: ''
  type: Blog
  url: https://www.synapticure.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.synapticure.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://my.synapticure.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synapticure.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synapticure.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synapticure-inc
- group: auth
  href: https://artifacts.apis.io/synapticure/security/synapticure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synapticure-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/synapticure/well-known/synapticure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synapticure-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/synapticure/terms/synapticure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synapticure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synapticure/privacy/synapticure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synapticure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synapticure/eligibility/synapticure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synapticure-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/synapticure/ai-preferences/synapticure-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/synapticure-ai-preferences.yml
created: '2026-07-17'
description: Synapticure is a virtual-first telehealth company delivering comprehensive, specialist neurology care for people living with neurodegenerative and complex neurological conditions, including ALS/PLS, Parkinson's, Alzheimer's, dementia, Huntington's, and multiple sclerosis. Founded in 2021 by ALS patient Brian Wallach and caregiver Sandra Abrevaya, the company integrates 24/7 access to neurologists, behavioral health (psychiatry and therapy), care coordination, genetic testing, clinical-trial navigation, and insurance support into a single virtual care experience available in all 50 states and covered by most insurance. It is accredited by The Joint Commission and maintains AICPA SOC 2 compliance. Synapticure operates as a healthcare provider and does not publish a public developer program or API; this profile was surfaced as a GV portfolio company and enriched with real, published identity and security signals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synapticure.png
layout: provider
modified: '2026-07-21'
name: Synapticure
nav: Providers
network: true
overview: 'Synapticure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Telehealth, and Neurology.


  Synapticure''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synapticure/synapticure-2026-09-02T161450.png
security:
- kind: domain-security
  name: Synapticure Domain Security
  slug: synapticure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synapticure
tags:
- Company
- Life Sciences
- Healthcare
- Telehealth
- Neurology
- Digital Health
- Virtual Care
- Patient Care
website: https://www.synapticure.com
---
