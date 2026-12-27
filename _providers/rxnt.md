---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RXNT Agentic Access
  operation_count: 3
  slug: rxnt-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app2.rxnt.com/MasterIndexExternalAPIServices/masterindexexternalapi/v1
  baseurl_source: declared
  description: Obtain a time-limited token and signature.
  name: RXNT Authentication API
  slug: rxnt-authentication-api
- baseURL: https://app2.rxnt.com/MasterIndexExternalAPIServices/masterindexexternalapi/v1
  baseurl_source: declared
  description: Retrieve patient CCDS clinical data.
  name: RXNT Clinical Data API
  slug: rxnt-clinical-data-api
artifact_total: 8
collections:
- collection_type: open
  name: RXNT Clinical Data Authentication API
  slug: open-rxnt-authentication-api
- collection_type: open
  name: RXNT Authentication Clinical Data API
  slug: open-rxnt-clinical-data-api
common:
- group: other
  href: https://artifacts.apis.io/rxnt/capabilities/rxnt-capability-edges.yml
  title: RXNT Business Capability Map
  type: CapabilityMap
  url: capabilities/rxnt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rxnt/agentic-access/rxnt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rxnt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rxnt/security/rxnt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rxnt-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RXNT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rxnt
- group: company
  title: ''
  type: Website
  url: https://www.rxnt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/RXNT/RxNTClinicalDataAPI
- group: commercial
  href: https://artifacts.apis.io/rxnt/plans/rxnt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rxnt-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rxnt.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.rxnt.com/blog/
created: '2026-07-04'
description: RXNT is a cloud-based, integrated healthcare software company offering ONC-certified Electronic Health Records (EHR), EPCS-enabled electronic prescribing (eRx), practice management, medical billing, scheduling, and a patient portal for outpatient practices. Most of the RXNT platform is delivered as SaaS with no broadly published developer API - product integrations (labs, radiology, billing clearinghouses) are arranged privately with partners. The one documented, publicly described API is the RXNT Clinical Data API (CDAPI), an ONC-mandated interface that lets registered third-party applications retrieve a patient's Common Clinical Data Set (CCDS). Access to the CDAPI is gated - third parties must register with RXNT (support@rxnt.com) to receive credentials before calling it.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rxnt.png
layout: provider
modified: '2026-07-04'
name: RXNT
nav: Providers
network: true
overview: 'RXNT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authentication API and Clinical Data API. Tagged areas include Healthcare, Electronic Health Records, e-Prescribing, Clinical Data, and ONC Certified.


  The RXNT catalog on APIs.io includes 1 Spectral governance ruleset.


  RXNT''s developer surface includes documentation, pricing, engineering blog, and 7 more developer resources.'
plans:
- name: RXNT Plans Pricing
  plan_count: 4
  slug: rxnt-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: RXNT API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: rxnt-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rxnt/rxnt-2026-09-02T154228.png
security:
- kind: domain-security
  name: RXNT Domain Security
  slug: rxnt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rxnt
tags:
- Healthcare
- Electronic Health Records
- e-Prescribing
- Clinical Data
- ONC Certified
- CCDS
- Medical Billing
- Practice Management
website: https://www.rxnt.com/
---
