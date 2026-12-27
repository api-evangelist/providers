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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: CEHRT-certified API (§ 170.315(g)(7)) for patient data selection, enabling authorized access to patient records within the Axxess EHR platform using FHIR standards.
  name: Axxess Patient Selection API
  slug: axxess-patient-selection-api
- description: CEHRT-certified API (§ 170.315(g)(8)) for categorical patient data retrieval, supporting structured data access by category within the Axxess certified EHR solution.
  name: Axxess Data Category Request API
  slug: axxess-data-category-request-api
- description: CEHRT-certified API (§ 170.315(g)(9)) supporting CCDS C-CDA comprehensive data requests, allowing full patient data export in compliance with federal interoperability requirements.
  name: Axxess All Data Request API
  slug: axxess-all-data-request-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/axxess/security/axxess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axxess-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/axxess/refs/heads/main/plans/axxess-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/axxess/refs/heads/main/rate-limits/axxess-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/axxess/refs/heads/main/finops/axxess-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://engage.axxess.com/api.html
- group: other
  title: ''
  type: UsagePolicy
  url: https://engage.axxess.com/AxxessAPI_UsagePolicy.html
- group: company
  title: ''
  type: Website
  url: https://www.axxess.com
- group: company
  title: ''
  type: Blog
  url: https://www.axxess.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.axxess.com/media/
- group: company
  title: ''
  type: InteroperabilityPartners
  url: https://www.axxess.com/interoperability-partners/
- group: other
  title: ''
  type: AxxessExchange
  url: https://www.axxess.com/axxess-exchange/
- group: other
  title: ''
  type: AxxessConnect
  url: https://www.axxess.com/axxess-connect/
created: '2026-06-13'
description: Home health, hospice, and private duty software with REST APIs for managing patient plans of care, visit documentation, billing, scheduling, and OASIS assessments. Axxess provides certified EHR technology with FHIR-compliant interoperability, supporting data exchange across care settings via HL7, TEFCA, FHIR, HITRUST, and HIPAA standards.
finops:
- has_sources: false
  method: generated
  name: Axxess Finops
  primary_unit: ''
  service_category: ''
  slug: axxess-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axxess.png
jsonld:
- class_count: 0
  name: Axxess Context
  property_count: 49
  slug: axxess-context
layout: provider
modified: '2026-06-13'
name: Axxess
nav: Providers
network: true
overview: 'Axxess is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Home Care, Hospice, Private Duty, Electronic Health Records, and Healthcare.


  The Axxess catalog on APIs.io includes 1 JSON-LD context.


  Axxess'' developer surface includes documentation, engineering blog, product news, and 9 more developer resources.'
plans:
- name: Axxess Plans Pricing
  plan_count: 3
  slug: axxess-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Axxess Rate Limits
  slug: axxess-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axxess/axxess-2026-06-20T172828.png
security:
- kind: domain-security
  name: Axxess Domain Security
  slug: axxess-domain-security
  summary_line: TLSv1.2 · DMARC
slug: axxess
tags:
- Home Care
- Hospice
- Private Duty
- Electronic Health Records
- Healthcare
- FHIR
- OASIS
- Billing
- Scheduling
- Visit Documentation
website: https://www.axxess.com
---
