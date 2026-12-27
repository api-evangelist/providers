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
  href: https://artifacts.apis.io/summer-health/security/summer-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/summer-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.summerhealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.summerhealth.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.summerhealth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://grow.summerhealth.com/parent/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.summerhealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.summerhealth.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:help@summerhealth.com
- group: commercial
  href: https://artifacts.apis.io/summer-health/terms/summer-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/summer-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/summer-health/eligibility/summer-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/summer-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/summer-health/ai-preferences/summer-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/summer-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/summer-health/data-license/summer-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/summer-health-data-license.yml
created: '2026-07-17'
description: Summer Health is a pediatric health company offering families fast, board-certified pediatric care. Its flagship consumer service provides comprehensive at-home blood work for children ages 8-18 (one blood draw covering 74 biomarkers) reviewed by board-certified pediatricians over video, alongside text-based urgent-care messaging with pediatric clinicians. The service is HSA/FSA eligible and LegitScript-approved. Summer Health is a consumer-facing telehealth offering and does not currently publish a public developer program, API documentation, or third-party integration surface. This profile was surfaced as a portfolio company of Lux Capital and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/summer-health.png
layout: provider
modified: '2026-07-21'
name: Summer Health
nav: Providers
network: true
overview: 'Summer Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Pediatrics, and Digital Health.


  Summer Health''s developer surface includes engineering blog, pricing, signup flow, support, and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/summer-health/summer-health-2026-09-02T161149.png
security:
- kind: domain-security
  name: Summer Health Domain Security
  slug: summer-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: summer-health
tags:
- Company
- Healthcare
- Telehealth
- Pediatrics
- Digital Health
- Blood Testing
- Consumer Health
website: https://www.summerhealth.com
---
