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
  href: https://artifacts.apis.io/twinn-health/security/twinn-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twinn-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twinn.health
- group: agent
  href: https://artifacts.apis.io/twinn-health/llms/twinn-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twinn-health-llms.txt
created: '2026-07-17'
description: Twinn Health builds preventive whole-body MRI infrastructure for early disease detection, pairing AI-structured imaging reports and longitudinal health data pipelines with imaging providers and wellness clinics in the UK, Saudi Arabia, and the wider Middle East. Founded at Imperial College London, validated with UK-based NHS clinicians, and backed by 500 Global and Wa'ed Ventures, it also offers expert MRI report interpretation for individuals. Twinn Health publishes no public API or developer surface as of July 2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/twinn-health.png
layout: provider
modified: '2026-07-21'
name: Twinn Health
nav: Providers
network: true
overview: Twinn Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, MRI, and Preventive Health.
random_paper: 35
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.98
  coverage:
    artifact_dirs: 6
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
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twinn-health/twinn-health-2026-09-02T164632.png
security:
- kind: domain-security
  name: Twinn Health Domain Security
  slug: twinn-health-domain-security
  summary_line: TLSv1.3 · HSTS
slug: twinn-health
tags:
- Company
- Healthcare
- Medical Imaging
- MRI
- Preventive Health
- Artificial Intelligence
- Diagnostics
- Longevity
website: https://twinn.health
---
