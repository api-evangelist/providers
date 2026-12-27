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
- group: agent
  href: https://artifacts.apis.io/cae-inc/well-known/cae-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cae-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/cae-inc/hosts/cae-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cae-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/cae-inc/vendors/cae-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cae-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cae.com/terms-of-use-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cae.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.cae.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.cae.com/
- group: auth
  href: https://artifacts.apis.io/cae-inc/security/cae-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cae-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cae.com
- group: commercial
  href: https://artifacts.apis.io/cae-inc/terms/cae-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cae-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cae-inc/privacy/cae-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cae-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cae-inc/eligibility/cae-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cae-inc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cae-inc/data-license/cae-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cae-inc-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.cae.com/mcp
  - status: 200
    url: http://www.cae.com
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: CAE Inc. is a global leader in simulation and training solutions for civil aviation, defense, and healthcare. The company provides advanced modeling, virtual reality, and data analytics platforms that enable organizations to train personnel, design aircraft, and improve operational efficiency. With a focus on immersive technologies and real‑time data integration, CAE serves customers worldwide across aerospace, defense, and health sectors, delivering comprehensive training ecosystems and digital services.
layout: provider
modified: '2026-10-23'
name: CAE Inc.
nav: Providers
network: true
overview: 'CAE Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Defense, Healthcare, and Simulation.


  CAE Inc.''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cae-inc/cae-inc-2026-11-03T122930.png
security:
- kind: domain-security
  name: CAE Inc. Domain Security
  slug: cae-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cae-inc
tags:
- Company
- Aviation
- Defense
- Healthcare
- Simulation
- Training
website: https://www.cae.com
---
