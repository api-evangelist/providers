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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: WIMSTA Health Calculators API Agentic Access
  operation_count: 23
  slug: wimsta-com-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- description: Provides a machine-readable registry of body‑composition and energy‑expenditure formulas and a calculation endpoint. No authentication required.
  name: WIMSTA Formula Registry & Calculation API
  slug: wimsta-formula-registry-calculation-api
- baseURL: https://wimsta.com
  baseurl_source: declared
  description: Honest-range calculations from your inputs, one calculator per GET request or up to 200 calculations in one POST /api/calc/batch request; same functions as the wimsta.com calculators, no authenticatio
  name: WIMSTA Health Calculators API Calculation API
  slug: wimsta-com-calculation-api
- baseURL: https://wimsta.com
  baseurl_source: declared
  description: Formula registry (CC BY 4.0)
  name: WIMSTA Health Calculators API Registry API
  slug: wimsta-com-registry-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/wimsta-com/capabilities/wimsta-com-capability-edges.yml
  title: WIMSTA Health Calculators API Business Capability Map
  type: CapabilityMap
  url: capabilities/wimsta-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wimsta-com/agentic-access/wimsta-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wimsta-com-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/wimsta-com/mcp/wimsta-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wimsta-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wimsta-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wimsta-com/well-known/wimsta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wimsta-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/wimsta-com/integrations/wimsta-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wimsta-com-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/rules/wimsta-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wimsta-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/json-ld/wimsta-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wimsta-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wimsta-com/vocabulary/wimsta-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wimsta-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/data-model/wimsta-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wimsta-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/errors/wimsta-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wimsta-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wimsta-com/conformance/wimsta-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wimsta-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wimsta-com/llms/wimsta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wimsta-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wimsta-com/hosts/wimsta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wimsta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wimsta-com/vendors/wimsta-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wimsta-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wimsta-com/security/wimsta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wimsta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wimsta.com
- group: docs
  title: ''
  type: Documentation
  url: https://wimsta.com/tools/
- group: docs
  title: ''
  type: APIReference
  url: https://wimsta.com/tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://wimsta.com/tools/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wimsta.com/terms/
created: '2026-11-26'
description: WIMSTA offers a completely free, ad‑free food, body and training tracker that lets users log meals, workouts, water intake and body measurements. The platform generates honest range‑based reports and visualisations, avoiding precise but potentially misleading numbers. In addition to the diary, WIMSTA provides 21 health calculators that expose the underlying formulas for nutrition, fitness and health metrics, helping users understand the science behind their data and make informed lifestyle decisions.
image: https://wimsta.com/og-home.png
json_schemas:
- name: CalcResponse
  property_count: 10
  slug: wimsta-com-calc-response
- name: Formula
  property_count: 15
  slug: wimsta-com-formula
- name: Registry
  property_count: 7
  slug: wimsta-com-registry
jsonld:
- class_count: 4
  name: Wimsta Com Context
  property_count: 28
  slug: wimsta-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at wimsta.com.
  name: WIMSTA Health Calculators API MCP Server
  slug: wimsta-com-mcp-yml
modified: '2026-12-06'
name: WIMSTA Health Calculators API
nav: Providers
network: true
overview: 'WIMSTA Health Calculators API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Calculation API, Registry API, and 1 more. Tagged areas include Health, Nutrition, Fitness, Calculator, and Free.


  The WIMSTA Health Calculators API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WIMSTA Health Calculators API''s developer surface includes documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: WIMSTA Health Calculators API API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 7
  slug: wimsta-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 12.1
      score: 7.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 68.4
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: WIMSTA Health Calculators API Domain Security
  slug: wimsta-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: wimsta-com-calc-batch
  slug: wimsta-com-calc-batch
  url: https://artifacts.apis.io/wimsta-com/skills/wimsta-com-calc-batch.md
slug: wimsta-com
tags:
- Health
- Nutrition
- Fitness
- Calculator
- Free
website: https://wimsta.com
---
