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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alltaster/security/alltaster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alltaster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taster.com
created: '2026-07-17'
description: AllTaster Limited (trading as Taster) is a UK-registered, digital-first food-brand creator that imagines and operates virtual and physical restaurant concepts in collaboration with chefs, creators, and franchise partners, distributed largely through third-party delivery apps and its own consumer mobile apps. Its brand portfolio includes Pepe Chicken, Out Fry, La Vie Dirty Burgers, Sheesh!, and others. As of this enrichment pass the company publishes no public developer API, SDKs, OpenAPI, developer portal, or technical documentation, so no API artifacts could be searched, generated, or derived; this profile captures verified company identity only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alltaster.png
layout: provider
modified: '2026-07-17'
name: AllTaster
nav: Providers
network: true
overview: AllTaster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Food Delivery, Restaurant, and Virtual Restaurants.
random_paper: 12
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
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alltaster/alltaster-2026-07-25T195720.png
security:
- kind: domain-security
  name: AllTaster Domain Security
  slug: alltaster-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alltaster
tags:
- Company
- Food
- Food Delivery
- Restaurant
- Virtual Restaurants
- Food Tech
- Consumer
- Franchise
- Mobile App
website: https://www.taster.com
---
