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
  type: BlogRSS
  url: https://oshihealth.com/feed/
- group: auth
  href: https://artifacts.apis.io/oshi-health/security/oshi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oshi-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oshihealth.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://oshihealth.com/pricing-insurance/
- group: company
  title: ''
  type: Blog
  url: https://oshihealth.com/learn/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oshihealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oshihealth.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/oshi-health/terms/oshi-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oshi-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oshi-health/privacy/oshi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oshi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oshi-health/eligibility/oshi-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oshi-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oshi-health/ai-preferences/oshi-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oshi-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oshi-health/data-license/oshi-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oshi-health-data-license.yml
created: '2026-07-17'
description: Oshi Health is a virtual, whole-person gastrointestinal (GI) care clinic delivering insurance-covered telehealth to patients with digestive conditions such as IBS, GERD, Crohn's disease, and ulcerative colitis. Care is provided by a coordinated team of GI providers, registered dietitians, and gut-brain behavioral health specialists, and is offered to members through major health plans and employers. Oshi Health is a patient-facing healthcare services company rather than an API producer; it publishes no public developer API, developer portal, SDKs, or /.well-known/ discovery surface. This profile was added to the API Evangelist network as a portfolio company of Bessemer Venture Partners and enriched with the artifacts the company genuinely publishes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oshi-health.png
layout: provider
modified: '2026-10-06'
name: Oshi Health
nav: Providers
network: true
overview: 'Oshi Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Gastroenterology, and Digital Health.


  Oshi Health''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.9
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
screenshot: https://apis.io/screenshots/oshi-health/oshi-health-2026-08-07T191005.png
security:
- kind: domain-security
  name: Oshi Health Domain Security
  slug: oshi-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oshi-health
tags:
- Company
- Healthcare
- Telehealth
- Gastroenterology
- Digital Health
- Virtual Care
website: https://oshihealth.com/
---
