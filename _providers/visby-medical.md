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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://visby.com
- group: operate
  title: ''
  type: Support
  url: https://visby.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://visby.com/pages/faqs
- group: company
  title: ''
  type: Blog
  url: https://visby.com/blogs/health
- group: commercial
  title: ''
  type: Pricing
  url: https://visby.com/products/visby-womens-at-home-sti-test-kit
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visby.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visby.com/policies/terms-of-service
- group: auth
  href: https://artifacts.apis.io/visby-medical/security/visby-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visby-medical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/visby-medical/well-known/visby-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visby-medical-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/visby-medical/terms/visby-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/visby-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/visby-medical/privacy/visby-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/visby-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/visby-medical/eligibility/visby-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/visby-medical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/visby-medical/ai-preferences/visby-medical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/visby-medical-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/visby-medical/data-license/visby-medical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/visby-medical-data-license.yml
created: '2026-07-17'
description: Visby Medical is a molecular diagnostics company that has miniaturized the gold-standard PCR laboratory onto a single-use, palm-sized point-of-care device, delivering lab-quality results in about 30 minutes without any instrument, sample transport, or lab infrastructure. Its consumer offering (sold direct at visby.com) is an FDA-authorized at-home women's sexual health test that detects Chlamydia, Gonorrhea, and Trichomoniasis, paired with same-day telehealth consultation on a positive result. Visby also builds point-of-care PCR platforms for clinical and respiratory pathogen testing. The company is backed by venture investors including Amplify Partners. This API Evangelist profile tracks Visby Medical as a company; the business is a hardware diagnostics and direct-to-consumer commerce operation and does not publish a first-party developer API, SDK, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/visby-medical.png
layout: provider
modified: '2026-07-21'
name: Visby Medical
nav: Providers
network: true
overview: 'Visby Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Biology, Diagnostics, Molecular Diagnostics, and PCR.


  Visby Medical''s developer surface includes support, engineering blog, pricing, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/visby-medical/visby-medical-2026-09-02T170029.png
security:
- kind: domain-security
  name: Visby Medical Domain Security
  slug: visby-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visby-medical
tags:
- Company
- Digital Biology
- Diagnostics
- Molecular Diagnostics
- PCR
- Point of Care
- Healthcare
- Sexual Health
- Medical Devices
- Telehealth
- At-Home Testing
- FDA-Approved
website: https://visby.com
---
