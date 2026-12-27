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
  url: https://arsenalbio.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://arsenalbio.com/news/feed/
- group: auth
  href: https://artifacts.apis.io/arsenalbio/security/arsenalbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arsenalbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arsenalbio.com
created: '2026-07-17'
description: ArsenalBio is a privately held, clinical-stage biotechnology company in South San Francisco developing programmable, integrated cell therapies for solid tumors. Its platform engineers autonomous CAR-T cells using large-scale genome engineering and computational biology to create multi-functional therapies. Backed by Kleiner Perkins and SoftBank Vision Fund, the company operates in the healthcare and biotechnology sector. It publishes no public developer API, portal, or documentation; this profile is tracked in the API Evangelist network as a company/provider record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arsenalbio.png
layout: provider
modified: '2026-10-06'
name: ArsenalBio
nav: Providers
network: true
overview: 'ArsenalBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Cell Therapy, and Immuno-Oncology.


  ArsenalBio''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arsenalbio/arsenalbio-2026-07-25T201311.png
security:
- kind: domain-security
  name: ArsenalBio Domain Security
  slug: arsenalbio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arsenalbio
tags:
- Company
- Healthcare
- Biotechnology
- Cell Therapy
- Immuno-Oncology
- Drug Discovery
- Life Sciences
website: https://arsenalbio.com
---
