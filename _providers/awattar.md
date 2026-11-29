---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: aWATTar Agentic Access
  operation_count: 1
  slug: awattar-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.awattar.at
  baseurl_source: declared
  conformant_ops: 1
  description: EPEX Spot electricity market price data
  name: aWATTar Market Data API
  phrasing_intents:
  - id: getMarketData
    intent: Get hourly electricity market prices
    question: What is the electricity price for each hour today?
  phrasing_ops: 1
  slug: awattar-market-data-api
artifact_total: 11
collections:
- collection_type: open
  name: aWATTar Market Data API
  slug: open-awattar-market-data-api
common:
- group: other
  href: https://artifacts.apis.io/awattar/capabilities/awattar-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/awattar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/awattar/agentic-access/awattar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awattar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/awattar/security/awattar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awattar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.awattar.at
- group: docs
  title: ''
  type: Documentation
  url: https://www.awattar.at/services/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/awattarenergy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/awattar
- group: company
  title: ''
  type: Blog
  url: https://www.awattar.at/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.awattar.at/tariffs/hourly
- group: commercial
  href: https://artifacts.apis.io/awattar/plans/awattar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awattar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/awattar/rate-limits/awattar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/awattar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/awattar/finops/awattar-finops.yml
  title: ''
  type: FinOps
  url: finops/awattar-finops.yml
created: '2026-06-13'
description: aWATTar provides a free, public REST API delivering real-time and next-day hourly electricity spot prices sourced from the EPEX Spot market exchange for both Austria and Germany. The API enables developers, smart home integrators, and commercial operators to build dynamic energy pricing applications that respond to market conditions. Prices are updated daily at 14:00 CET covering the following day, and the API returns JSON data including start/end timestamps and market price per MWh. No authentication token is required, making integration straightforward for any developer. The service is offered free of charge under a fair-use policy of 100 requests per day per client, supporting use cases such as EV charging optimization, smart heating control, and automated energy management systems.
examples:
- key_count: 2
  name: aWATTar Market Data Example
  slug: awattar-market-data-example
finops:
- has_sources: false
  method: generated
  name: aWATTar Finops
  primary_unit: ''
  service_category: ''
  slug: awattar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/awattar.png
json_schemas:
- name: aWATTar Market Data Response
  property_count: 2
  slug: awattar-market-data-response
jsonld:
- class_count: 5
  name: Awattar Context
  property_count: 8
  slug: awattar-context
layout: provider
modified: '2026-06-13'
name: aWATTar
nav: Providers
network: true
overview: 'aWATTar publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Market Data API. Tagged areas include Electricity, Energy, Spot Price, EPEX Spot, and Dynamic Pricing.


  The aWATTar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  aWATTar''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: aWATTar Plans Pricing
  plan_count: 1
  slug: awattar-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: aWATTar Rate Limits
  slug: awattar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: aWATTar — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: awattar-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 58.6
    developer_ergonomics: 11.9
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/awattar/awattar-2026-06-20T172732.png
security:
- kind: domain-security
  name: aWATTar Domain Security
  slug: awattar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: awattar
tags:
- Electricity
- Energy
- Spot Price
- EPEX Spot
- Dynamic Pricing
- Austria
- Germany
- Smart Energy
- IoT
website: https://www.awattar.at
---
