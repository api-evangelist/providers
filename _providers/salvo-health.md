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
  type: BlogRSS
  url: https://www.salvohealth.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/salvo-health/security/salvo-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salvo-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.salvohealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.salvohealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salvohealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salvohealth.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://forms.salvohealth.com/getstarted
- group: operate
  title: ''
  type: Support
  url: mailto:support@salvohealth.com
- group: commercial
  href: https://artifacts.apis.io/salvo-health/terms/salvo-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salvo-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salvo-health/privacy/salvo-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salvo-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salvo-health/eligibility/salvo-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salvo-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/salvo-health/ai-preferences/salvo-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/salvo-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/salvo-health/data-license/salvo-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/salvo-health-data-license.yml
created: '2026-07-17'
description: Salvo Health is a virtual care company delivering continuous gastrointestinal and metabolic care through integrated, tech-enabled clinical teams. Its platform pairs registered dietitians, licensed nurses, and behavioral health specialists with a patient mobile app and remote patient monitoring to manage conditions including IBS, obesity, GLP-1/anti-obesity therapy, and fatty liver disease (MASH/MASLD). Adherence data and monthly patient reports are integrated directly into provider EHR systems. Salvo Health is a portfolio company of Threshold Ventures. As of this profile the company exposes no public developer API, SDK, or documentation surface; this record captures its public identity and web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salvo-health.png
layout: provider
modified: '2026-10-06'
name: Salvo Health
nav: Providers
network: true
overview: 'Salvo Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Gastrointestinal, and Metabolic Health.


  Salvo Health''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salvo-health/salvo-health-2026-09-02T154332.png
security:
- kind: domain-security
  name: Salvo Health Domain Security
  slug: salvo-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salvo-health
tags:
- Company
- Healthcare
- Digital Health
- Gastrointestinal
- Metabolic Health
- Remote Patient Monitoring
- Virtual Care
- EHR Integration
website: https://www.salvohealth.com/
---
