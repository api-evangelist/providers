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
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Nautilinks Agentic Access
  operation_count: 13
  slug: nautilinks-co-agentic-access
  summary_line: 13 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://nautilinks.co/api/v1/agent
  baseurl_source: declared
  description: Read-only projects and order-ready opportunity plans.
  name: Nautilinks AI visibility API
  slug: nautilinks-co-ai-visibility-api
- baseURL: https://nautilinks.co/api/v1/agent
  baseurl_source: declared
  description: Read-only placement discovery.
  name: Nautilinks Catalog API
  slug: nautilinks-co-catalog-api
- baseURL: https://nautilinks.co/api/v1/agent
  baseurl_source: declared
  description: Balance, order, quote, and delivery lifecycle.
  name: Nautilinks Commerce API
  slug: nautilinks-co-commerce-api
- baseURL: https://nautilinks.co/api/v1/agent
  baseurl_source: declared
  description: Signed order lifecycle notifications.
  name: Nautilinks Webhooks API
  slug: nautilinks-co-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Nautilinks Co Webhooks
  slug: nautilinks-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nautilinks-co/capabilities/nautilinks-co-capability-edges.yml
  title: Nautilinks Business Capability Map
  type: CapabilityMap
  url: capabilities/nautilinks-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nautilinks-co/agentic-access/nautilinks-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nautilinks-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/rules/nautilinks-co-rules.yml
  title: ''
  type: Spectral
  url: rules/nautilinks-co-rules.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/json-ld/nautilinks-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nautilinks-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/nautilinks-co/vocabulary/nautilinks-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nautilinks-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nautilinks-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/asyncapi/nautilinks-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nautilinks-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/data-model/nautilinks-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nautilinks-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/conventions/nautilinks-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nautilinks-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/conventions/nautilinks-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nautilinks-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/errors/nautilinks-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nautilinks-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nautilinks-co/conformance/nautilinks-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nautilinks-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nautilinks-co/llms/nautilinks-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nautilinks-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/nautilinks-co/mcp/nautilinks-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nautilinks-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nautilinks-co/well-known/nautilinks-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nautilinks-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/nautilinks-co/hosts/nautilinks-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nautilinks-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/nautilinks-co/vendors/nautilinks-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nautilinks-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nautilinks-co/authentication/nautilinks-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nautilinks-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nautilinks-co/security/nautilinks-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nautilinks-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nautilinks.co/
- group: docs
  title: ''
  type: Documentation
  url: https://nautilinks.co/fr/
- group: docs
  title: ''
  type: APIReference
  url: https://nautilinks.co/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nautilinks.co/fr/confidentialite/
- group: company
  title: ''
  type: Blog
  url: https://nautilinks.co/fr/blog/
- group: operate
  title: ''
  type: Contact
  url: https://nautilinks.co/fr/contact/
created: '2026-11-19'
description: 'Nautilinks provides affordable netlinking services with three pricing tiers: Plancton at €5, Corail at €15, and Nautilus at €30. The company offers cheap link building without intermediaries, includes writing, and avoids hidden quotes. It operates via its website offering a clear description of services and API access.'
image: https://nautilinks.co/og-default.jpg
json_schemas:
- name: CatalogResponse
  property_count: 7
  slug: nautilinks-co-catalog-response
- name: CreateOrderRequest
  property_count: 3
  slug: nautilinks-co-create-order-request
- name: CreateOrderResponse
  property_count: 15
  slug: nautilinks-co-create-order-response
- name: CreateWebhookRequest
  property_count: 2
  slug: nautilinks-co-create-webhook-request
- name: CreateWebhookResponse
  property_count: 7
  slug: nautilinks-co-create-webhook-response
- name: QuoteResponse
  property_count: 14
  slug: nautilinks-co-quote-response
jsonld:
- class_count: 31
  name: Nautilinks Co Context
  property_count: 91
  slug: nautilinks-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nautilinks.co.
  name: Nautilinks MCP Server
  slug: nautilinks-co-mcp-yml
modified: '2026-11-19'
name: Nautilinks
nav: Providers
network: true
overview: 'Nautilinks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including AI visibility API, Catalog API, Commerce API, and 1 more. Tagged areas include Netlinking, Backlinks, SEO, Digital-PR, and Link Building.


  The Nautilinks catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nautilinks'' developer surface includes authentication, documentation, API reference, engineering blog, and 21 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Nautilinks API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 3
    warn: 1
  slug: nautilinks-co-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nautilinks Authentication
  slug: nautilinks-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nautilinks Domain Security
  slug: nautilinks-co-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: nautilinks-co-agent
  slug: nautilinks-co-agent
  url: https://artifacts.apis.io/nautilinks-co/skills/nautilinks-co-agent.md
slug: nautilinks-co
tags:
- Netlinking
- Backlinks
- SEO
- Digital-PR
- Link Building
website: https://nautilinks.co/
---
