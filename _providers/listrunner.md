---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://listrunnerapp.com/'', ''status'': 307, ''note'': ''declared website redirects to https://www.commure.com/ — a different registrable domain (listrunnerapp.com -> commure.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://listrunnerapp.com/
- group: auth
  href: https://artifacts.apis.io/listrunner/security/listrunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listrunner-domain-security.yml
created: '2026-07-17'
description: 'Listrunner was a HIPAA-compliant clinical collaboration platform that let hospital care teams build and share living patient lists. Marketed as "a collaboration platform for clinicians," it targeted specialty practices, residency programs, hospital departments, and outpatient teams with shared sign-out/handoff lists, faster rounding, coordinated discharge tracking, task assignment, real-time lab and clinical data access, EHR integration, printable rounding lists, fully customizable per-team list fields, administrator-controlled user permissions and data access, audit logs and reporting, and a robust offline mode across web plus native iOS and Android apps. Listrunner no longer operates as an independent product: its brand domains listrunner.health and listrunnerapp.com are now served from Cloudflare and redirect (301 then 307) to commure.com, the healthcare-infrastructure company that merged with Athelas. The last archived standalone Listrunner homepage is from 2021-06-04.
  Listrunner never published a public API, developer portal, SDK, or package; it is retained in the API Evangelist network as a historical health-tech identity record and a pointer to its successor surface at Commure/Athelas, not as an API provider.'
image: https://web.archive.org/web/2021id_/https://www.listrunnerapp.com/favicon/android-icon-192x192.png
layout: provider
modified: '2026-07-19'
name: Listrunner
nav: Providers
network: true
overview: Listrunner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Clinical Collaboration, and Care Coordination.
random_paper: 30
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listrunner/listrunner-2026-07-25T225331.png
security:
- kind: domain-security
  name: Listrunner Domain Security
  slug: listrunner-domain-security
  summary_line: TLSv1.3 · HSTS
slug: listrunner
tags:
- Company
- Health
- Healthcare
- Clinical Collaboration
- Care Coordination
- Patient Lists
- Clinical Handoff
- HIPAA
- Mobile
- Defunct
website: https://listrunnerapp.com/
---
