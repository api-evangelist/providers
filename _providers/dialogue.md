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
  url: https://www.dialogue.co/en/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/dialogue/security/dialogue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialogue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dialogue.co/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dialogue.co/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.dialogue.co/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dialogue.co/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dialogue.co/en/terms
- group: operate
  title: ''
  type: Support
  url: https://help.dialogue.co/hc/en-ca
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dialogue.co/
- group: start
  title: ''
  type: Login
  url: https://app.dialogue.co/?lng=en
- group: commercial
  href: https://artifacts.apis.io/dialogue/terms/dialogue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dialogue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dialogue/privacy/dialogue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dialogue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dialogue/eligibility/dialogue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dialogue-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dialogue/data-license/dialogue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dialogue-data-license.yml
created: '2026-07-17'
description: Dialogue is a leading Canadian virtual healthcare and employee wellness provider operating an Integrated Health Platform that delivers primary care, mental health support, Employee Assistance Programs (EAP), and wellness programming to members through a single mobile and web application available 24/7/365. The company serves more than 52,000 Canadian organizations — including Sun Life, National Bank of Canada, Via Rail, Lightspeed, and Samsung — connecting employees and their families with multidisciplinary care teams of nurses, physicians, and mental health specialists. Dialogue is a consumer-facing digital health application; it does not currently publish a public developer API or OpenAPI surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dialogue.png
layout: provider
modified: '2026-10-06'
name: Dialogue
nav: Providers
network: true
overview: 'Dialogue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Virtual Care, and Mental Health.


  Dialogue''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 17.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.5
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
screenshot: https://apis.io/screenshots/dialogue/dialogue-2026-07-25T211910.png
security:
- kind: domain-security
  name: Dialogue Domain Security
  slug: dialogue-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dialogue
tags:
- Company
- Healthcare
- Telehealth
- Virtual Care
- Mental Health
- Employee Assistance Program
- Wellness
- Consumer
- Canada
website: https://www.dialogue.co/en
---
