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
  url: https://www.talkiatry.com
- group: company
  title: ''
  type: Blog
  url: https://www.talkiatry.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.talkiatry.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talkiatry.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talkiatry.com/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://www.talkiatry.com/careers/jobs
- group: company
  title: ''
  type: Press
  url: https://www.talkiatry.com/press
- group: auth
  href: https://artifacts.apis.io/talkiatry/security/talkiatry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkiatry-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/talkiatry/terms/talkiatry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/talkiatry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/talkiatry/privacy/talkiatry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/talkiatry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/talkiatry/eligibility/talkiatry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/talkiatry-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/talkiatry/ai-preferences/talkiatry-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/talkiatry-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/talkiatry/data-license/talkiatry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/talkiatry-data-license.yml
created: '2026-07-17'
description: Talkiatry is an online psychiatry (telepsychiatry) platform that connects patients with in-network, employed psychiatrists and therapists for virtual mental health care. Patients begin with a free online assessment that matches them to a psychiatrist, then attend video visits for evaluation, medication management, and talk therapy. Talkiatry treats conditions including ADHD, depression, anxiety, bipolar disorder, PTSD, and OCD, works with major insurance plans, and operates as a HIPAA-compliant, LegitScript-certified telehealth provider. The company is backed by a16z. As of this enrichment pass Talkiatry publishes a consumer telehealth website but no public developer API, API documentation, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talkiatry.png
layout: provider
modified: '2026-07-21'
name: Talkiatry
nav: Providers
network: true
overview: 'Talkiatry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Telehealth, and Telepsychiatry.


  Talkiatry''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 12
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.8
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
screenshot: https://apis.io/screenshots/talkiatry/talkiatry-2026-09-02T162457.png
security:
- kind: domain-security
  name: Talkiatry Domain Security
  slug: talkiatry-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: talkiatry
tags:
- Company
- Healthcare
- Mental Health
- Telehealth
- Telepsychiatry
- Psychiatry
- Behavioral Health
- Digital Health
website: https://www.talkiatry.com
---
