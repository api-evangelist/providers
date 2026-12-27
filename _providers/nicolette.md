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
  href: https://artifacts.apis.io/nicolette/security/nicolette-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nicolette-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nicolette.com/
- group: company
  title: ''
  type: Blog
  url: https://nicolette.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nicolette.com/home/privacy-notice-and-policy/
- group: other
  href: https://artifacts.apis.io/nicolette/privacy/nicolette-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nicolette-privacy-policy.yml
created: '2026-07-17'
description: 'Nicolette, Inc. is a digital health company that empowers patients and families fighting acute health battles by democratizing electronic health record (EHR) data, curated education, and participation tools. Its flagship product, NicoBoard, is a hospital-provided bedside platform for parents of babies in the neonatal intensive care unit (NICU): it visualizes a baby''s plan of care and clinical data, surfaces curated research and education, provides a care-team directory, and offers engagement, insights, and diary tools so parents can partner competently and confidently in their child''s care. NicoBoard ships as iOS and Android apps distributed to families by hospitals. Founded in 2016 and backed by Techstars among others, Nicolette exposes no public developer API, documentation, or SDKs at this time.'
image: https://nicolette.com/wp-content/uploads/2020/09/nicolette-transparent-logo.png
layout: provider
modified: '2026-07-20'
name: Nicolette
nav: Providers
network: true
overview: 'Nicolette is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, NICU, and Patient Engagement.


  Nicolette''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.61
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nicolette/nicolette-2026-08-07T185252.png
security:
- kind: domain-security
  name: Nicolette Domain Security
  slug: nicolette-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nicolette
tags:
- Company
- Digital Health
- Healthcare
- NICU
- Patient Engagement
- Electronic Health Records
- Mobile App
website: https://nicolette.com/
---
