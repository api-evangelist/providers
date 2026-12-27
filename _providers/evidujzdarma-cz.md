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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: EvidujZdarma Agentic Access
  operation_count: 12
  slug: evidujzdarma-cz-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://evidujzdarma.cz/api
  baseurl_source: declared
  description: The Account API from EvidujZdarma — 1 operation(s) for account.
  name: EvidujZdarma Account API
  slug: evidujzdarma-cz-account-api
- baseURL: https://evidujzdarma.cz/api
  baseurl_source: declared
  description: The Closings API from EvidujZdarma — 1 operation(s) for closings.
  name: EvidujZdarma Closings API
  slug: evidujzdarma-cz-closings-api
- baseURL: https://evidujzdarma.cz/api
  baseurl_source: declared
  description: The Oauth API from EvidujZdarma — 1 operation(s) for oauth.
  name: EvidujZdarma OAuth API
  slug: evidujzdarma-cz-oauth-api
- baseURL: https://evidujzdarma.cz/api
  baseurl_source: declared
  description: The Sales API from EvidujZdarma — 3 operation(s) for sales.
  name: EvidujZdarma Sales API
  slug: evidujzdarma-cz-sales-api
- baseURL: https://evidujzdarma.cz/api
  baseurl_source: declared
  description: The Units API from EvidujZdarma — 1 operation(s) for units.
  name: EvidujZdarma Units API
  slug: evidujzdarma-cz-units-api
- baseURL: https://evidujzdarma.cz/api
  baseurl_source: declared
  description: The Webhooks API from EvidujZdarma — 3 operation(s) for webhooks.
  name: EvidujZdarma Webhooks API
  slug: evidujzdarma-cz-webhooks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/evidujzdarma-cz/capabilities/evidujzdarma-cz-capability-edges.yml
  title: EvidujZdarma Business Capability Map
  type: CapabilityMap
  url: capabilities/evidujzdarma-cz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evidujzdarma-cz/agentic-access/evidujzdarma-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evidujzdarma-cz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/evidujzdarma-cz/rules/evidujzdarma-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/evidujzdarma-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/evidujzdarma-cz/json-ld/evidujzdarma-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evidujzdarma-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/evidujzdarma-cz/vocabulary/evidujzdarma-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evidujzdarma-cz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evidujzdarma-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evidujzdarma-cz/data-model/evidujzdarma-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evidujzdarma-cz-data-model.yml
- group: design
  href: https://artifacts.apis.io/evidujzdarma-cz/errors/evidujzdarma-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evidujzdarma-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evidujzdarma-cz/conformance/evidujzdarma-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evidujzdarma-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evidujzdarma-cz/llms/evidujzdarma-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evidujzdarma-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/evidujzdarma-cz/mcp/evidujzdarma-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evidujzdarma-cz-mcp.yml
- group: other
  href: https://artifacts.apis.io/evidujzdarma-cz/hosts/evidujzdarma-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evidujzdarma-cz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/evidujzdarma-cz/authentication/evidujzdarma-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evidujzdarma-cz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evidujzdarma-cz/security/evidujzdarma-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evidujzdarma-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evidujzdarma.cz/
- group: docs
  title: ''
  type: Documentation
  url: https://evidujzdarma.cz/api-docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://evidujzdarma.cz/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://evidujzdarma.cz/navody
- group: operate
  title: ''
  type: Support
  url: https://evidujzdarma.cz/o-nas
- group: commercial
  title: ''
  type: Pricing
  url: https://evidujzdarma.cz/cenik
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evidujzdarma.cz/podminky
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evidujzdarma.cz/ochrana-osobnich-udaju
created: '2026-11-07'
description: EvidujZdarma is an independent Czech service offering free electronic evidence of sales (EET) 2.0 tools, tutorials, and a REST API for small businesses. It provides a no‑cost cash register, ICO checks, and integration via its public EET API, aiming to simplify tax reporting without state affiliation.
image: https://evidujzdarma.cz/opengraph-image
json_schemas:
- name: Account
  property_count: 5
  slug: evidujzdarma-cz-account
- name: Closings
  property_count: 1
  slug: evidujzdarma-cz-closings
- name: SaleStatusV1
  property_count: 13
  slug: evidujzdarma-cz-sale-status-v1
- name: SalesList
  property_count: 2
  slug: evidujzdarma-cz-sales-list
- name: SalesRequest
  property_count: 1
  slug: evidujzdarma-cz-sales-request
- name: SalesResult
  property_count: 1
  slug: evidujzdarma-cz-sales-result
- name: Units
  property_count: 1
  slug: evidujzdarma-cz-units
- name: WebhookCreate
  property_count: 2
  slug: evidujzdarma-cz-webhook-create
- name: WebhookCreated
  property_count: 7
  slug: evidujzdarma-cz-webhook-created
- name: Webhook
  property_count: 6
  slug: evidujzdarma-cz-webhook
jsonld:
- class_count: 15
  name: Evidujzdarma Cz Context
  property_count: 49
  slug: evidujzdarma-cz-context
layout: provider
mcp_servers:
- description: Remote MCP server at evidujzdarma.cz.
  name: EvidujZdarma MCP Server
  slug: evidujzdarma-cz-mcp-yml
modified: '2026-11-07'
name: EvidujZdarma
nav: Providers
network: true
overview: 'EvidujZdarma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Closings API, OAuth API, and 3 more. Tagged areas include Finance, Czech Republic, and EET.


  The EvidujZdarma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EvidujZdarma''s developer surface includes authentication, documentation, getting-started guide, support, pricing, and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: EvidujZdarma API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: evidujzdarma-cz-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 48.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EvidujZdarma Authentication
  slug: evidujzdarma-cz-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EvidujZdarma Domain Security
  slug: evidujzdarma-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: evidujzdarma-cz-create-sale
  slug: evidujzdarma-cz-create-sale
  url: https://artifacts.apis.io/evidujzdarma-cz/skills/evidujzdarma-cz-create-sale.md
slug: evidujzdarma-cz
tags:
- Finance
- Czech Republic
- EET
website: https://evidujzdarma.cz/
---
