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
  href: https://artifacts.apis.io/cerebral/security/cerebral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerebral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cerebral.com
- group: commercial
  title: ''
  type: Pricing
  url: https://cerebral.com/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cerebral.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cerebral.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://cerebral.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://cerebral.com/blog
- group: company
  title: ''
  type: Careers
  url: https://cerebral.com/careers
- group: auth
  href: https://artifacts.apis.io/cerebral/security/cerebral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerebral-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cerebral/terms/cerebral-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cerebral-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cerebral/privacy/cerebral-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cerebral-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cerebral/eligibility/cerebral-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cerebral-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cerebral/ai-preferences/cerebral-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cerebral-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cerebral/data-license/cerebral-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cerebral-data-license.yml
created: '2026-07-17'
description: Cerebral is an American telehealth company providing online mental health and wellness care, including therapy, counseling, psychiatric evaluations, and medication management delivered through its website and mobile app on a subscription basis. Founded in 2020 by Kyle Robertson and Ho Anh, the company treats conditions such as depression, anxiety, insomnia, ADHD, and substance use disorder. Cerebral is backed by SoftBank Vision Fund 2, which led a $300M Series C in December 2021 valuing the company at roughly $4.8B. Cerebral is a direct-to-consumer product and does not publish a public developer API or programmatic surface; this API Evangelist profile tracks its public company and website properties.
image: https://cerebral.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Cerebral
nav: Providers
network: true
overview: 'Cerebral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Health, Mental Health, and Telehealth.


  Cerebral''s developer surface includes pricing, support, engineering blog, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/cerebral/cerebral-2026-07-25T204943.png
security:
- kind: domain-security
  name: Cerebral Domain Security
  slug: cerebral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cerebral
tags:
- Company
- Consumer
- Health
- Mental Health
- Telehealth
- Healthcare
- Wellness
website: https://cerebral.com
---
