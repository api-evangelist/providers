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
  href: https://artifacts.apis.io/salient-energy/security/salient-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salient-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salientenergyinc.com/
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/salient-energy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salient-energy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SalientEnergy
created: '2026-07-17'
description: Salient Energy is a Dartmouth, Nova Scotia based clean-energy hardware company developing zinc-ion batteries as a safer, lower-cost alternative to lithium-ion for renewable energy storage and grid applications. Its cells use a non-toxic, water-based electrolyte that eliminates fire risk, and are built from low-cost zinc and manganese materials sourced in North America, with a roughly 50% lower production carbon footprint than lithium-ion. The company positions its technology as a scalable answer to lithium supply constraints for stationary energy storage. Salient Energy manufactures physical battery hardware and does not publish a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salient-energy.png
layout: provider
modified: '2026-07-21'
name: Salient Energy
nav: Providers
network: true
overview: Salient Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Storage, Battery, and Zinc-Ion Battery.
random_paper: 7
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 3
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
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salient-energy/salient-energy-2026-09-02T154331.png
security:
- kind: domain-security
  name: Salient Energy Domain Security
  slug: salient-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: salient-energy
tags:
- Company
- Energy
- Energy Storage
- Battery
- Zinc-Ion Battery
- Clean Energy
- Climate Tech
- Manufacturing
- Hardware
website: https://salientenergyinc.com/
---
