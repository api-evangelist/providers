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
  href: https://artifacts.apis.io/rxdiet/well-known/rxdiet-careers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rxdiet-careers-security.txt
- group: agent
  href: https://artifacts.apis.io/rxdiet/well-known/rxdiet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rxdiet-well-known.yml
- group: other
  href: https://artifacts.apis.io/rxdiet/hosts/rxdiet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rxdiet-hosts.yml
- group: other
  href: https://artifacts.apis.io/rxdiet/vendors/rxdiet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rxdiet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rxdiet/security/rxdiet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rxdiet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rxdiet.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rxdiet.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rxdiet.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rxdiet.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rx-diet/
created: '2026-12-18'
description: RxDiet reimagines food as medicine, partnering with health plans and at‑risk organizations to deliver medically tailored fresh‑ingredient meals and personalized dietary guidance. Their platform uses AI‑driven recommendations to improve adherence, manage chronic disease, and combat food insecurity among vulnerable populations, aiming to enhance treatment outcomes and reduce healthcare costs.
image: https://cdn.prod.website-files.com/65e6afb7011dd8800b63c2de/65fe625661e9120bf528c2e3_og-img.jpg
layout: provider
modified: '2026-12-18'
name: RxDiet
nav: Providers
network: true
overview: 'RxDiet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Plans, Food as Medicine, Medical Nutrition, Chronic Disease Management, and Patient Engagement.


  RxDiet''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 10.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RxDiet Domain Security
  slug: rxdiet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rxdiet
tags:
- Health Plans
- Food as Medicine
- Medical Nutrition
- Chronic Disease Management
- Patient Engagement
website: https://www.rxdiet.com/
---
