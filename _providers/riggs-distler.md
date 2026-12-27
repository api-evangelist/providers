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
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/riggs-distler/security/riggs-distler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riggs-distler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centuri.com/riggs-distler
- group: other
  title: ''
  type: ParentCompany
  url: https://centuri.com/
- group: design
  href: https://artifacts.apis.io/riggs-distler/vocabulary/riggs-distler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riggs-distler-vocabulary.yml
created: '2026-05-05'
description: Riggs Distler & Company is an energy and utility infrastructure construction firm operating since 1909. Now part of Centuri Group, the company delivers electric transmission and distribution, natural gas, renewable energy, emergency response, and heavy civil services across the United States and Canada. Riggs Distler is a field-services contractor with no public developer APIs or developer portal.
features:
- description: Transmission and distribution lines, substations, underground conduit systems
  name: Electric Infrastructure
- description: Mains, services, compressor stations, and meter installations
  name: Natural Gas Systems
- description: Solar installations, offshore wind foundation components, battery storage systems
  name: Renewable Energy
- description: Storm restoration and hazard clearing services
  name: Emergency Response
- description: Foundations, in-house fabrication shop, and modular construction
  name: Heavy Civil and Fabrication
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riggs-distler.png
layout: provider
modified: '2026-05-16'
name: Riggs Distler
nav: Providers
network: true
overview: Riggs Distler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Electrical, Utilities, and Energy Infrastructure.
random_paper: 24
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.2
      score: 4.8
      weight: 0.15
    base: 5.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.3
  coverage:
    artifact_dirs: 5
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/riggs-distler/riggs-distler-2026-06-20T193117.png
security:
- kind: domain-security
  name: Riggs Distler Domain Security
  slug: riggs-distler-domain-security
  summary_line: TLSv1.3 · DMARC
slug: riggs-distler
tags:
- Construction
- Electrical
- Utilities
- Energy Infrastructure
website: https://centuri.com/riggs-distler
---
