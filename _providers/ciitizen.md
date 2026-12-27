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
  type: Blog
  url: https://www.citizen.health/press
- group: auth
  href: https://artifacts.apis.io/ciitizen/security/ciitizen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciitizen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.citizen.health/
created: '2026-07-17'
description: Ciitizen is a digital health company that helps patients collect, organize, and control their own medical records. Founded by Anil Sethi and backed by a16z, Ciitizen built patient-directed tools for aggregating records across providers under HIPAA right-of-access, originally with a focus on cancer patients. The team and technology now operate as Citizen Health (citizen.health), which turns a patient's medical records into instant answers through an AI Advocate built for rare disease patients and caregivers and used by 100+ patient advocacy groups. Ciitizen exposes no public developer API, developer portal, or machine-readable API artifacts at this time; this profile captures the company identity and its live web presence.
image: https://cdn.prod.website-files.com/6658cacd8ca3f5b6f07af2d5/699d46365751cf062e71736e_Open%20Graph%20with%20Phone%20and%20Recording.png
layout: provider
modified: '2026-10-06'
name: Ciitizen
nav: Providers
network: true
overview: 'Ciitizen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Records, Patient Data, and Rare Disease.


  Ciitizen''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.84
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ciitizen/ciitizen-2026-07-25T205354.png
security:
- kind: domain-security
  name: Ciitizen Domain Security
  slug: ciitizen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ciitizen
tags:
- Company
- Healthcare
- Health Records
- Patient Data
- Rare Disease
- Digital Health
- Interoperability
- Artificial Intelligence
website: https://www.citizen.health/
---
