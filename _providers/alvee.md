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
  href: https://artifacts.apis.io/alvee/security/alvee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alvee-domain-security.yml
- group: design
  href: https://artifacts.apis.io/alvee/conformance/alvee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alvee-conformance.yml
- group: auth
  href: https://artifacts.apis.io/alvee/conformance/alvee-conformance.yml
  title: ''
  type: Compliance
  url: conformance/alvee-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.alvee.io/
- group: company
  title: ''
  type: About
  url: https://www.alvee.io/about-us
created: '2026-07-17'
description: Alvee Health is an AI-powered care navigation platform for social determinants of health (SDOH) and whole-person care coordination. It surfaces unmet social and clinical needs from documentation, auto-codes Z-codes, automates patient outreach and benefits enrollment through an autonomous care navigator, generates compliant billing documentation, and tracks outcomes so providers can capture reimbursement for CHI, PIN, CCM, PCM, and G0136 care-coordination codes. The platform is HIPAA compliant and SMART on FHIR certified, integrating with EHRs to embed social drivers of health into clinical workflows. Alvee is a Techstars Iowa (2022) portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alvee.png
layout: provider
modified: '2026-07-17'
name: Alvee Health
nav: Providers
network: true
overview: Alvee Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, SDOH, Social Determinants of Health, and Care Coordination.
random_paper: 5
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.7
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alvee/alvee-2026-07-25T195850.png
security:
- kind: domain-security
  name: Alvee Health Domain Security
  slug: alvee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alvee
tags:
- Company
- Healthcare
- SDOH
- Social Determinants of Health
- Care Coordination
- Care Navigation
- Health Equity
- Artificial Intelligence
- FHIR
- HIPAA
website: https://www.alvee.io/
---
