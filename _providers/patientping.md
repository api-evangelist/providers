---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://patientping.com'', ''status'': 301, ''note'': ''declared website redirects to https://bamboohealth.com/ — a different registrable domain (patientping.com -> bamboohealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/patientping/security/patientping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patientping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patientping.com
- group: start
  title: ''
  type: Login
  url: https://my.patientping.com/
created: '2026-07-17'
description: PatientPing is a real-time care-coordination network that delivers e-notifications ("Pings") and ADT-based admission, discharge, and transfer alerts across hospitals, post-acute facilities, health plans, pharmacies, and community providers. Its Route solution helps hospitals meet the CMS Interoperability and Patient Access Rule e-notifications Condition of Participation. PatientPing was acquired by Appriss Health in 2021 and rebranded as Bamboo Health; patientping.com now redirects to bamboohealth.com. No public developer portal or API documentation is published — clinical integration is handled privately via HL7/ADT data feeds embedded in provider workflow.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/patientping.png
layout: provider
modified: '2026-07-20'
name: PatientPing
nav: Providers
network: true
overview: PatientPing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bio Healthcare, Care Coordination, Health IT, and Interoperability.
random_paper: 27
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.4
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
screenshot: https://apis.io/screenshots/patientping/patientping-2026-08-07T191554.png
security:
- kind: domain-security
  name: PatientPing Domain Security
  slug: patientping-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: patientping
tags:
- Company
- Bio Healthcare
- Care Coordination
- Health IT
- Interoperability
- Notification
- HL7 ADT
website: https://patientping.com
---
