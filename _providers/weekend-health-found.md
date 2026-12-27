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
- group: auth
  href: https://artifacts.apis.io/weekend-health-found/security/weekend-health-found-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weekend-health-found-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weekendhealth.com/
- group: operate
  title: Found Help Center
  type: Support
  url: https://support.joinfound.com/
- group: company
  title: Found Blog
  type: Blog
  url: https://www.joinfound.com/blog
- group: commercial
  title: Found Plans and Pricing
  type: Pricing
  url: https://www.joinfound.com/plans-and-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weekendhealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weekendhealth.com/privacy
- group: auth
  href: https://artifacts.apis.io/weekend-health-found/security/weekend-health-found-domain-security.yml
  title: Domain security posture (probed)
  type: DomainSecurity
  url: security/weekend-health-found-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/weekend-health-found/terms/weekend-health-found-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weekend-health-found-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weekend-health-found/privacy/weekend-health-found-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weekend-health-found-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/weekend-health-found/eligibility/weekend-health-found-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weekend-health-found-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/weekend-health-found/ai-preferences/weekend-health-found-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/weekend-health-found-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/weekend-health-found/data-license/weekend-health-found-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weekend-health-found-data-license.yml
created: '2026-07-17'
description: Weekend Health, Inc. (operating as Found / Found Health) is a consumer telehealth company offering personalized, science-based weight-loss care, including GLP-1 and other obesity medications, clinician oversight, coaching, and habit-change support delivered direct-to-consumer and through employer and health-plan channels. It was surfaced as a portfolio company of dcm-ventures and added to the API Evangelist network. No public developer API, documentation, or developer portal is published as of this enrichment pass; the profile carries the company identity plus a probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weekend-health-found.png
layout: provider
modified: '2026-07-21'
name: Weekend Health (Found)
nav: Providers
network: true
overview: 'Weekend Health (Found) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Healthcare, Telehealth, and Weight Loss.


  Weekend Health (Found)''s developer surface includes support, engineering blog, pricing, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/weekend-health-found/weekend-health-found-2026-09-02T170551.png
security:
- kind: domain-security
  name: Weekend Health (Found) Domain Security
  slug: weekend-health-found-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: weekend-health-found
tags:
- Company
- Consumer
- Healthcare
- Telehealth
- Weight Loss
- GLP-1
- Digital Health
website: https://www.weekendhealth.com/
---
