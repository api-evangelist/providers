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
  url: https://siren.care
- group: operate
  title: ''
  type: Support
  url: https://support.siren.care/
- group: company
  title: ''
  type: Blog
  url: https://siren.care/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siren.care/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siren.care/terms-of-use
- group: auth
  href: https://artifacts.apis.io/siren/security/siren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siren-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/siren/terms/siren-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/siren-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/siren/privacy/siren-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/siren-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/siren/eligibility/siren-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/siren-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/siren/ai-preferences/siren-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/siren-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/siren/data-license/siren-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/siren-data-license.yml
created: '2026-07-17'
description: Siren is a digital health company that makes temperature-monitoring smart socks to prevent diabetic foot ulcers. The seamless, machine-washable socks require no charging or smartphone; embedded sensors continuously track foot temperature to detect the early inflammation that precedes an ulcer, and licensed nurses review the data and alert the patient's healthcare provider. Siren pairs the hardware with a remote patient monitoring service billed through providers and payers, and operates as a HIPAA-regulated healthcare business rather than a developer platform. It is backed by 500 Global and DCM Ventures. As surveyed for the API Evangelist network, Siren publishes no public developer API, SDK, or documentation surface; this profile captures its identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/siren.png
layout: provider
modified: '2026-07-21'
name: Siren
nav: Providers
network: true
overview: 'Siren is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Remote Patient Monitoring, Diabetes, and Wearables.


  Siren''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 11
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
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/siren/siren-2026-09-02T155645.png
security:
- kind: domain-security
  name: Siren Domain Security
  slug: siren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: siren
tags:
- Company
- Digital Health
- Remote Patient Monitoring
- Diabetes
- Wearables
- Medical Devices
- Health Tech
website: https://siren.care
---
