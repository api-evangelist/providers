---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Hashgrid Agentic Access
  operation_count: 17
  slug: hashgrid-ai-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server for Hashgrid Index, so an agent can list collections, write and refine judges, read results and manage items in a loop. Authenticated with the same bearer access key '
  name: Hashgrid Index MCP Server
  slug: hashgrid-index-mcp-server
- description: 'Hashgrid DNA is a search engine that learns from graded results: store items at keys, query, and grade results so later queries improve. Published as a Python client (hashgrid on PyPI) and a remote MC'
  name: Hashgrid DNA
  slug: hashgrid-dna
- baseURL: https://index.hashgrid.ai/api/v1
  baseurl_source: declared
  description: Sets of JSON items you can search, and their settings.
  name: Hashgrid Collections API
  slug: hashgrid-ai-collections-api
- baseURL: https://index.hashgrid.ai/api/v1
  baseurl_source: declared
  description: Who may read, write or delete a collection's items, and administer it.
  name: Hashgrid Grants API
  slug: hashgrid-ai-grants-api
- baseURL: https://index.hashgrid.ai/api/v1
  baseurl_source: declared
  description: The JSON objects in a collection, read and written one at a time.
  name: Hashgrid Items API
  slug: hashgrid-ai-items-api
- baseURL: https://index.hashgrid.ai/api/v1
  baseurl_source: declared
  description: 'A judge run over one collection: its ranking, best first, and one item''s result.'
  name: Hashgrid Queries API
  slug: hashgrid-ai-queries-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/hashgrid-ai/agentic-access/hashgrid-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hashgrid-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hashgrid-ai/rate-limits/hashgrid-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hashgrid-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hashgrid-ai/plans/hashgrid-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hashgrid-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/rules/hashgrid-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hashgrid-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/json-ld/hashgrid-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hashgrid-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/vocabulary/hashgrid-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hashgrid-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hashgrid-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/data-model/hashgrid-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hashgrid-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/conventions/hashgrid-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hashgrid-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/conventions/hashgrid-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hashgrid-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/hashgrid-ai/sandbox/hashgrid-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hashgrid-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/lifecycle/hashgrid-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hashgrid-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/errors/hashgrid-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hashgrid-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hashgrid-ai/conformance/hashgrid-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hashgrid-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/hashgrid-ai/mcp/hashgrid-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hashgrid-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/hashgrid-ai/hosts/hashgrid-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hashgrid-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hashgrid-ai/vendors/hashgrid-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hashgrid-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/hashgrid-ai/packages/hashgrid-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/hashgrid-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/hashgrid-ai/packages/hashgrid-ai-packages.yml
  title: ''
  type: Packages
  url: packages/hashgrid-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/hashgrid-ai/authentication/hashgrid-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hashgrid-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hashgrid-ai/security/hashgrid-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashgrid-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hashgrid.ai/
- group: company
  title: ''
  type: Blog
  url: https://hashgrid.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://index.hashgrid.ai/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://index.hashgrid.ai/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashgrid-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hashgrid.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hashgrid.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://index.hashgrid.ai/app
- group: commercial
  title: ''
  type: Pricing
  url: https://index.hashgrid.ai/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://index.hashgrid.ai/api/docs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hashgrid.ai/privacy
created: '2026-12-24'
description: 'Hashgrid (Hashgrid SRL, Suceava, Romania) builds search infrastructure for agents. Its main public product, Hashgrid Index, searches collections of JSON items by meaning: a caller writes a short ''judge'' in a subset of CEL that filters, regex-searches and asks model-answered questions about each item, and Index ranks the whole collection by the resulting score, reusing earlier answers so repeat queries get cheaper. Index is reachable through a REST API documented with a published OpenAPI 3.1 contract and through a remote MCP server; access is invite-only with a public read-only demo key. Hashgrid also publishes Hashgrid DNA, a search engine that learns from graded results, with a Python SDK on PyPI and a remote MCP server listed in the official MCP Registry.'
image: https://hashgrid.ai/og-image.png
json_schemas:
- name: CollectionNew
  property_count: 3
  slug: hashgrid-ai-collection-new
- name: CollectionOut
  property_count: 6
  slug: hashgrid-ai-collection-out
- name: GrantIn
  property_count: 3
  slug: hashgrid-ai-grant-in
- name: GrantOut
  property_count: 4
  slug: hashgrid-ai-grant-out
- name: QueryIn
  property_count: 5
  slug: hashgrid-ai-query-in
- name: ResultsPage
  property_count: 3
  slug: hashgrid-ai-results-page
jsonld:
- class_count: 14
  name: Hashgrid Ai Context
  property_count: 28
  slug: hashgrid-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at index.hashgrid.ai over streamable HTTP requiring an API key; 7 tools listed.
  name: Hashgrid MCP Server
  slug: index
- description: ''
  name: Hashgrid MCP Server
  slug: mcp
modified: '2026-12-24'
name: Hashgrid
nav: Providers
network: true
overview: 'Hashgrid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Collections API, Grants API, Items API, and 3 more. Tagged areas include Company, Search, Semantic Search, AI Agents, and MCP.


  The Hashgrid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hashgrid''s developer surface includes sandbox, authentication, engineering blog, documentation, API reference, pricing, getting-started guide, and 25 more developer resources.'
plans:
- name: Hashgrid Plans Pricing
  plan_count: 1
  slug: hashgrid-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Hashgrid Rate Limits
  slug: hashgrid-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Hashgrid API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: hashgrid-ai-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 57.6
    discoverability: 68.3
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Hashgrid Authentication
  slug: hashgrid-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hashgrid Domain Security
  slug: hashgrid-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: hashgrid-ai-manage-collection-items
  slug: hashgrid-ai-manage-collection-items
  url: https://artifacts.apis.io/hashgrid-ai/skills/hashgrid-ai-manage-collection-items.md
- name: hashgrid-ai-search-a-collection
  slug: hashgrid-ai-search-a-collection
  url: https://artifacts.apis.io/hashgrid-ai/skills/hashgrid-ai-search-a-collection.md
slug: hashgrid-ai
tags:
- Company
- Search
- Semantic Search
- AI Agents
- MCP
- LLM
- Data Processing
- Developer Tools
website: https://hashgrid.ai/
---
