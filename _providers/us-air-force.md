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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: The Air Force OPEN Data Program provides public access to Department of the Air Force datasets, covering military installations, personnel data, research findings, and operational information. The pro
  name: US Air Force Open Data
  slug: us-air-force-open-data
- description: The Department of the Air Force API program provides a strategic framework for standardized APIs across the DAF enterprise. The DAF API Roadmap 2.0 and API Reference Architecture 2.0 guide the impleme
  name: US Air Force DAF API Program
  slug: us-air-force-developer-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/us-air-force/plans/us-air-force-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-air-force-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-air-force/rate-limits/us-air-force-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-air-force-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-air-force/finops/us-air-force-finops.yml
  title: ''
  type: FinOps
  url: finops/us-air-force-finops.yml
- group: auth
  href: https://artifacts.apis.io/us-air-force/security/us-air-force-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-air-force-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/united-states-air-force
created: '2024-11-21'
description: The United States Air Force is responsible for providing air and space power to protect the United States and its interests. As part of the Department of the Air Force, the USAF has adopted an API-first architecture strategy to improve data sharing, software interoperability, and integration across military systems. The DAF publishes open datasets through data.af.mil and provides developer resources through software.af.mil.
examples:
- key_count: 16
  name: US Air Force Open Data Dataset Example
  slug: us-air-force-open-data-dataset-example
finops:
- has_sources: false
  method: generated
  name: US Air Force Finops
  primary_unit: request
  service_category: API
  slug: us-air-force-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-air-force.png
json_schemas:
- name: Air Force Open Dataset
  property_count: 15
  slug: us-air-force-dataset
json_structures:
- name: US Air Force Dataset Structure
  property_count: 0
  slug: us-air-force-dataset-structure
jsonld:
- class_count: 32
  name: Us Air Force Context
  property_count: 2
  slug: us-air-force-context
layout: provider
modified: '2026-05-03'
name: US Air Force
nav: Providers
network: true
overview: 'US Air Force is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Air Force, Federal Government, Military, Defense, and Open Data.


  The US Air Force catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: US Air Force Plans Pricing
  plan_count: 3
  slug: us-air-force-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: US Air Force Rate Limits
  slug: us-air-force-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Air Force — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-air-force-jsonschema-spectral-rules
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.3
      score: 4.9
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 29.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-air-force/us-air-force-2026-06-20T200539.png
security:
- kind: domain-security
  name: US Air Force Domain Security
  slug: us-air-force-domain-security
  summary_line: DNSSEC · DMARC
slug: us-air-force
tags:
- Air Force
- Federal Government
- Military
- Defense
- Open Data
- Government API
---
