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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://rette.ai
- group: company
  title: ''
  type: Blog
  url: https://rette.ai/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drive.google.com/file/d/1tbvvIXZQyvuSfV-gGJhMR-c7v3RQJwn8/view?usp=sharing
- group: auth
  href: https://artifacts.apis.io/rette/security/rette-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rette-domain-security.yml
- group: other
  href: https://artifacts.apis.io/rette/privacy/rette-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rette-privacy-policy.yml
created: '2026-07-17'
description: Rette AI is a revenue cycle management (RCM) platform for small specialty medical practices, with an initial focus on orthopedic and other specialty clinics. It uses AI to convert clinical notes into structured, specialty-specific ICD-10 and CPT claim data, run payer-specific claims validation and eligibility checks, and manage denial appeals by analyzing root causes and generating payer-specific appeal letters. Rette integrates read-only with existing EHRs such as Athena, Epic, and eClinicalWorks without requiring data migration or workflow changes, and is HIPAA-compliant with Business Associate Agreements. Backed by 500 Global and a participant in StartX and Mayo Clinic Platform Accelerate. No public developer API is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rette.png
layout: provider
modified: '2026-07-20'
name: Rette
nav: Providers
network: true
overview: 'Rette is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Medical Billing, and Health Tech.


  Rette''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rette/rette-2026-09-02T153642.png
security:
- kind: domain-security
  name: Rette Domain Security
  slug: rette-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rette
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Medical Billing
- Health Tech
- Artificial Intelligence
- Claims
- Orthopedics
website: https://rette.ai
---
