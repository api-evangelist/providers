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
- group: company
  title: ''
  type: Website
  url: https://www.medthread.health/
- group: company
  title: ''
  type: About
  url: https://www.medthread.health/about
- group: operate
  title: ''
  type: Support
  url: https://www.medthread.health/contact
- group: start
  title: ''
  type: Login
  url: https://provider.medthread.net/login
- group: design
  href: https://artifacts.apis.io/medthread/conformance/medthread-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medthread-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.medthread.health/providers
- group: auth
  href: https://artifacts.apis.io/medthread/security/medthread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medthread-domain-security.yml
- group: other
  href: https://artifacts.apis.io/medthread/compliance/medthread-compliance.yml
  title: ''
  type: Attestations
  url: compliance/medthread-compliance.yml
created: '2026-07-17'
description: MedThread is an AI-powered Health Information Management (HIM) platform built specifically for long-term and post-acute care facilities — skilled nursing facilities (SNFs), nursing homes, assisted living facilities (ALFs), and rehabilitation centers. The platform digitizes paper records with AI-powered scanning, runs continuous automated audits for documentation completeness and regulatory compliance, monitors CMS quality metrics (rehospitalization, pressure ulcers, antipsychotic use), and provides a compliance dashboard, provider portal, and patient-facing Personal Health Record (PHR). MedThread advertises FHIR compatibility and pre-built EHR integrations (Epic, Cerner, Allscripts, eClinicalWorks, NextGen, Meditech, athenahealth, Greenway, Practice Fusion) via a secure API. Techstars-backed and based in Miami, FL. No public developer portal, API reference, or OpenAPI specification is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medthread.png
layout: provider
modified: '2026-07-20'
name: MedThread
nav: Providers
network: true
overview: 'MedThread is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Information Management, Long-Term Care, and Post-Acute Care.


  MedThread''s developer surface includes support and 7 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medthread/medthread-2026-08-07T172407.png
security:
- kind: domain-security
  name: MedThread Domain Security
  slug: medthread-domain-security
  summary_line: TLSv1.3 · HSTS
slug: medthread
tags:
- Company
- Healthcare
- Health Information Management
- Long-Term Care
- Post-Acute Care
- Skilled Nursing
- FHIR
- EHR Integration
- Compliance
- Patient Records
- Artificial Intelligence
website: https://www.medthread.health/
---
