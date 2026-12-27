---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 2
apis:
- description: Partner-gated API that lets authorized integrators programmatically read vehicle information and update list price for inventory in the vAuto ecosystem. Listed as vAuto Inventory API 1.x on the Cox Au
  name: vAuto Inventory API
  provenance: modeled
  slug: vauto-inventory-api
- description: Partner-gated API that lets authorized integrators programmatically create and access vehicle appraisals in the vAuto ecosystem, powering trade-in and used-vehicle valuation workflows. Listed as vAuto
  name: vAuto Appraisal API
  provenance: modeled
  slug: vauto-appraisal-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/vauto/security/vauto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vauto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vauto/security/vauto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vauto-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vauto
- group: company
  title: ''
  type: Website
  url: https://www.vauto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.coxautoinc.com/marketingcontent/exploreproducts
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.coxautoinc.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://coxautoapi.statuspage.io/
- group: commercial
  href: https://artifacts.apis.io/vauto/plans/vauto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vauto-plans-pricing.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://www.coxautoinc.com/brands/vauto/
created: '2026-07-10'
description: vAuto is a Cox Automotive brand providing new and used vehicle inventory management, appraisal, pricing, and merchandising software for automotive dealers (ProfitTime GPS, Provision, Conquest, Stockwave). vAuto exposes partner-gated APIs through the Cox Automotive Integration Platform (developer.coxautoinc.com) - notably the vAuto Inventory API and the vAuto Appraisal API - that let authorized integrators programmatically read vehicle inventory, update list price, and create and access appraisals in the vAuto ecosystem. Access is not open self-service; integrators must be approved partners, authenticate via Cox Automotive Bridge ID / OAuth with an issued API key, and endpoint-level reference documentation is behind the partner developer portal login. Per-path endpoints below are modeled from the published product summaries, not copied from public reference docs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vauto.png
layout: provider
modified: '2026-07-10'
name: vAuto
nav: Providers
network: true
overview: 'vAuto is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealership, Inventory, Appraisal, and Vehicle Pricing.


  vAuto''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: vAuto Plans Pricing
  plan_count: 2
  slug: vauto-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vauto/vauto-2026-09-02T165615.png
security:
- kind: domain-security
  name: vAuto Domain Security
  slug: vauto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: vAuto Vulnerability Disclosure
  slug: vauto-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vauto
tags:
- Automotive
- Dealership
- Inventory
- Appraisal
- Vehicle Pricing
- Cox Automotive
- Partner API
website: https://www.vauto.com/
---
