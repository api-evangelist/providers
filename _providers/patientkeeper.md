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
- description: APIs for scheduling, referral management, and patient data exchange as described on the Commure platform.
  name: Commure API
  slug: commure-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/patientkeeper/hosts/patientkeeper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patientkeeper-hosts.yml
- group: auth
  href: https://artifacts.apis.io/patientkeeper/security/patientkeeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patientkeeper-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: The Commure website provides no public OpenAPI or other machine‑readable API contract.
  evidence:
  - status: 404
    url: https://www.commure.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: PatientKeeper provides a cloud‑based platform that enables healthcare providers to coordinate patient care, manage referrals, and integrate clinical workflows. The solution, now part of Commure, focuses on improving patient engagement, streamlining communication between clinicians, and supporting AI‑driven insights across the care continuum. It offers APIs for scheduling, referral management, and patient data exchange, helping organizations deliver more efficient and connected care experiences.
layout: provider
modified: '2026-11-30'
name: PatientKeeper
nav: Providers
network: true
overview: PatientKeeper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Care, Referral Management, and Cloud Platform.
random_paper: 33
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.09
  coverage:
    artifact_dirs: 4
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PatientKeeper Domain Security
  slug: patientkeeper-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: patientkeeper
tags:
- Company
- Healthcare
- Patient Care
- Referral Management
- Cloud Platform
---
