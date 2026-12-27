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
- description: eHealth's partner-facing developer API for embedding health-insurance shopping, quoting, and enrollment. Access is gated behind the eHealth developer portal (registration/login required); no public Op
  name: eHealth API
  slug: ehealth-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ehealth/security/ehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ehealth-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ehealth.com/
- group: start
  title: ''
  type: Login
  url: https://developer.ehealth.com/login
- group: operate
  title: ''
  type: Support
  url: https://developer.ehealth.com/faqs
- group: company
  title: ''
  type: Website
  url: https://www.ehealth.com/
created: '2026-07-17'
description: 'eHealth, Inc. (NASDAQ: EHTH) operates a licensed online health insurance marketplace where U.S. consumers can compare and enroll in health coverage from more than 180 insurance carriers across all 50 states and Washington, D.C. Founded in 1997, the company offers individual and family plans, Medicare products (Medicare Advantage, Medigap, and Part D prescription drug plans), small-business coverage, and Individual Coverage Health Reimbursement Arrangements (ICHRA). eHealth also provides a partner-facing developer API, documented at its gated developer portal, that lets affiliates and partners embed health-insurance shopping, quoting, and enrollment into their own applications.'
image: https://www.ehealth.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: eHealth
nav: Providers
network: true
overview: 'eHealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Healthcare, Insurance, and Medicare.


  eHealth''s developer surface includes support and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 10.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 3
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ehealth/ehealth-2026-10-11T184824.png
security:
- kind: domain-security
  name: eHealth Domain Security
  slug: ehealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ehealth
tags:
- Company
- Health Insurance
- Healthcare
- Insurance
- Medicare
- Marketplace
- Enrollment
- Insurtech
website: https://www.ehealth.com/
---
