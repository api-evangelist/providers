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
  url: https://esculap.io/blog/
- group: auth
  href: https://artifacts.apis.io/sapiens-medicus/security/sapiens-medicus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapiens-medicus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esculap.io
created: '2026-07-17'
description: Sapiens Medicus operates Esculap.io, a consumer digital-health platform offering AI-powered doctor consultations delivered instantly through a web application. Marketed as "Your AI Doctor - Instant Medical Care Anytime," the service promises AI doctor consultations with medical specialist-level accuracy and high diagnostic confidence, with no appointments and no waiting times. Surfaced in the API Evangelist network as a 500 Global portfolio company, it is a consumer-facing React single-page application; as of this enrichment pass no public API, developer portal, SDK, machine-readable OpenAPI/AsyncAPI specification, MCP server, or /.well-known discovery surface is published on the esculap.io domain.
image: https://esculap.io/social.jpeg
layout: provider
modified: '2026-10-06'
name: Sapiens Medicus
nav: Providers
network: true
overview: 'Sapiens Medicus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Artificial Intelligence, and Medical.


  Sapiens Medicus'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sapiens-medicus/sapiens-medicus-2026-09-02T154410.png
security:
- kind: domain-security
  name: Sapiens Medicus Domain Security
  slug: sapiens-medicus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sapiens-medicus
tags:
- Company
- Healthcare
- Health
- Artificial Intelligence
- Medical
- Telehealth
- Consumer Health
- Diagnostics
website: https://esculap.io
---
