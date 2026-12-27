---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.livongo.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.teladochealth.com/livongo — a different registrable domain (livongo.com -> teladochealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: Teladoc Health
  type: ParentCompany
  url: https://apis.io/providers/teladoc-health/
- group: auth
  href: https://artifacts.apis.io/livongo/security/livongo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livongo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.livongo.com/
created: '2026-07-17'
description: 'Livongo Health is a digital chronic-condition management platform for diabetes, hypertension, weight, and prehypertension prevention, pairing connected devices (blood-glucose meters, blood-pressure cuffs, connected scales) with a mobile app, real-time monitoring, and certified health coaching delivered at no cost through employers and health plans. Founded in 2008 and taken public in 2019, Livongo was acquired by Teladoc Health in 2020; the standalone www.livongo.com site now 301-redirects to teladochealth.com/livongo, where Livongo operates as a consumer-facing product line. It is a patient/member health product, not a developer platform: no public API, developer portal, SDKs, or API documentation surface exists. Backed by Kleiner Perkins, Sapphire Ventures, and Threshold Ventures.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/livongo.png
layout: provider
modified: '2026-07-20'
name: Livongo
nav: Providers
network: true
overview: Livongo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Chronic Care, and Diabetes Management.
random_paper: 6
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.55
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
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
screenshot: https://apis.io/screenshots/livongo/livongo-2026-07-25T225405.png
security:
- kind: domain-security
  name: Livongo Domain Security
  slug: livongo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livongo
tags:
- Company
- Healthcare
- Digital Health
- Chronic Care
- Diabetes Management
- Remote Patient Monitoring
- Connected Devices
- Teladoc Health
website: https://www.livongo.com/
---
