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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Steady Steel Agentic Access
  operation_count: 11
  slug: steadysteel-org-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.steadysteel.org/api/v1
  baseurl_source: declared
  description: The catalog API from Steady Steel — 4 operation(s) for catalog.
  name: Steady Steel Catalog API
  slug: steadysteel-org-catalog-api
- baseURL: https://www.steadysteel.org/api/v1
  baseurl_source: declared
  description: The handoffs API from Steady Steel — 2 operation(s) for handoffs.
  name: Steady Steel Handoffs API
  slug: steadysteel-org-handoffs-api
- baseURL: https://www.steadysteel.org/api/v1
  baseurl_source: declared
  description: The meta API from Steady Steel — 2 operation(s) for meta.
  name: Steady Steel Meta API
  slug: steadysteel-org-meta-api
- baseURL: https://www.steadysteel.org/api/v1
  baseurl_source: declared
  description: The quotes API from Steady Steel — 3 operation(s) for quotes.
  name: Steady Steel Quotes API
  slug: steadysteel-org-quotes-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/steadysteel-org/capabilities/steadysteel-org-capability-edges.yml
  title: Steady Steel Business Capability Map
  type: CapabilityMap
  url: capabilities/steadysteel-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/steadysteel-org/agentic-access/steadysteel-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steadysteel-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/steadysteel-org/rules/steadysteel-org-rules.yml
  title: ''
  type: Spectral
  url: rules/steadysteel-org-rules.yml
- group: design
  href: https://artifacts.apis.io/steadysteel-org/json-ld/steadysteel-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/steadysteel-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/steadysteel-org/vocabulary/steadysteel-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/steadysteel-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/steadysteel-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/steadysteel-org/data-model/steadysteel-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/steadysteel-org-data-model.yml
- group: auth
  href: https://artifacts.apis.io/steadysteel-org/security/steadysteel-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/steadysteel-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/steadysteel-org/errors/steadysteel-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/steadysteel-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/steadysteel-org/conformance/steadysteel-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steadysteel-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/steadysteel-org/llms/steadysteel-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steadysteel-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/steadysteel-org/mcp/steadysteel-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/steadysteel-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/steadysteel-org/well-known/steadysteel-org-steadysteel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadysteel-org-steadysteel-security.txt
- group: auth
  href: https://artifacts.apis.io/steadysteel-org/well-known/steadysteel-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadysteel-org-security.txt
- group: agent
  href: https://artifacts.apis.io/steadysteel-org/well-known/steadysteel-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steadysteel-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/steadysteel-org/hosts/steadysteel-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steadysteel-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.steadysteel.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.steadysteel.org/privacy
- group: start
  title: ''
  type: Login
  url: https://www.steadysteel.org/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.steadysteel.org/docs/api
- group: auth
  href: https://artifacts.apis.io/steadysteel-org/security/steadysteel-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/steadysteel-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steadysteel-org/security/steadysteel-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steadysteel-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.steadysteel.org/
created: '2026-11-25'
description: Steady Steel is a CWB‑certified steel fabrication company based in Newmarket, Ontario. It offers structural and miscellaneous steel, aluminum and stainless steel services including design, cutting, welding and installation across York Region and the Greater Toronto Area. The company has been operating since 2018 and serves both commercial and residential projects with a focus on quality and timely delivery.
image: https://www.steadysteel.org/static/images/og/og-winter-delivery-1200x630.jpg
json_schemas:
- name: Handoff
  property_count: 5
  slug: steadysteel-org-handoff
- name: OpenApiDocument
  property_count: 5
  slug: steadysteel-org-open-api-document
- name: Product
  property_count: 9
  slug: steadysteel-org-product
- name: Quote
  property_count: 15
  slug: steadysteel-org-quote
- name: RfqLinkRequest
  property_count: 4
  slug: steadysteel-org-rfq-link-request
- name: RfqLink
  property_count: 4
  slug: steadysteel-org-rfq-link
jsonld:
- class_count: 41
  name: Steadysteel Org Context
  property_count: 122
  slug: steadysteel-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.steadysteel.org.
  name: Steady Steel MCP Server
  slug: steadysteel-org-mcp-yml
modified: '2026-11-25'
name: Steady Steel
nav: Providers
network: true
overview: 'Steady Steel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Handoffs API, Meta API, and 1 more. Tagged areas include Steel, Fabrication, Manufacturing, Newmarket, and Ontario.


  The Steady Steel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Steady Steel''s developer surface includes API reference and 22 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Steady Steel API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 4
  slug: steadysteel-org-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 13.3
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Steady Steel Domain Security
  slug: steadysteel-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Steady Steel Vulnerability Disclosure
  slug: steadysteel-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: steadysteel-org-main
  slug: steadysteel-org-main
  url: https://artifacts.apis.io/steadysteel-org/skills/steadysteel-org-main.md
slug: steadysteel-org
tags:
- Steel
- Fabrication
- Manufacturing
- Newmarket
- Ontario
website: https://www.steadysteel.org/
---
