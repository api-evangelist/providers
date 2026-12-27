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
  href: https://artifacts.apis.io/bioniq/security/bioniq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bioniq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bioniq.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.bioniq.com/knowledge
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bioniq.com/products/pro
- group: start
  title: ''
  type: SignUp
  url: https://my.bioniq.com/pages/quiz
- group: start
  title: ''
  type: Login
  url: https://www.bioniq.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bioniq.com/legals/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.herbalife.com/en-us/footer/privacy-policy.bioniq
created: '2026-07-17'
description: Bioniq is a personalized nutrition and supplement company founded in London in 2019 that combines individual biomarker and blood-test data with a proprietary algorithm to formulate customized vitamin and mineral blends delivered as Swiss-made granules. Its consumer product line spans Bioniq GO (wellness-assessment based), Bioniq PRO (blood-test driven), and Bioniq Essential, supported by iOS and Android apps for tracking health and supplement routines. Bioniq is a portfolio company of HV Capital and now operates within Herbalife. It exposes consumer web, mobile, and partner/affiliate surfaces but publishes no public developer API, SDK, or API documentation as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bioniq.png
layout: provider
modified: '2026-07-18'
name: Bioniq
nav: Providers
network: true
overview: 'Bioniq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Health, Supplements, Personalized Nutrition, and Wellness.


  Bioniq''s developer surface includes pricing, signup flow, and 6 more developer resources.'
random_paper: 2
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
    artifact_dirs: 3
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
screenshot: https://apis.io/screenshots/bioniq/bioniq-2026-07-25T203110.png
security:
- kind: domain-security
  name: Bioniq Domain Security
  slug: bioniq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bioniq
tags:
- Company
- Consumer Health
- Supplements
- Personalized Nutrition
- Wellness
- Health Tech
- Direct to Consumer
- Mobile App
website: https://www.bioniq.com/
---
