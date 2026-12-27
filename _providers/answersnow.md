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
  url: https://getanswersnow.com/
- group: company
  title: ''
  type: Blog
  url: https://getanswersnow.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://getanswersnow.com/autism-support
- group: start
  title: ''
  type: Login
  url: https://web.getanswersnow.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getanswersnow.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getanswersnow.com/terms
- group: auth
  href: https://artifacts.apis.io/answersnow/security/answersnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/answersnow-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/answersnow/terms/answersnow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/answersnow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/answersnow/privacy/answersnow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/answersnow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/answersnow/eligibility/answersnow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/answersnow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/answersnow/ai-preferences/answersnow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/answersnow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/answersnow/data-license/answersnow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/answersnow-data-license.yml
created: '2026-07-17'
description: AnswersNow is a virtual Applied Behavior Analysis (ABA) therapy provider for individuals with autism, delivering personalized, evidence-based care from board-certified behavior analysts (BCBAs) through its proprietary telehealth platform. Families access one-on-one therapy sessions, caregiver and parent training, and individualized treatment plans remotely, expanding access to ABA care in areas with limited in-person availability. AnswersNow accepts major insurance carriers including Medicaid, is BHCOE accredited and a CASP member organization, and was surfaced to the API Evangelist network as a Techstars portfolio company. This profile has been enriched with company identity and domain-security posture; AnswersNow publishes a consumer web application (web.getanswersnow.com) but no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/answersnow.png
layout: provider
modified: '2026-07-17'
name: AnswersNow
nav: Providers
network: true
overview: 'AnswersNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Autism, and ABA Therapy.


  AnswersNow''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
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
screenshot: https://apis.io/screenshots/answersnow/answersnow-2026-07-25T200316.png
security:
- kind: domain-security
  name: AnswersNow Domain Security
  slug: answersnow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: answersnow
tags:
- Company
- Healthcare
- Telehealth
- Autism
- ABA Therapy
- Behavioral Health
- Mental Health
- Digital Health
website: https://getanswersnow.com/
---
