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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/newdays/security/newdays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newdays-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newdays.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.newdays.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.newdays.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.newdays.ai/legal/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://newdays.ai/newsroom
- group: other
  title: ''
  type: Research
  url: https://newdays.ai/research
- group: company
  title: ''
  type: Partners
  url: https://newdays.ai/partners
- group: commercial
  href: https://artifacts.apis.io/newdays/terms/newdays-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newdays-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newdays/eligibility/newdays-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newdays-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newdays/ai-preferences/newdays-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newdays-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/newdays/data-license/newdays-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newdays-data-license.yml
created: '2026-07-17'
description: 'NewDays is a cognitive health company backed by General Catalyst that delivers a clinically proven, Medicare-covered program for people living with mild cognitive impairment (MCI) or dementia. The service pairs a dedicated licensed cognitive clinician with AI-guided brain-training exercises delivered remotely from home: a free consultation, ongoing telehealth sessions, and clinician-supervised AI exercises between visits. NewDays reports that 75% of participants showed improved cognitive function on ACE-III assessments and that dementia participants delayed symptom progression by more than a year versus an untreated baseline. NewDays is a direct-to-patient telehealth offering with no public developer program, API, SDKs, or documentation surface; this profile captures the company''s identity and public web properties for the API Evangelist network.'
image: https://newdays.ai/favicon.ico
layout: provider
modified: '2026-07-20'
name: NewDays
nav: Providers
network: true
overview: 'NewDays is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Cognitive Health, Dementia, and Telehealth.


  NewDays'' developer surface includes signup flow, engineering blog, and 10 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 12.1
      score: 2.9
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newdays/newdays-2026-08-07T185102.png
security:
- kind: domain-security
  name: NewDays Domain Security
  slug: newdays-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newdays
tags:
- Company
- Health
- Cognitive Health
- Dementia
- Telehealth
- Digital Therapeutics
- Artificial Intelligence
- Medicare
website: https://newdays.ai
---
