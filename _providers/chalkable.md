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
- description: Developer API for Chalkable (now part of PowerSchool) providing access to student, teacher, and school data.
  name: Chalkable API
  slug: chalkable-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/chalkable/hosts/chalkable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chalkable-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://chalkable.com
- group: auth
  href: https://artifacts.apis.io/chalkable/security/chalkable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chalkable-domain-security.yml
coverage:
  checked: '2026-12-19'
  detail: The Chalkable site renders a JavaScript shell and no machine‑readable API spec was found despite probing known spec URLs.
  evidence:
  - status: 200
    url: https://chalkable.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Chalkable was a K-12 education technology company that provided a cloud-based student information system (SIS), learning management, and an education "app store" letting schools run third-party classroom apps on top of shared student data. Its developer platform exposed a RESTful API (OAuth 2.0) over school data points such as student and teacher scheduling, real-time attendance, grading and discipline records, announcements, messaging, and notifications, with partner apps rendered inside an iframe within the Chalkable classroom. Chalkable was acquired by PowerSchool on October 12, 2016, and the product line was absorbed into PowerSchool; the original developer surface (dev.chalkable.com and classroom.chalkable.com/Developer) is no longer operational. This profile was surfaced as a portfolio company of 500 Global and added to the API Evangelist network as a stub for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chalkable.png
layout: provider
modified: '2026-07-18'
name: Chalkable
nav: Providers
network: true
overview: Chalkable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Student Information System.
random_paper: 39
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chalkable Domain Security
  slug: chalkable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chalkable
tags:
- Company
- Education
- EdTech
- K-12
- Student Information System
- LMS
- Attendance
- Grading
- Schools
- Acquired
website: https://chalkable.com
---
