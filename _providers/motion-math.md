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
  href: https://artifacts.apis.io/motion-math/security/motion-math-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motion-math-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motionmathgames.com
created: '2026-07-17'
description: Motion Math was an educational math-games company (500 Global portfolio) whose products were acquired by Curriculum Associates and folded into the i-Ready learning platform. As of the enrichment probe (2026-07-20) the motionmathgames.com domain and every subdomain (developer/api/docs) return a 301 redirect to curriculumassociates.com/products/i-ready/i-ready-learning/motionmath-shutdown, and the site shares a wildcard TLS certificate with i-ready.com. The company publishes no independent API, developer portal, documentation, SDK, or /.well-known discovery surface — this profile is retained as a network record of a defunct/acquired provider with no API surface to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/motion-math.png
layout: provider
modified: '2026-09-15'
name: Motion Math
nav: Providers
network: true
overview: Motion Math is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Math, and Games.
random_paper: 13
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
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motion-math/motion-math-2026-08-07T184327.png
security:
- kind: domain-security
  name: Motion Math Domain Security
  slug: motion-math-domain-security
  summary_line: no transport/DNS hardening detected
slug: motion-math
tags:
- Company
- Education
- EdTech
- Math
- Games
- Acquired
- Defunct
website: https://motionmathgames.com
---
