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
  href: https://artifacts.apis.io/smart-diagnostics-systems/security/smart-diagnostics-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smart-diagnostics-systems-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/smart-diagnostics-systems/llms/smart-diagnostics-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smart-diagnostics-systems-llms.txt
- group: company
  title: ''
  type: Website
  url: https://smartdiagnosticssystems.com/
created: '2026-07-17'
description: Smart Diagnostics Systems (SDS) is a food-safety diagnostics company based in Columbia, Missouri, founded in 2016 and backed by Techstars. SDS builds the PathoMeter, a state-of-the-art rapid diagnostic system for the detection of foodborne pathogens such as E. coli, Listeria, and Salmonella, helping food processors and companies protect consumers from foodborne illness. The company operates as a hardware and laboratory diagnostics business; as of this enrichment pass it publishes no public developer API, SDK, or developer portal. This API Evangelist profile tracks the company for API-surface discovery and is re-evaluated on each enrichment run.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smart-diagnostics-systems.png
layout: provider
modified: '2026-07-21'
name: Smart Diagnostics Systems
nav: Providers
network: true
overview: Smart Diagnostics Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Safety, Diagnostics, Pathogen Detection, and Biotechnology.
random_paper: 9
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smart-diagnostics-systems/smart-diagnostics-systems-2026-09-02T155927.png
security:
- kind: domain-security
  name: Smart Diagnostics Systems Domain Security
  slug: smart-diagnostics-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smart-diagnostics-systems
tags:
- Company
- Food Safety
- Diagnostics
- Pathogen Detection
- Biotechnology
- Health Tech
website: https://smartdiagnosticssystems.com/
---
