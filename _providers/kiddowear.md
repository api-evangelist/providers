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
  href: https://artifacts.apis.io/kiddowear/security/kiddowear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiddowear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kiddo.health/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kiddo.health/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kiddo.health/terms
- group: operate
  title: ''
  type: Support
  url: https://kiddo.health/faq
- group: commercial
  href: https://artifacts.apis.io/kiddowear/terms/kiddowear-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kiddowear-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kiddowear/privacy/kiddowear-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kiddowear-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kiddowear/eligibility/kiddowear-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kiddowear-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kiddowear/ai-preferences/kiddowear-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kiddowear-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kiddowear/data-license/kiddowear-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kiddowear-data-license.yml
created: '2026-07-17'
description: KiddoWear (now operating as Kiddo Health) is a pediatric healthcare technology company that offers a connected care platform for capturing and sharing health data for children with physical and behavioral health challenges. The platform combines biometric tracking of 12+ biomarkers (respiration, heart rate, stress scores, and sleep), family journaling of behavior and health status between visits, educational family resources, care navigation that integrates with medical records and clinical workflows, and a provider dashboard that surfaces insights and real-time health trends. Kiddo Health serves behavioral health conditions such as ADHD and autism spectrum disorder and metabolic conditions such as childhood obesity and diabetes, bridging gaps between families, providers, and care teams across health plans, health systems, and employers. A Techstars-backed portfolio company added to the API Evangelist network. As of this profile the company publishes no public developer API,
  documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kiddowear.png
layout: provider
modified: '2026-07-19'
name: KiddoWear
nav: Providers
network: true
overview: 'KiddoWear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Pediatrics, and Behavioral Health.


  KiddoWear''s developer surface includes support and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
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
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/kiddowear/kiddowear-2026-08-07T171212.png
security:
- kind: domain-security
  name: KiddoWear Domain Security
  slug: kiddowear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kiddowear
tags:
- Company
- Health
- Healthcare
- Pediatrics
- Behavioral Health
- Digital Health
- Connected Care
- Remote Patient Monitoring
- Pediatric
- Wearables
- Data
website: https://kiddo.health/
---
