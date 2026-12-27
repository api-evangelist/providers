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
  href: https://artifacts.apis.io/lucidact/security/lucidact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucidact-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucidact.com
created: '2026-07-17'
description: LucidAct (Lucidact Health) is an AI-powered care management platform operating in the healthcare technology and digital health vertical. The company builds software that streamlines patient care coordination and clinical workflows, using artificial intelligence to automate administrative tasks, support clinical decision-making, and improve patient engagement and population-health outcomes for healthcare organizations. LucidAct was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment. As of this enrichment pass no public developer portal, API documentation, OpenAPI definition, SDKs, or /.well-known discovery surface could be found — the marketing site (www.lucidact.com) returns 403 on developer and well-known paths — so this profile currently carries only the provider's probed domain security posture alongside its identity.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lucidact.png
layout: provider
modified: '2026-07-20'
name: LucidAct
nav: Providers
network: true
overview: LucidAct is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Care Management, and Artificial Intelligence.
random_paper: 1
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/lucidact/lucidact-2026-07-25T225637.png
security:
- kind: domain-security
  name: LucidAct Domain Security
  slug: lucidact-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lucidact
tags:
- Company
- Healthcare
- Digital Health
- Care Management
- Artificial Intelligence
- Clinical Workflow
website: https://lucidact.com
---
