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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/hera/security/hera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellohera.com/
- group: company
  title: ''
  type: Blog
  url: https://hellohera.com/guide/all
- group: operate
  title: ''
  type: Support
  url: https://hellohera.com/faq
created: '2026-07-17'
description: Hera is a Medicare-covered care-management company that pairs families with dedicated senior-care experts (called "Heroes") to coordinate healthcare for aging parents. Heroes handle Medicare/Medicaid and insurance navigation, appointment and medical coordination, pharmacy and benefits administration, and ongoing chronic-care support, with most families paying $0 out of pocket because services are covered by Original Medicare. Founded by Jenny Lee after a personal family dementia-caregiving experience, Hera augments its human care coordinators with an internal AI platform ("Juno") and is backed by Accel and Bain Capital Ventures. As of this enrichment pass Hera operates a consumer (B2C) healthcare service and publishes no public developer portal, API, or specification surface, so the technical-artifact tiers of the enrichment pipeline are not applicable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hera.png
layout: provider
modified: '2026-07-19'
name: Hera
nav: Providers
network: true
overview: 'Hera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Health Tech, and Elder Care.


  Hera''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 16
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
screenshot: https://apis.io/screenshots/hera/hera-2026-07-25T221006.png
security:
- kind: domain-security
  name: Hera Domain Security
  slug: hera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hera
tags:
- Company
- Artificial Intelligence
- Healthcare
- Health Tech
- Elder Care
- Care Management
- Medicare
website: https://hellohera.com/
---
