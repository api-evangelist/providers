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
  href: https://artifacts.apis.io/halo-health/security/halo-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halo-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://halomentalhealth.com
- group: company
  title: ''
  type: About
  url: https://halomentalhealth.com/about
- group: company
  title: ''
  type: Blog
  url: https://halomentalhealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://halomentalhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://halomentalhealth.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:hello@halomentalhealth.com
created: '2026-07-17'
description: Halo Mental Health (Halo Health) operates same-day mental health urgent care clinics, offering immediate psychiatric assessments, medication management, crisis intervention, individual and group therapy, and teletherapy for adults and children ages eight and older. Founded by Paul Manley with medical director Dr. Vahid Osman, the Joint Commission-accredited provider runs clinics in Central Las Vegas and Summerlin, accepts commercial insurance and Medicaid, and is building the largest network of urgent cares dedicated to same-day mental health services. Backed by 8vc. Halo Health publishes no public API or developer platform; this profile captures its identity, web presence, and domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/halo-health.png
layout: provider
modified: '2026-07-19'
name: Halo Health
nav: Providers
network: true
overview: 'Halo Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Healthcare, Urgent Care, and Psychiatry.


  Halo Health''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/halo-health/halo-health-2026-07-25T220546.png
security:
- kind: domain-security
  name: Halo Health Domain Security
  slug: halo-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: halo-health
tags:
- Company
- Mental Health
- Healthcare
- Urgent Care
- Psychiatry
- Telehealth
- Behavioral Health
website: https://halomentalhealth.com
---
