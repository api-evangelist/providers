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
  href: https://artifacts.apis.io/sensemesh/security/sensemesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensemesh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sensemesh.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sensemesh.ai/sms-privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sensemesh.ai/sms-terms
- group: commercial
  href: https://artifacts.apis.io/sensemesh/terms/sensemesh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sensemesh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sensemesh/privacy/sensemesh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensemesh-privacy-policy.yml
created: '2026-07-17'
description: Sensemesh builds an AI-powered operating system that unifies cameras, sensors, and drones into a single intelligent network for real-time perception and autonomous response. The platform fuses visual, thermal, audio, and pressure sensor data so organizations can detect threats, investigate incidents, dispatch drones autonomously, and query sensor history in natural language across law enforcement, corrections and prisons, events and venues, homeowners associations, and schools and universities. Backed by DCVC, Sensemesh was added to the API Evangelist network as a portfolio lead; as of this enrichment pass the company publishes a single marketing site (sensemesh.ai) with no public API, SDK, developer documentation, or well-known metadata.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sensemesh.png
layout: provider
modified: '2026-07-21'
name: Sensemesh
nav: Providers
network: true
overview: Sensemesh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical Security, Sensor Fusion, Computer Vision, and Drones.
random_paper: 11
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.72
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensemesh/sensemesh-2026-09-02T154901.png
security:
- kind: domain-security
  name: Sensemesh Domain Security
  slug: sensemesh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sensemesh
tags:
- Company
- Physical Security
- Sensor Fusion
- Computer Vision
- Drones
- Artificial Intelligence
- Surveillance
- Public Safety
website: https://sensemesh.ai
---
