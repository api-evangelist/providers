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
  href: https://artifacts.apis.io/ilik/security/ilik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ilik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ilikhealth.com
- group: company
  title: ''
  type: Blog
  url: https://ilikhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://ilikhealth.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ilikhealth.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://ilikhealth.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://ilikhealth.com/login
- group: other
  href: https://artifacts.apis.io/ilik/privacy/ilik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ilik-privacy-policy.yml
created: '2026-07-17'
description: Ilik (ilikhealth.com) is a direct-to-consumer telehealth company offering personalised prescription skincare designed and approved by dermatologists. Customers complete an online dermatology consultation, receive a custom AM/PM routine built from medical-grade, clinically proven ingredients, and have their prescription medication shipped free to their door — consulting with a dermatologist on their own time without the wait of an in-clinic appointment. The service is organised around skin concerns such as acne, anti-ageing, hyperpigmentation, and rosacea. Ilik is a consumer health / e-commerce brand and does not currently publish a public developer API, SDK, or documentation surface. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment and monitoring.
image: https://ilikhealth.com/favicon-32x32.png
layout: provider
modified: '2026-07-19'
name: ilik
nav: Providers
network: true
overview: 'ilik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Telehealth, Digital Health, and Skincare.


  ilik''s developer surface includes engineering blog, support, signup flow, and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 12.1
      score: 3.0
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ilik/ilik-2026-07-25T222108.png
security:
- kind: domain-security
  name: ilik Domain Security
  slug: ilik-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ilik
tags:
- Company
- Health
- Telehealth
- Digital Health
- Skincare
- Dermatology
- Prescription
- Consumer Health
- E-Commerce
website: https://ilikhealth.com
---
