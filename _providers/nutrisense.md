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
  href: https://artifacts.apis.io/nutrisense/security/nutrisense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrisense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nutrisense.io/
- group: operate
  title: ''
  type: Support
  url: https://support.nutrisense.io
- group: company
  title: ''
  type: Blog
  url: https://www.nutrisense.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nutrisense.io/products/cgm-plans
- group: start
  title: ''
  type: Login
  url: https://members.nutrisense.io/video-calls/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutrisense.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutrisense.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nutrisense
- group: agent
  href: https://artifacts.apis.io/nutrisense/llms/nutrisense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nutrisense-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nutrisense/terms/nutrisense-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nutrisense-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nutrisense/privacy/nutrisense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nutrisense-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nutrisense/eligibility/nutrisense-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nutrisense-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nutrisense/ai-preferences/nutrisense-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nutrisense-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nutrisense/data-license/nutrisense-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nutrisense-data-license.yml
created: '2026-07-17'
description: NutriSense is a metabolic health and wellness company that pairs continuous glucose monitoring (CGM) with 1:1 registered-dietitian coaching and a mobile app. Members receive glucose biosensors, real-time and historical glucose analytics, AI-assisted pattern insights, stress-management sessions, and video consults with credentialed, glucose-certified nutritionists to build sustainable nutrition, weight-loss, and metabolic-health habits. Nutrisense runs a consumer product with a member web and mobile app experience; as of this profile it does not publish a public developer API, developer portal, or OpenAPI. It does publish a machine-readable llms.txt at nutrisense.io/llms.txt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nutrisense.png
layout: provider
modified: '2026-07-20'
name: NutriSense
nav: Providers
network: true
overview: 'NutriSense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Continuous Glucose Monitoring, and Nutrition.


  NutriSense''s developer surface includes support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.4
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
screenshot: https://apis.io/screenshots/nutrisense/nutrisense-2026-08-07T185758.png
security:
- kind: domain-security
  name: NutriSense Domain Security
  slug: nutrisense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nutrisense
tags:
- Company
- Health
- Wellness
- Continuous Glucose Monitoring
- Nutrition
- Metabolic Health
- Digital Health
- Coaching
website: https://nutrisense.io/
---
