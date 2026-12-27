---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.healthcaresource.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.symplr.com/healthcaresource — a different registrable domain (healthcaresource.com -> symplr.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/healthcaresourcecom/security/healthcaresourcecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthcaresourcecom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthcaresource.com/
- group: agent
  href: https://artifacts.apis.io/healthcaresourcecom/llms/healthcaresourcecom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthcaresourcecom-llms.txt
created: '2026-07-17'
description: HealthcareSource is a healthcare-focused talent management software provider whose recruiting, applicant tracking, onboarding, behavioral assessments, learning, and employee performance-management products are used across U.S. healthcare organizations. HealthcareSource was acquired by symplr in July 2021 (from Francisco Partners) and its products are now delivered as part of symplr's healthcare talent-management suite, including symplr Recruiting. No public developer program, API documentation, SDK, or /.well-known discovery surface was found for the brand at profiling time; the healthcaresource.com domain 301-redirects to symplr.com/healthcaresource.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/healthcaresourcecom.png
layout: provider
modified: '2026-07-19'
name: Healthcaresource.com
nav: Providers
network: true
overview: Healthcaresource.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Talent Management, Recruiting, and Applicant Tracking.
random_paper: 17
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/healthcaresourcecom/healthcaresourcecom-2026-07-25T220834.png
security:
- kind: domain-security
  name: Healthcaresource.com Domain Security
  slug: healthcaresourcecom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: healthcaresourcecom
tags:
- Company
- Healthcare
- Talent Management
- Recruiting
- Applicant Tracking
- Onboarding
- Human Resources
- LMS
- Employee Performance
website: https://www.healthcaresource.com/
---
