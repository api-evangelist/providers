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
- description: Health Equity thru Food Security with FHIR!
  name: NourishedRx API
  slug: nourishedrx-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/nourishedrx/hosts/nourishedrx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nourishedrx-hosts.yml
- group: other
  href: https://artifacts.apis.io/nourishedrx/vendors/nourishedrx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nourishedrx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nourishedrx.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nourishedrx.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nourishedrx.com/plans-with-quotes
- group: company
  title: ''
  type: Newsroom
  url: https://www.nourishedrx.com/media
- group: auth
  href: https://artifacts.apis.io/nourishedrx/security/nourishedrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nourishedrx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nourishedrx.com
created: '2026-12-17'
description: NourishedRx connects the worlds of food, health, and care, offering comprehensive chronic condition programs, maternal and infant programs, and flexible nutrition benefits. Their platform integrates payers, food ecosystem partners, and individuals to improve outcomes for diabetes, cardiovascular disease, obesity, and more. Through a knowledge hub, thought leadership, and impact stories, they aim to transform healthcare by leveraging food as medicine.
layout: provider
modified: '2026-12-17'
name: NourishedRx
nav: Providers
network: true
overview: 'NourishedRx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Nutrition, Chronic Conditions, Food as Medicine, and Healthcare Platform.


  NourishedRx''s developer surface includes pricing and 7 more developer resources.'
plans:
- name: NourishedRx Plans Pricing
  plan_count: 0
  slug: nourishedrx-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NourishedRx Domain Security
  slug: nourishedrx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nourishedrx
tags:
- Health
- Nutrition
- Chronic Conditions
- Food as Medicine
- Healthcare Platform
website: https://www.nourishedrx.com
---
