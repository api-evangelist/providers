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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/indos/security/indos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://garment.io/en
- group: operate
  title: Garment IO Knowledge Base
  type: Support
  url: https://garmentio.zohodesk.com/portal/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://garment.io/en/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/garmentio
created: '2026-07-17'
description: INDOS (Garment IO) is an AI-powered manufacturing operations platform built for labor-intensive garment and apparel production facilities. Its cloud-based system unifies Manufacturing Execution (MES), Quality Management (QMS), Maintenance Management (MMS), and Warehouse Management (WMS) into a single real-time view of the factory floor. A shop-floor hardware device captures operator and production-line data, and the platform surfaces operator efficiency, AI anomaly detection, performance scorecards, and end-to-end control from cutting through packing. Founded by Ahmed Nounou and Mahmoud Sabae and backed by 500 Global, it serves garment manufacturers across the Middle East, North Africa, and South Asia. INDOS does not currently publish a public developer API, SDKs, or developer documentation; this profile captures its identity, web properties, and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/indos.png
layout: provider
modified: '2026-07-19'
name: INDOS
nav: Providers
network: true
overview: 'INDOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Apparel, Garment, and Industrial IoT.


  INDOS''s developer surface includes support and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 15.1
      score: 3.4
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.71
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indos/indos-2026-07-25T222338.png
security:
- kind: domain-security
  name: INDOS Domain Security
  slug: indos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: indos
tags:
- Company
- Manufacturing
- Apparel
- Garment
- Industrial IoT
- Manufacturing Execution
- Quality Management
- Factory Operations
- Artificial Intelligence
- Software-as-a-Service
website: https://garment.io/en
---
