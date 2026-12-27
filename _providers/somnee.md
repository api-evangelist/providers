---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://somneesleep.com/blogs/post.atom
- group: auth
  href: https://artifacts.apis.io/somnee/security/somnee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somnee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://somneesleep.com/
- group: company
  title: ''
  type: Blog
  url: https://somneesleep.com/blogs/post
- group: operate
  title: ''
  type: Support
  url: https://somneesleep.com/pages/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://somneesleep.com/products/smart-sleep-headband
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://somneesleep.com/pages/privacy-policy-and-terms-of-use
- group: commercial
  title: ''
  type: TermsOfService
  url: https://somneesleep.com/pages/privacy-policy-and-terms-of-use#terms
- group: commercial
  href: https://artifacts.apis.io/somnee/terms/somnee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/somnee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/somnee/privacy/somnee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/somnee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/somnee/eligibility/somnee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/somnee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/somnee/ai-preferences/somnee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/somnee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/somnee/data-license/somnee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/somnee-data-license.yml
created: '2026-07-17'
description: Somnee is a consumer sleep-technology company behind a smart sleep headband that uses personalized neurostimulation to improve sleep. Developed over roughly eight years by a team of UC Berkeley neuroscientists (co-founders include sleep scientist Dr. Matthew Walker, Dr. Robert T. Knight, Dr. Rich Ivry, and CSTO Dr. Ram Gurumoorthy, with CEO Tim Rosa, former Fitbit CMO), the wearable pairs clinical-grade EEG+ sensors with a companion app and proprietary AI to deliver a 15-minute pre-bedtime session that the company says helps users fall asleep about 50% faster and cut nighttime wake-ups by roughly a third, without medication. Somnee sells the headband, accessories, and a sleep-service membership direct to consumers, and is backed by Khosla Ventures. Somnee publishes no public API or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/somnee.png
layout: provider
modified: '2026-10-06'
name: Somnee
nav: Providers
network: true
overview: 'Somnee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep, Sleep Technology, Neurotechnology, and Neurostimulation.


  Somnee''s developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/somnee/somnee-2026-09-02T160159.png
security:
- kind: domain-security
  name: Somnee Domain Security
  slug: somnee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: somnee
tags:
- Company
- Sleep
- Sleep Technology
- Neurotechnology
- Neurostimulation
- Wearables
- Digital Health
- EEG
- Consumer Electronics
website: https://somneesleep.com/
---
