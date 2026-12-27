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
    consent_identity: signal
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
  href: https://artifacts.apis.io/kiira/security/kiira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kiira.io
created: '2026-07-17'
description: Kiira (Kiira Health) was a student-focused digital health / telehealth platform that partnered with colleges and universities to bridge the gap between students and clinicians, providing online visits with doctors, nurses, and therapists, primary care and gynecological consultations, mental health support, and health literacy workshops and education resources through a patient booking portal. It was surfaced as a portfolio company of 500 Global. As of this pass the company operated a consumer/patient web app only and published no public developer API, documentation, SDKs, or developer portal, so there is no API surface to enrich. Its recorded domain kiira.io is no longer controlled by the company — it now redirects to an unrelated third-party site — so this profile reflects the company's last-known (archived, Dec 2024) state and is treated as a defunct / lapsed lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kiira.png
layout: provider
modified: '2026-07-19'
name: Kiira
nav: Providers
network: true
overview: Kiira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Student Health.
random_paper: 8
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
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kiira/kiira-2026-07-25T223730.png
security:
- kind: domain-security
  name: Kiira Domain Security
  slug: kiira-domain-security
  summary_line: TLSv1.3
slug: kiira
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Student Health
- Mental Health
website: https://kiira.io
---
