---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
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
    agent_card: near-conformant
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: anthonyhunts-com Agentic Access
  operation_count: 7
  slug: anthonyhunts-com-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.anthonyhunts.com
  baseurl_source: declared
  description: The batch API from anthonyhunts-com — 1 operation(s) for batch.
  name: anthonyhunts-com Batch API
  slug: anthonyhunts-com-batch-api
- baseURL: https://www.anthonyhunts.com
  baseurl_source: declared
  conformant_ops: 1
  description: The contact API from anthonyhunts-com — 1 operation(s) for contact.
  name: anthonyhunts-com Contact API
  slug: anthonyhunts-com-contact-api
- baseURL: https://www.anthonyhunts.com
  baseurl_source: declared
  conformant_ops: 1
  description: The content API from anthonyhunts-com — 2 operation(s) for content.
  name: anthonyhunts-com Content API
  slug: anthonyhunts-com-content-api
- baseURL: https://www.anthonyhunts.com
  baseurl_source: declared
  conformant_ops: 1
  description: The pricing API from anthonyhunts-com — 1 operation(s) for pricing.
  name: anthonyhunts-com Pricing API
  slug: anthonyhunts-com-pricing-api
- baseURL: https://www.anthonyhunts.com
  baseurl_source: declared
  description: The search API from anthonyhunts-com — 1 operation(s) for search.
  name: anthonyhunts-com Search API
  slug: anthonyhunts-com-search-api
- baseURL: https://www.anthonyhunts.com
  baseurl_source: declared
  conformant_ops: 1
  description: The services API from anthonyhunts-com — 1 operation(s) for services.
  name: anthonyhunts-com Services API
  slug: anthonyhunts-com-services-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/anthonyhunts-com/agentic-access/anthonyhunts-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anthonyhunts-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/anthonyhunts-com/plans/anthonyhunts-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anthonyhunts-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anthonyhunts-com/rules/anthonyhunts-com-rules.yml
  title: ''
  type: Spectral
  url: rules/anthonyhunts-com-rules.yml
- group: design
  href: https://artifacts.apis.io/anthonyhunts-com/json-ld/anthonyhunts-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anthonyhunts-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/anthonyhunts-com/vocabulary/anthonyhunts-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anthonyhunts-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anthonyhunts-com/data-model/anthonyhunts-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anthonyhunts-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/anthonyhunts-com/errors/anthonyhunts-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anthonyhunts-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anthonyhunts-com/conformance/anthonyhunts-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anthonyhunts-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anthonyhunts-com/llms/anthonyhunts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anthonyhunts-com-llms.txt
- group: other
  href: https://artifacts.apis.io/anthonyhunts-com/a2a/anthonyhunts-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/anthonyhunts-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/anthonyhunts-com/mcp/anthonyhunts-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anthonyhunts-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anthonyhunts-com/mcp/anthonyhunts-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anthonyhunts-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anthonyhunts-com/well-known/anthonyhunts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anthonyhunts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/anthonyhunts-com/hosts/anthonyhunts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anthonyhunts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/anthonyhunts-com/vendors/anthonyhunts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anthonyhunts-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anthonyhunts.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anthonyhunts.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.anthonyhunts.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.anthonyhunts.com/developers
- group: auth
  href: https://artifacts.apis.io/anthonyhunts-com/security/anthonyhunts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anthonyhunts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anthonyhunts.com/
- group: other
  href: https://artifacts.apis.io/anthonyhunts-com/privacy/anthonyhunts-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anthonyhunts-com-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://anthonyhunts.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.anthonyhunts.com/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Anthony Hunt runs SHAART Agency, offering marketing and AI automation services in Puerto Rico and Texas. The company provides AI-driven sales pipelines, chatbot agents, automated workflows, and digital advertising solutions for Latin American businesses in the US. It maintains a blog with case studies, guides, and industry insights, and offers consulting, CRM integration, and custom AI agent development to improve lead generation and customer engagement.
image: https://www.anthonyhunts.com/anthony.png
json_schemas:
- name: AskRequest
  property_count: 4
  slug: anthonyhunts-com-ask-request
- name: AskResponse
  property_count: 4
  slug: anthonyhunts-com-ask-response
- name: BatchRequest
  property_count: 1
  slug: anthonyhunts-com-batch-request
- name: BatchResponse
  property_count: 1
  slug: anthonyhunts-com-batch-response
- name: CapabilityList
  property_count: 1
  slug: anthonyhunts-com-capability-list
- name: Contact
  property_count: 10
  slug: anthonyhunts-com-contact
- name: PostPage
  property_count: 3
  slug: anthonyhunts-com-post-page
- name: PricingResponse
  property_count: 4
  slug: anthonyhunts-com-pricing-response
jsonld:
- class_count: 12
  name: Anthonyhunts Com Context
  property_count: 47
  slug: anthonyhunts-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.anthonyhunts.com.
  name: anthonyhunts-com MCP Server
  slug: anthonyhunts-com-mcp-yml
modified: '2026-10-29'
name: anthonyhunts-com
nav: Providers
network: true
overview: 'anthonyhunts-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Batch API, Contact API, Content API, and 3 more. Tagged areas include Company, Marketing, Artificial Intelligence, Automation, and Latin America.


  The anthonyhunts-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  anthonyhunts-com''s developer surface includes pricing, engineering blog, API reference, and 21 more developer resources.'
plans:
- name: anthonyhunts-com Plans Pricing
  plan_count: 7
  slug: anthonyhunts-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: anthonyhunts-com API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: anthonyhunts-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.14
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 15.6
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anthonyhunts-com/anthonyhunts-com-2026-11-03T120855.png
security:
- kind: domain-security
  name: anthonyhunts-com Domain Security
  slug: anthonyhunts-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: anthonyhunts-com
tags:
- Company
- Marketing
- Artificial Intelligence
- Automation
- Latin America
- US
website: https://anthonyhunts.com/
---
