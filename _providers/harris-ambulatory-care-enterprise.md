---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Pulse §170.315(g)(10) ONC Certified FHIR API enables third-party application developers to register, authenticate, and integrate with providers using Harris Pulse EHR software. The documentation d
  name: Pulse FHIR API
  slug: pulse-fhir-api
- description: Amazing Charts is an EHR product within Harris Ambulatory Care Enterprise that exposes a §170.315(g)(10) ONC Certified FHIR API for third-party application developers.
  name: Amazing Charts API
  slug: amazing-charts-api
- description: CareTracker is a Harris Ambulatory Care Enterprise EHR product that provides a §170.315(g)(10) ONC Certified FHIR API for third-party developers.
  name: CareTracker API
  slug: caretracker-api
- description: Picasso is an ambulatory practice management product within Harris Ambulatory Care Enterprise that provides API documentation for third-party integrators.
  name: Picasso API
  slug: picasso-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/harris-ambulatory-care-enterprise/plans/harris-ambulatory-care-enterprise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harris-ambulatory-care-enterprise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/harris-ambulatory-care-enterprise/rate-limits/harris-ambulatory-care-enterprise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harris-ambulatory-care-enterprise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harris-ambulatory-care-enterprise/finops/harris-ambulatory-care-enterprise-finops.yml
  title: ''
  type: FinOps
  url: finops/harris-ambulatory-care-enterprise-finops.yml
- group: auth
  href: https://artifacts.apis.io/harris-ambulatory-care-enterprise/security/harris-ambulatory-care-enterprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harris-ambulatory-care-enterprise-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/harrisambulatorygroup
- group: company
  title: ''
  type: Website
  url: https://harrisambulatory.com
- group: docs
  title: ''
  type: Pulse Documentation
  url: https://harrisambulatory.com/pulse-api-documentation/
- group: docs
  title: ''
  type: Amazing Charts Documentation
  url: https://harrisambulatory.com/ac-api-documentation/
- group: docs
  title: ''
  type: CareTracker Documentation
  url: https://harrisambulatory.com/caretracker-api-documentation/
- group: docs
  title: ''
  type: Picasso Documentation
  url: https://harrisambulatory.com/picasso-api-documentation/
- group: other
  title: ''
  type: Parent Company
  url: https://www.harriscomputer.com
created: '2025-02-24'
description: Harris Ambulatory Care Enterprise (part of Harris Healthcare, a Harris Computer company) provides ambulatory healthcare software solutions including the Pulse electronic health record system. The platform supports a §170.315(g)(10) ONC certified FHIR API for third-party application developers to access patient data, provider information, and clinical resources. Pulse is deployed on-premises, so each provider hosts a separate API instance with its own base URL. Third-party developers must obtain an ONC 2015 Edition Certified API License and register with each provider organization.
finops:
- has_sources: false
  method: generated
  name: Harris Ambulatory Care Enterprise Finops
  primary_unit: request
  service_category: API
  slug: harris-ambulatory-care-enterprise-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/harris-ambulatory-care-enterprise.png
layout: provider
modified: '2026-04-28'
name: Harris Ambulatory Care Enterprise
nav: Providers
network: true
overview: Harris Ambulatory Care Enterprise is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ambulatory Care, Electronic Health Records, FHIR, Health IT, and Healthcare.
plans:
- name: Harris Ambulatory Care Enterprise Plans Pricing
  plan_count: 3
  slug: harris-ambulatory-care-enterprise-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Harris Ambulatory Care Enterprise Rate Limits
  slug: harris-ambulatory-care-enterprise-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 78.6
    operational_transparency: 7.1
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harris-ambulatory-care-enterprise/harris-ambulatory-care-enterprise-2026-06-20T182518.png
security:
- kind: domain-security
  name: Harris Ambulatory Care Enterprise Domain Security
  slug: harris-ambulatory-care-enterprise-domain-security
  summary_line: TLSv1.3 · DMARC
slug: harris-ambulatory-care-enterprise
tags:
- Ambulatory Care
- Electronic Health Records
- FHIR
- Health IT
- Healthcare
- ONC Certified
- Pulse
website: https://harrisambulatory.com
---
