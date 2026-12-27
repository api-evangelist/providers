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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API delivering dated price observations for golf equipment.
  name: GolfData API
  slug: golfdata-api
- baseURL: https://golfdata.co
  baseurl_source: declared
  description: Golf equipment catalog and dated retailer price observations. $0.005 per lookup.
  name: GolfDataAPI API
  slug: golfdataapi-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/golfdata-co/plans/golfdata-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golfdata-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/golfdata-co/rules/golfdata-co-rules.yml
  title: ''
  type: Spectral
  url: rules/golfdata-co-rules.yml
- group: design
  href: https://artifacts.apis.io/golfdata-co/json-ld/golfdata-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/golfdata-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/golfdata-co/vocabulary/golfdata-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/golfdata-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/golfdata-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/golfdata-co/data-model/golfdata-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/golfdata-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/golfdata-co/conventions/golfdata-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/golfdata-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/golfdata-co/conventions/golfdata-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/golfdata-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/golfdata-co/errors/golfdata-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/golfdata-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/golfdata-co/conformance/golfdata-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/golfdata-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/golfdata-co/llms/golfdata-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golfdata-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/golfdata-co/mcp/golfdata-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/golfdata-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/golfdata-co/hosts/golfdata-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golfdata-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/golfdata-co/vendors/golfdata-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/golfdata-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://golfdata.co/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://golfdata.co/pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://golfdata.co/docs/
- group: auth
  href: https://artifacts.apis.io/golfdata-co/security/golfdata-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golfdata-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://golfdata.co/
created: '2026-11-10'
description: GolfData provides a read‑only API that delivers dated price observations for golf equipment across multiple retailers. The service records each price with a timestamp and source, enabling developers and agents to query historical price trends, compare current offers, and integrate reliable pricing data into applications. Free keyless access is available for product search and lookup, with paid tiers for higher lookup volumes and additional features.
json_schemas:
- name: OfferDiscoveryResponse
  property_count: 8
  slug: golfdata-co-offer-discovery-response
- name: OfferVerdict
  property_count: 2
  slug: golfdata-co-offer-verdict
- name: VerifiedOfferResponse
  property_count: 0
  slug: golfdata-co-verified-offer-response
jsonld:
- class_count: 3
  name: Golfdata Co Context
  property_count: 24
  slug: golfdata-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at golfdata.co.
  name: GolfData MCP Server
  slug: golfdata-co-mcp-yml
modified: '2026-11-10'
name: GolfData
nav: Providers
network: true
overview: 'GolfData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including GolfDataAPI API, and 1 more. Tagged areas include Golf, Data, Pricing, and Equipment.


  The GolfData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GolfData''s developer surface includes pricing, API reference, and 17 more developer resources.'
plans:
- name: GolfData Plans Pricing
  plan_count: 5
  slug: golfdata-co-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: GolfData API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: golfdata-co-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 13.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/golfdata-co/golfdata-co-2026-12-08T212814.png
security:
- kind: domain-security
  name: GolfData Domain Security
  slug: golfdata-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: golfdata-co
tags:
- Golf
- Data
- Pricing
- Equipment
website: https://golfdata.co/
---
