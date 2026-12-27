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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.naluri.life/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.naluri.life/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/naluri/security/naluri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naluri-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/naluri/security/naluri-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/naluri-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://naluri.scrut.io/
- group: company
  title: ''
  type: Website
  url: https://naluri.life
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naluri.life/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naluri.life/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.naluri.life/contact-us/customer-support
- group: company
  title: ''
  type: Blog
  url: https://www.naluri.life/community
- group: commercial
  href: https://artifacts.apis.io/naluri/terms/naluri-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/naluri-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/naluri/privacy/naluri-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naluri-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/naluri/compliance/naluri-compliance.yml
  title: ''
  type: Attestations
  url: compliance/naluri-compliance.yml
- group: other
  href: https://artifacts.apis.io/naluri/eligibility/naluri-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/naluri-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/naluri/ai-preferences/naluri-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/naluri-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/naluri/data-license/naluri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/naluri-data-license.yml
created: '2026-07-17'
description: Naluri is a digital health and corporate wellness platform operating across Southeast Asia. It delivers Employee Assistance Programmes, chronic disease management (mental health, obesity, diabetes, hypertension, and cholesterol), health coaching and consultations, performance workshops, and Mental Health First Aid training for employers, insurers, and individuals. The company reports serving over one million members and 200-plus companies, and states it is certified for HIPAA, GDPR, and ISO/IEC 27001. No public developer portal, API documentation, or API surface is published as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/naluri.png
layout: provider
modified: '2026-10-06'
name: Naluri
nav: Providers
network: true
overview: 'Naluri is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Wellness.


  Naluri''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naluri/naluri-2026-08-07T184615.png
security:
- kind: domain-security
  name: Naluri Domain Security
  slug: naluri-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Naluri Trust Center
  slug: naluri-trust-center
  summary_line: ISO/IEC 27001, HIPAA, GDPR
slug: naluri
tags:
- Company
- Health
- Healthcare
- Digital Health
- Wellness
- Mental Health
- Employee Assistance
- Chronic Disease Management
website: https://naluri.life
---
