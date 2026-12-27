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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/siq-basketball/security/siq-basketball-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siq-basketball-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siqbasketball.com/
created: '2026-07-17'
description: SIQ Basketball is a Techstars-backed sports-technology company that builds a FIBA-approved, sensor-embedded smart basketball and companion mobile app that automatically tracks shooting mechanics, makes and misses, shot arc and other performance data to coach players. Its technology is now marketed under the Spalding brand as the Spalding TF DNA Smart Basketball, sold with an app subscription. The company operates as a direct-to-consumer product and does not publish a public developer API, SDK, or developer portal; this profile captures its network identity and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/siq-basketball.png
layout: provider
modified: '2026-07-21'
name: SIQ Basketball
nav: Providers
network: true
overview: SIQ Basketball is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Basketball, Sports Technology, and IoT.
random_paper: 23
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/siq-basketball/siq-basketball-2026-09-02T155640.png
security:
- kind: domain-security
  name: SIQ Basketball Domain Security
  slug: siq-basketball-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: siq-basketball
tags:
- Company
- Sports
- Basketball
- Sports Technology
- IoT
- Consumer Electronics
- Mobile App
website: https://siqbasketball.com/
---
