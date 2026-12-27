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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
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
artifact_total: 15
asyncapis:
- description: ''
  name: Awattar Webhooks
  slug: awattar-webhooks
collections:
- collection_type: open
  name: aWATTar Market Data API
  slug: open-awattar-market-data-api
common:
- group: design
  href: https://artifacts.apis.io/awattar/rules/awattar-rules.yml
  title: ''
  type: Spectral
  url: rules/awattar-rules.yml
- group: design
  href: https://artifacts.apis.io/awattar/rules/awattar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/awattar-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/awattar/json-ld/awattar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awattar-context.jsonld
- group: design
  href: https://artifacts.apis.io/awattar/vocabulary/awattar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awattar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/awattar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/awattar/asyncapi/awattar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/awattar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/awattar/data-model/awattar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awattar-data-model.yml
- group: design
  href: https://artifacts.apis.io/awattar/errors/awattar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/awattar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/awattar/conformance/awattar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awattar-conformance.yml
- group: other
  href: https://artifacts.apis.io/awattar/overlays/awattar-market-data-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/awattar-market-data-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/awattar/llms/awattar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awattar-llms.txt
- group: other
  href: https://artifacts.apis.io/awattar/hosts/awattar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awattar-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.awattar.at/services/webhooks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.awattar.at/company/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.awattar.at/company/press
- group: start
  title: ''
  type: DeveloperPortal
  url: http://api.awattar.at</td
- group: other
  href: https://artifacts.apis.io/awattar/capabilities/awattar-capability-edges.yml
  title: aWATTar Business Capability Map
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
coverage:
  checked: '2026-12-08'
  detail: The provider's API documentation page provides HTML only and no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.awattar.at/services/api
  reason: no-machine-readable-spec
  state: unreadable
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
- name: MarketDataResponse
  property_count: 2
  slug: awattar-market-data-response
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


  The aWATTar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  aWATTar''s developer surface includes documentation, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: aWATTar Plans Pricing
  plan_count: 1
  slug: awattar-plans-pricing
random_paper: 36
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
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: aWATTar API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: awattar-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 13.2
      score: 8.0
      weight: 0.15
    base: 38.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.71
  coverage:
    artifact_dirs: 32
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 64.8
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: awattar-market-data
  slug: awattar-market-data
  url: https://artifacts.apis.io/awattar/skills/awattar-market-data.md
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
