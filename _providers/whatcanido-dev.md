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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Whatcanido platform enabling AI agents to perform business tasks.
  name: Whatcanido API
  slug: whatcanido-api
- baseURL: https://www.whatcanido.dev
  baseurl_source: declared
  description: Whatcanido API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Whatcanido API
  slug: whatcanido-dev-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/whatcanido-dev/capabilities/whatcanido-dev-capability-edges.yml
  title: Whatcanido Business Capability Map
  type: CapabilityMap
  url: capabilities/whatcanido-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/whatcanido-dev/plans/whatcanido-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whatcanido-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whatcanido-dev/rules/whatcanido-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/whatcanido-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/whatcanido-dev/json-ld/whatcanido-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whatcanido-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/whatcanido-dev/vocabulary/whatcanido-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whatcanido-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/whatcanido-dev/data-model/whatcanido-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whatcanido-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/whatcanido-dev/conformance/whatcanido-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whatcanido-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whatcanido-dev/llms/whatcanido-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatcanido-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/whatcanido-dev/mcp/whatcanido-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whatcanido-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/whatcanido-dev/hosts/whatcanido-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatcanido-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatcanido-dev/vendors/whatcanido-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatcanido-dev-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://whatcanido.dev/crm/signup
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.whatcanido.dev/changelog
- group: auth
  href: https://artifacts.apis.io/whatcanido-dev/security/whatcanido-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatcanido-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatcanido.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.whatcanido.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.whatcanido.dev/spec/action-grammar
- group: docs
  title: ''
  type: APIReference
  url: https://www.whatcanido.dev/api/capabilities/manifest.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.whatcanido.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.whatcanido.dev/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.whatcanido.dev/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.whatcanido.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whatcanido.dev/privacy
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but provide no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.whatcanido.dev/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Whatcanido provides software platforms that enable AI agents to perform business tasks such as booking, CRM, lead capture, and project management. The suite offers modular products with transparent pricing, a typed capability layer for agents, and a focus on reducing UI friction for automated workflows. It targets small businesses and agencies seeking to integrate AI-driven automation into their operations.
image: https://whatcanido.dev/opengraph-image?2cc68e04e23e623b
json_schemas:
- name: GetApiAamIdReputation9F3CE1Response
  property_count: 7
  slug: whatcanido-dev-get-api-aam-id-reputation9-f3-ce1-response
- name: GetApiBPersonalReadingLogListBooksResponse
  property_count: 3
  slug: whatcanido-dev-get-api-bpersonal-reading-log-list-books-response
- name: GetApiBTadeasReadsListBooksResponse
  property_count: 3
  slug: whatcanido-dev-get-api-btadeas-reads-list-books-response
- name: PostApiActionsSubmitRequest
  property_count: 3
  slug: whatcanido-dev-post-api-actions-submit-request
- name: PostApiBTadeasReadsTipTheCuratorResponse
  property_count: 3
  slug: whatcanido-dev-post-api-btadeas-reads-tip-the-curator-response
- name: PostApiMcpRequest
  property_count: 4
  slug: whatcanido-dev-post-api-mcp-request
jsonld:
- class_count: 8
  name: Whatcanido Dev Context
  property_count: 20
  slug: whatcanido-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.whatcanido.dev.
  name: Whatcanido MCP Server
  slug: whatcanido-dev-mcp-yml
modified: '2026-11-28'
name: Whatcanido
nav: Providers
network: true
overview: 'Whatcanido is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Software-as-a-Service, Small Business, and Agents.


  The Whatcanido catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whatcanido''s developer surface includes signup flow, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Whatcanido Plans Pricing
  plan_count: 11
  slug: whatcanido-dev-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Whatcanido API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: whatcanido-dev-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 37.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Whatcanido Domain Security
  slug: whatcanido-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: whatcanido-dev
tags:
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Small Business
- Agents
website: https://whatcanido.dev/
---
