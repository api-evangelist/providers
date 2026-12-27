---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.futuredontics.com/'', ''status'': 301, ''note'': ''declared website redirects to https://join1800dentist.com/ — a different registrable domain (futuredontics.com -> join1800dentist.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: auth
  href: https://artifacts.apis.io/futuredontics/security/futuredontics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futuredontics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.futuredontics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://join1800dentist.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://join1800dentist.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://join1800dentist.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/futuredontics/terms/futuredontics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/futuredontics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/futuredontics/privacy/futuredontics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/futuredontics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/futuredontics/eligibility/futuredontics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/futuredontics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/futuredontics/ai-preferences/futuredontics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/futuredontics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/futuredontics/data-license/futuredontics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/futuredontics-data-license.yml
created: '2026-07-17'
description: Futuredontics is the parent company of 1-800-DENTIST, a dental marketing and patient-acquisition business with more than 38 years serving dental practices across the United States. Its core offerings are PatientLeads, a pay-per-call program that routes live new-patient calls (with AI-powered call screening) to practices on month-to-month terms, and PatientActivator, patient-engagement software that automates appointment reminders, review requests, and reputation management. The company reports serving 5,000+ practices, handling roughly 70,000 calls per month, and scheduling over two million appointments through its platform. Futuredontics is a portfolio company of Bain Capital Ventures. It is tracked in the API Evangelist network as a company profile; no public API, developer portal, or machine-readable API specification was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/futuredontics.png
layout: provider
modified: '2026-07-19'
name: Futuredontics
nav: Providers
network: true
overview: 'Futuredontics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Dental, Marketing, and Healthcare.


  Futuredontics'' developer surface includes support and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/futuredontics/futuredontics-2026-07-25T215332.png
security:
- kind: domain-security
  name: Futuredontics Domain Security
  slug: futuredontics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: futuredontics
tags:
- Company
- Commerce
- Dental
- Marketing
- Healthcare
- Lead Generation
- Patient Engagement
website: https://www.futuredontics.com/
---
