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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.workwelltech.com
  baseurl_source: declared
  description: Raw punch records across a date range
  name: Workwell Technologies Punch Reports API
  slug: workwell-technologies-punch-reports-api
- baseURL: https://api.workwelltech.com
  baseurl_source: declared
  description: Per-user, per-pay-period timecards
  name: Workwell Technologies Timecards API
  slug: workwell-technologies-timecards-api
- baseURL: https://api.workwelltech.com
  baseurl_source: declared
  description: User records for the uAttend account
  name: Workwell Technologies Users API
  slug: workwell-technologies-users-api
artifact_total: 8
collections:
- collection_type: open
  name: WorkWell Technologies API (uAttend) Punch Reports API
  slug: open-workwell-technologies-punch-reports-api
- collection_type: open
  name: WorkWell Technologies API (uAttend) Punch Reports Timecards API
  slug: open-workwell-technologies-timecards-api
- collection_type: open
  name: WorkWell Technologies API (uAttend) Punch Reports Users API
  slug: open-workwell-technologies-users-api
common:
- group: auth
  href: https://artifacts.apis.io/workwell-technologies/security/workwell-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workwell-technologies-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/workwell-technologies/mcp/workwell-technologies-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/workwell-technologies-mcp.yml
- group: other
  href: https://artifacts.apis.io/workwell-technologies/overlays/workwell-technologies-uattend-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workwell-technologies-uattend-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://workwelltech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://uattend.zendesk.com/hc/en-us/articles/48783008798875-uAttend-API
- group: docs
  title: ''
  type: APIReference
  url: https://uattend.zendesk.com/hc/en-us/articles/48783008798875-uAttend-API
- group: operate
  title: ''
  type: Support
  url: https://uattend.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://uattend.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uattend.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://v2.trackmytime.com/login/login.aspx
- group: other
  href: https://artifacts.apis.io/workwell-technologies/privacy/workwell-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workwell-technologies-privacy-policy.yml
created: '2026-07-17'
description: Workwell Technologies, Inc. is a Carlsbad, California workforce management company backed by Battery Ventures, best known for its uAttend cloud-connected time and attendance platform and uPunch punch clocks. uAttend pairs biometric time clocks (fingerprint, facial recognition, RFID, voice control) with cloud software for time tracking, scheduling, overtime alerts, and optional payroll processing for small businesses. The WorkWell Technologies API exposes employee, timecard, and punch data from uAttend accounts over HTTPS with API-key authentication, supporting payroll and HRIS integrations.
image: https://uattend.com/wp-content/uploads/2019/07/uAttendLogo-01.svg
layout: provider
modified: '2026-07-21'
name: Workwell Technologies
nav: Providers
network: true
overview: 'Workwell Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Punch Reports API, Timecards API, and Users API. Tagged areas include Company, Workforce Management, Time Tracking, Attendance, and Payroll.


  The Workwell Technologies catalog on APIs.io includes 1 Spectral governance ruleset.


  Workwell Technologies'' developer surface includes documentation, API reference, support, engineering blog, and 7 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Workwell Technologies API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: workwell-technologies-rules
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.39
      facet: regulatory
      mean: 18.8
      score: 2.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 16.3
    developer_ergonomics: 22.1
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance:
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workwell-technologies/workwell-technologies-2026-09-02T170954.png
security:
- kind: domain-security
  name: Workwell Technologies Domain Security
  slug: workwell-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workwell-technologies
tags:
- Company
- Workforce Management
- Time Tracking
- Attendance
- Payroll
- Human Resources
- Time Clocks
- Biometrics
- Scheduling
website: https://workwelltech.com/
---
