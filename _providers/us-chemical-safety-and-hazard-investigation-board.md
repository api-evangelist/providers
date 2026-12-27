---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The CSB does not currently offer a formal public API. However, it maintains public databases of investigations, recommendations, and incident reports accessible through its website. The CSB releases p
  name: US Chemical Safety and Hazard Investigation Board
  slug: us-chemical-safety-and-hazard-investigation-board
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/us-chemical-safety-and-hazard-investigation-board/plans/us-chemical-safety-and-hazard-investigation-board-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-chemical-safety-and-hazard-investigation-board-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-chemical-safety-and-hazard-investigation-board/rate-limits/us-chemical-safety-and-hazard-investigation-board-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-chemical-safety-and-hazard-investigation-board-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-chemical-safety-and-hazard-investigation-board/finops/us-chemical-safety-and-hazard-investigation-board-finops.yml
  title: ''
  type: FinOps
  url: finops/us-chemical-safety-and-hazard-investigation-board-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.csb.gov/news/
- group: auth
  href: https://artifacts.apis.io/us-chemical-safety-and-hazard-investigation-board/security/us-chemical-safety-and-hazard-investigation-board-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-chemical-safety-and-hazard-investigation-board-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/united-states-chemical-safety-and-hazard-investigation-board
created: '2024-12-03'
description: The US Chemical Safety and Hazard Investigation Board (CSB) is an independent federal agency responsible for investigating chemical accidents and hazards across the United States. The board conducts thorough investigations into incidents involving the release of hazardous chemicals, explosions, fires, and other accidents that pose a threat to public safety and the environment. The CSB publishes investigation reports, safety recommendations, and incident data, and maintains a public database of completed investigations and safety recommendations. While no formal public API is available, the CSB makes incident data available through its website and periodic compiled reports under its Accidental Release Reporting Rule transparency initiative.
finops:
- has_sources: false
  method: generated
  name: US Chemical Safety and Hazard Investigation Board Finops
  primary_unit: request
  service_category: API
  slug: us-chemical-safety-and-hazard-investigation-board-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-chemical-safety-and-hazard-investigation-board.png
json_schemas:
- name: CSB Chemical Incident
  property_count: 15
  slug: csb-incident
json_structures:
- name: Csb Incident Structure
  property_count: 0
  slug: csb-incident-structure
jsonld:
- class_count: 2
  name: Us Chemical Safety And Hazard Investigation Board Context
  property_count: 34
  slug: us-chemical-safety-and-hazard-investigation-board-context
layout: provider
modified: '2026-10-06'
name: US Chemical Safety and Hazard Investigation Board
nav: Providers
network: true
overview: 'US Chemical Safety and Hazard Investigation Board is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Chemical Safety, Incident Investigation, Hazardous Materials, and Public Safety.


  The US Chemical Safety and Hazard Investigation Board catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  US Chemical Safety and Hazard Investigation Board''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: US Chemical Safety and Hazard Investigation Board Plans Pricing
  plan_count: 3
  slug: us-chemical-safety-and-hazard-investigation-board-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: US Chemical Safety and Hazard Investigation Board Rate Limits
  slug: us-chemical-safety-and-hazard-investigation-board-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: US Chemical Safety and Hazard Investigation Board — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: us-chemical-safety-and-hazard-investigation-board-jsonschema-spectral-rules
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 14.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-chemical-safety-and-hazard-investigation-board/us-chemical-safety-and-hazard-investigation-board-2026-06-20T200606.png
security:
- kind: domain-security
  name: US Chemical Safety and Hazard Investigation Board Domain Security
  slug: us-chemical-safety-and-hazard-investigation-board-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: us-chemical-safety-and-hazard-investigation-board
tags:
- Federal Government
- Chemical Safety
- Incident Investigation
- Hazardous Materials
- Public Safety
- Environmental Safety
---
