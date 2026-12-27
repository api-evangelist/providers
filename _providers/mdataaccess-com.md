---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
    agent_skills: false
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
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MDataAccess Agentic Access
  operation_count: 10
  slug: mdataaccess-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: The Discovery API from MDataAccess — 2 operation(s) for discovery.
  name: MDataAccess Discovery API
  slug: mdataaccess-com-discovery-api
- description: The Enrichment API from MDataAccess — 4 operation(s) for enrichment.
  name: MDataAccess Enrichment API
  slug: mdataaccess-com-enrichment-api
- description: The Intelligence API from MDataAccess — 2 operation(s) for intelligence.
  name: MDataAccess Intelligence API
  slug: mdataaccess-com-intelligence-api
- description: The System API from MDataAccess — 1 operation(s) for system.
  name: MDataAccess System API
  slug: mdataaccess-com-system-api
- description: The Web API from MDataAccess — 1 operation(s) for web.
  name: MDataAccess Web API
  slug: mdataaccess-com-web-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/mdataaccess-com/capabilities/mdataaccess-com-capability-edges.yml
  title: MDataAccess Business Capability Map
  type: CapabilityMap
  url: capabilities/mdataaccess-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mdataaccess-com/agentic-access/mdataaccess-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mdataaccess-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mdataaccess-com/plans/mdataaccess-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mdataaccess-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mdataaccess-com/rules/mdataaccess-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mdataaccess-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mdataaccess-com/json-ld/mdataaccess-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mdataaccess-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mdataaccess-com/vocabulary/mdataaccess-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mdataaccess-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mdataaccess-com/data-model/mdataaccess-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mdataaccess-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mdataaccess-com/errors/mdataaccess-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mdataaccess-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mdataaccess-com/conformance/mdataaccess-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mdataaccess-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mdataaccess-com/llms/mdataaccess-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mdataaccess-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mdataaccess-com/hosts/mdataaccess-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mdataaccess-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mdataaccess-com/vendors/mdataaccess-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mdataaccess-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mdataaccess.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://mdataaccess.com/docs
- group: auth
  href: https://artifacts.apis.io/mdataaccess-com/security/mdataaccess-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdataaccess-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mdataaccess.com/
created: '2026-11-18'
description: MDataAccess provides machine‑native, pay‑per‑request access to business, people, company, lead, and web data for autonomous AI agents via its x402 API. It offers real‑world intelligence with simple HTTP calls, structured JSON responses, and built‑in payment authorization, targeting the agent economy.
jsonld:
- class_count: 4
  name: Mdataaccess Com Context
  property_count: 10
  slug: mdataaccess-com-context
layout: provider
modified: '2026-11-18'
name: MDataAccess
nav: Providers
network: true
overview: 'MDataAccess publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Enrichment API, Intelligence API, and 2 more. Tagged areas include Artificial Intelligence, Data, Business Intelligence, Machine-native API, and Pay-per-request.


  The MDataAccess catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MDataAccess'' developer surface includes pricing, API reference, and 14 more developer resources.'
plans:
- name: MDataAccess Plans Pricing
  plan_count: 5
  slug: mdataaccess-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: MDataAccess API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: mdataaccess-com-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 29.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 12.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 52.9
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mdataaccess-com/mdataaccess-com-2026-12-08T230503.png
security:
- kind: domain-security
  name: MDataAccess Domain Security
  slug: mdataaccess-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mdataaccess-com
tags:
- Artificial Intelligence
- Data
- Business Intelligence
- Machine-native API
- Pay-per-request
website: https://mdataaccess.com/
---
