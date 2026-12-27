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
- group: other
  href: https://artifacts.apis.io/myfeel-co/hosts/myfeel-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/myfeel-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/myfeel-co/vendors/myfeel-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/myfeel-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feeltherapeutics.com/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://www.feeltherapeutics.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.feeltherapeutics.com/blog
- group: auth
  href: https://artifacts.apis.io/myfeel-co/security/myfeel-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myfeel-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.feeltherapeutics.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.myfeel.co/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Feel Therapeutics provides an AI‑enabled digital precision medicine platform that continuously collects physiological, digital and clinical data from wearables, health apps and mobile devices. The platform generates objective biomarkers for mood, stress, sleep and cognition and integrates them into personalized digital therapeutic, patient support and remote monitoring programs for mental health. Its solutions are offered to clinicians, life‑science researchers, contract research organizations, employers and health‑plan insurers.
image: https://cdn.prod.website-files.com/62750c88c7a91d8c3fe34046/63da82fcf48ebc384531cb4d_Decoding%20mental%20health_%20feel%20therapeutics.png
layout: provider
modified: '2026-12-22'
name: Feel Therapeutics
nav: Providers
network: true
overview: 'Feel Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Therapeutics, Mental Health Monitoring, Precision Medicine, Wearable Data, and Clinical Trials.


  Feel Therapeutics'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.2
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Feel Therapeutics Domain Security
  slug: myfeel-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myfeel-co
tags:
- Digital Therapeutics
- Mental Health Monitoring
- Precision Medicine
- Wearable Data
- Clinical Trials
- Health Plans
- Employers
- CROs
website: https://www.feeltherapeutics.com/
---
