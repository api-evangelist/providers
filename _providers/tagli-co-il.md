---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: TAGLI Semantic Commerce Agentic Access
  operation_count: 20
  slug: tagli-co-il-agentic-access
  summary_line: 20 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Machine-readable product catalog and single-product canonical contracts (BuyAction V2 / V3).
  name: TAGLI Semantic Commerce Catalog API
  slug: tagli-co-il-catalog-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Corporate identity, capabilities, and machine discovery endpoints.
  name: TAGLI Semantic Commerce Discovery API
  slug: tagli-co-il-discovery-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Fast machine search engine (v4.0) for resolving product IDs.
  name: TAGLI Semantic Commerce Search API
  slug: tagli-co-il-search-api
- description: 'The public WordPress REST API (wp-json) of the TAGLI Semantic Commerce website at tagli.co.il: the route index of the site''s content management system, catalogued as one site surface rather than as se'
  name: TAGLI Semantic Commerce Website (WordPress REST)
  slug: tagli-co-il-website-wordpress-rest
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/agentic-access/tagli-co-il-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tagli-co-il-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/rules/tagli-co-il-rules.yml
  title: ''
  type: Spectral
  url: rules/tagli-co-il-rules.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/json-ld/tagli-co-il-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tagli-co-il-context.jsonld
- group: design
  href: https://artifacts.apis.io/tagli-co-il/vocabulary/tagli-co-il-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tagli-co-il-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/data-model/tagli-co-il-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tagli-co-il-data-model.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/conventions/tagli-co-il-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tagli-co-il-conventions.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/conventions/tagli-co-il-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tagli-co-il-conventions.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/errors/tagli-co-il-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tagli-co-il-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/conformance/tagli-co-il-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tagli-co-il-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/llms/tagli-co-il-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tagli-co-il-llms.txt
- group: build
  href: https://artifacts.apis.io/tagli-co-il/mcp/tagli-co-il-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tagli-co-il-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/mcp/tagli-co-il-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tagli-co-il-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/well-known/tagli-co-il-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tagli-co-il-well-known.yml
- group: other
  href: https://artifacts.apis.io/tagli-co-il/hosts/tagli-co-il-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tagli-co-il-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://tagli.co.il/blog/
- group: auth
  href: https://artifacts.apis.io/tagli-co-il/authentication/tagli-co-il-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tagli-co-il-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tagli-co-il/security/tagli-co-il-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagli-co-il-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tagli.co.il
- group: docs
  title: ''
  type: Documentation
  url: https://tagli.co.il/ai-transparency/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tagli.co.il/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://tagli.co.il/customer-service/contact/
created: '2026-11-21'
description: TAGLI Semantic Commerce is an Israeli B2B e‑commerce platform that specializes in branded promotional products and corporate gifts. It offers a wide catalog of customizable items such as branded apparel, drinkware, office supplies, and seasonal gifts, enabling businesses to order personalized merchandise with free shipping across Israel. The service emphasizes fast delivery, tax‑inclusive pricing, and a user‑friendly online shop for bulk orders.
image: https://tagli.co.il/wp-content/uploads/2026/05/site-logo.png
json_schemas:
- name: AgentStatus
  property_count: 9
  slug: tagli-co-il-agent-status
- name: EstimateResponse
  property_count: 16
  slug: tagli-co-il-estimate-response
- name: McpManifest
  property_count: 14
  slug: tagli-co-il-mcp-manifest
- name: ProductCatalogResponse
  property_count: 11
  slug: tagli-co-il-product-catalog-response
- name: QuoteRequest
  property_count: 6
  slug: tagli-co-il-quote-request
- name: QuoteResponse
  property_count: 21
  slug: tagli-co-il-quote-response
jsonld:
- class_count: 32
  name: Tagli Co Il Context
  property_count: 145
  slug: tagli-co-il-context
layout: provider
mcp_servers:
- description: Remote MCP server at tagli.co.il.
  name: TAGLI Semantic Commerce MCP Server
  slug: tagli-co-il-mcp-yml
modified: '2026-11-21'
name: TAGLI Semantic Commerce
nav: Providers
network: true
overview: 'TAGLI Semantic Commerce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Discovery API, Search API, and 1 more. Tagged areas include Company, E-Commerce, Promotional Products, Israel, and B2B.


  The TAGLI Semantic Commerce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TAGLI Semantic Commerce''s developer surface includes engineering blog, authentication, documentation, and 19 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: TAGLI Semantic Commerce API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 8
  slug: tagli-co-il-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.62
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 26.8
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: platform-generated
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TAGLI Semantic Commerce Authentication
  slug: tagli-co-il-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: TAGLI Semantic Commerce Domain Security
  slug: tagli-co-il-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tagli-co-il
tags:
- Company
- E-Commerce
- Promotional Products
- Israel
- B2B
website: https://tagli.co.il
---
