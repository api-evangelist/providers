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
- group: company
  title: ''
  type: Blog
  url: https://lotus.ai/news
- group: auth
  href: https://artifacts.apis.io/lotus/security/lotus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotus.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.lotus.ai/en/
created: '2026-07-17'
description: 'Lotus (Lotus Health AI) is a consumer healthcare company delivering AI-driven medical care backed by real physicians through an iOS app. The service offers an AI Doctor that analyzes a member''s health, prescriptions sent to any U.S. pharmacy, lab orders across 6,000+ test sites, centralized medical-record storage, and 24/7 care. Founded by KJ Dhaliwal (CEO) and Zekka Nelson (CTO) with clinicians from UCLA Health, UCSF, and Johns Hopkins, and backed by CRV among others. As of this enrichment pass Lotus publishes no public developer/API surface: no developer portal, API documentation, OpenAPI, well-known discovery, or security.txt were found. Only an end-user Intercom help center and a careers page are public.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lotus.png
layout: provider
modified: '2026-10-06'
name: Lotus
nav: Providers
network: true
overview: 'Lotus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Artificial Intelligence, and Telehealth.


  Lotus'' developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.5
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lotus/lotus-2026-07-25T225558.png
security:
- kind: domain-security
  name: Lotus Domain Security
  slug: lotus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lotus
tags:
- Company
- Healthcare
- Health
- Artificial Intelligence
- Telehealth
- Digital Health
- Consumer App
website: https://lotus.ai/
---
