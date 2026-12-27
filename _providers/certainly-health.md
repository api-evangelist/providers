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
api_count: 1
apis:
- description: Public API documentation is hosted at CertainlyGlow, but no machine‑readable contract was found.
  name: Certainly Health API
  slug: certainly-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/certainly-health/hosts/certainly-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/certainly-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/certainly-health/vendors/certainly-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/certainly-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://certainlyhealth.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://certainlyhealth.com/privacy
- group: start
  title: ''
  type: Login
  url: https://certainlyglow.com/login/
- group: company
  title: ''
  type: Blog
  url: https://certainlyhealth.com/blog
- group: auth
  href: https://artifacts.apis.io/certainly-health/security/certainly-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certainly-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://certainlyhealth.com
coverage:
  checked: '2026-12-14'
  detail: Public documentation is at https://certainlyglow.com/ but no OpenAPI, AsyncAPI, GraphQL, or other contract could be retrieved.
  evidence:
  - status: 200
    url: https://certainlyglow.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Certainly Health provides an aesthetics and wellness concierge platform that offers price transparency, personalized care recommendations, and seamless access to trusted providers for medical and cosmetic treatments. The service helps users look good, feel great, and save money by delivering customized appearance and wellness insights, booking assistance, and cost comparisons across providers. It targets health and beauty consumers seeking informed decisions about procedures and products, leveraging data-driven tools to simplify the journey from discovery to treatment.
layout: provider
modified: '2026-12-13'
name: Certainly Health
nav: Providers
network: true
overview: 'Certainly Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cosmetic Procedures, Medical Aesthetics, Skincare, Personal Coaching, and Telehealth.


  Certainly Health''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Certainly Health Domain Security
  slug: certainly-health-domain-security
  summary_line: TLSv1.2 · DMARC
slug: certainly-health
tags:
- Cosmetic Procedures
- Medical Aesthetics
- Skincare
- Personal Coaching
- Telehealth
website: https://certainlyhealth.com
---
