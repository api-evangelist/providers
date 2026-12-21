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
  href: https://artifacts.apis.io/texaco/security/texaco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texaco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/texaco
- group: company
  title: ''
  type: Website
  url: https://www.texaco.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.chevron.com/
- group: other
  title: ''
  type: Lubricants
  url: https://www.texacolubricants.com/
- group: other
  title: ''
  type: StationFinder
  url: https://www.texaco.com/station-finder
- group: other
  title: ''
  type: Rewards
  url: https://www.texaco.com/rewards
created: '2026-05-05'
description: An American petroleum brand owned by Chevron marketing fuels, lubricants, and petrochemical products. Operates a network of service stations across the United States and internationally with a long history in the oil industry.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/texaco.png
layout: provider
modified: '2026-05-16'
name: Texaco
nav: Providers
network: true
overview: Texaco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, and Retail.
random_paper: 4
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.24
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/texaco/texaco-2026-06-20T195202.png
security:
- kind: domain-security
  name: Texaco Domain Security
  slug: texaco-domain-security
  summary_line: TLSv1.2 · HSTS
slug: texaco
tags:
- Energy
- Oil and Gas
- Retail
website: https://www.texaco.com/
---
