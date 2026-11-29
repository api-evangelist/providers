---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Thermal Power Agentic Access
  operation_count: 4
  slug: thermal-power-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Generating capacity and generator-level data.
  name: Thermal Power Capacity API
  slug: thermal-power-capacity-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Plant-level thermal generation operational data.
  name: Thermal Power Plant Operations API
  slug: thermal-power-plant-operations-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Electric power operational statistics by fuel type.
  name: Thermal Power Operations API
  slug: thermal-power-power-operations-api
artifact_total: 20
collections:
- collection_type: open
  name: Thermal Power Capacity API
  slug: open-thermal-power-capacity-api
- collection_type: open
  name: Thermal Power Capacity Plant Operations API
  slug: open-thermal-power-plant-operations-api
- collection_type: open
  name: Thermal Power Capacity Power Operations API
  slug: open-thermal-power-power-operations-api
- collection_type: open
  name: Thermal Power API
  slug: open-thermal-power
common:
- group: commercial
  href: https://artifacts.apis.io/thermal-power/plans/thermal-power-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thermal-power-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thermal-power/rate-limits/thermal-power-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thermal-power-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thermal-power/finops/thermal-power-finops.yml
  title: ''
  type: FinOps
  url: finops/thermal-power-finops.yml
- group: agent
  href: https://artifacts.apis.io/thermal-power/agentic-access/thermal-power-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thermal-power-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thermal-power/security/thermal-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thermal-power-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thermal-power/authentication/thermal-power-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thermal-power-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.eia.gov/opendata/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eia.gov/opendata/documentation.php
- group: start
  title: ''
  type: Signup
  url: https://www.eia.gov/opendata/register.php
- group: other
  title: ''
  type: Explorer
  url: https://www.eia.gov/opendata/browser/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eia.gov/developer/
created: '2026-03-16'
description: Thermal power generation data APIs providing access to plant-level operational metrics, fuel consumption, heat rates, and generating capacity for coal, natural gas, petroleum, and nuclear power plants in the United States. Primary data source is the U.S. Energy Information Administration (EIA) Open Data API.
examples:
- key_count: 2
  name: Thermal Power Get Electric Power Operational Data Example
  slug: thermal-power-get-electric-power-operational-data-example
- key_count: 2
  name: Thermal Power Get Facility Fuel Data Example
  slug: thermal-power-get-facility-fuel-data-example
finops:
- has_sources: false
  method: generated
  name: Thermal Power Finops
  primary_unit: request
  service_category: API
  slug: thermal-power-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thermal-power.png
json_schemas:
- name: Thermal Power Plant Record
  property_count: 13
  slug: thermal-power-plant
json_structures:
- name: Thermal Power Structure
  property_count: 0
  slug: thermal-power-structure
jsonld:
- class_count: 0
  name: Thermal Power Context
  property_count: 3
  slug: thermal-power-context
layout: provider
modified: '2026-09-16'
name: Thermal Power
nav: Providers
network: true
overview: 'Thermal Power publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Capacity API, Plant Operations API, and Operations API. Tagged areas include Energy, Thermal Power, Power Generation, Electricity, and Coal.


  The Thermal Power catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Thermal Power''s developer surface includes authentication, documentation, signup flow, and 8 more developer resources.'
plans:
- name: Thermal Power Plans Pricing
  plan_count: 3
  slug: thermal-power-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Thermal Power Rate Limits
  slug: thermal-power-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Thermal Power — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: thermal-power-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: Thermal Power API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: thermal-power-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.2
      score: 9.0
      weight: 0.15
    base: 32.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.9
    catalog_earned_first_party: 0.0
    catalog_gap: 57.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 64.4
    developer_ergonomics: 21.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/thermal-power/thermal-power-2026-06-20T195251.png
security:
- kind: authentication
  name: Thermal Power Authentication
  slug: thermal-power-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Thermal Power Domain Security
  slug: thermal-power-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: thermal-power
tags:
- Energy
- Thermal Power
- Power Generation
- Electricity
- Coal
- Natural Gas
- Nuclear
website: https://www.eia.gov/opendata/
---
