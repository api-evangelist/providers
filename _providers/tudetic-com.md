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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tudela Trading S.L. Agentic Access
  operation_count: 3
  slug: tudetic-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://www.tudetic.com
  baseurl_source: declared
  description: The Compatibility API from Tudela Trading S.L., for compatibility.
  name: Tudela Trading S.L. Compatibility API
  slug: tudetic-com-compatibility-api
- baseURL: https://www.tudetic.com
  baseurl_source: declared
  description: The Products API from Tudela Trading S.L., for products.
  name: Tudela Trading S.L. Products API
  slug: tudetic-com-products-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/tudetic-com/capabilities/tudetic-com-capability-edges.yml
  title: Tudela Trading S.L. Business Capability Map
  type: CapabilityMap
  url: capabilities/tudetic-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tudetic-com/agentic-access/tudetic-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tudetic-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tudetic-com/rules/tudetic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tudetic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tudetic-com/json-ld/tudetic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tudetic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tudetic-com/vocabulary/tudetic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tudetic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tudetic-com/data-model/tudetic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tudetic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tudetic-com/errors/tudetic-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tudetic-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tudetic-com/conformance/tudetic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tudetic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tudetic-com/llms/tudetic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tudetic-com-llms.txt
- group: build
  href: https://artifacts.apis.io/tudetic-com/mcp/tudetic-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tudetic-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tudetic-com/mcp/tudetic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tudetic-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tudetic-com/hosts/tudetic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tudetic-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tudetic-com/security/tudetic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tudetic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tudetic.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tudetic.com/politica-de-privacidad
- group: company
  title: ''
  type: Blog
  url: https://www.tudetic.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.tudetic.com/contactenos
created: '2026-11-27'
description: Tudela Trading S.L. operates a group of specialized online stores offering spare parts and accessories for motorcycles, bicycles, cars, and scuba diving, as well as leisure, home, and technology products. Founded in 2008 in Tudela, Navarra, the company runs its own warehouse and logistics, serving customers across Spain and worldwide with real-time inventory connected to an ERP system.
image: https://www.tudetic.com/tudetic.jpg
jsonld:
- class_count: 3
  name: Tudetic Com Context
  property_count: 24
  slug: tudetic-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.tudetic.com.
  name: Tudela Trading S.L. MCP Server
  slug: tudetic-com-mcp-yml
modified: '2026-11-27'
name: Tudela Trading S.L.
nav: Providers
network: true
overview: 'Tudela Trading S.L. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Compatibility API and Products API. Tagged areas include E-Commerce, Retail, Spare Parts, Spain, and Logistics.


  The Tudela Trading S.L. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tudela Trading S.L.''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Tudela Trading S.L. API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: tudetic-com-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 1.2
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Tudela Trading S.L. Domain Security
  slug: tudetic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tudetic-com
tags:
- E-Commerce
- Retail
- Spare Parts
- Spain
- Logistics
website: https://www.tudetic.com/
---
