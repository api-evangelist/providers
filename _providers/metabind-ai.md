---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: metabind-ai Agentic Access
  operation_count: 3
  slug: metabind-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Rendering-first GraphQL API for content delivery.
  name: GraphQL API
  slug: graphql-api
- baseURL: http://sandbox.mintlify.com
  baseurl_source: declared
  description: A sample API that uses a plant store as an example to demonstrate features in the OpenAPI specification
  name: OpenAPI Plant Store Bindjs API
  slug: openapi-plant-store-bindjs-api
artifact_total: 14
asyncapis:
- description: ''
  name: Metabind Ai Webhooks
  slug: metabind-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/metabind-ai/mcp/metabind-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/metabind-ai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/metabind-ai/plans/metabind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metabind-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/rules/metabind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/metabind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/json-ld/metabind-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/metabind-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/metabind-ai/vocabulary/metabind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/metabind-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/asyncapi/metabind-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/metabind-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/data-model/metabind-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metabind-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/components/metabind-ai-components.yml
  title: ''
  type: Components
  url: components/metabind-ai-components.yml
- group: build
  href: https://artifacts.apis.io/metabind-ai/cli/metabind-ai-cli.yml
  title: ''
  type: CLI
  url: cli/metabind-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/conventions/metabind-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metabind-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/metabind-ai/authentication/metabind-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metabind-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/errors/metabind-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metabind-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metabind-ai/conformance/metabind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metabind-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metabind-ai/llms/metabind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metabind-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/metabind-ai/a2a/metabind-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/metabind-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/metabind-ai/mcp/metabind-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/metabind-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metabind-ai/well-known/metabind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metabind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/metabind-ai/hosts/metabind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metabind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/metabind-ai/vendors/metabind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metabind-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/metabind-ai/packages/metabind-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/metabind-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/metabind-ai/packages/metabind-ai-packages.yml
  title: ''
  type: Packages
  url: packages/metabind-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/metabind-ai/security/metabind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metabind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metabind.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.metabind.ai/developer
- group: docs
  title: ''
  type: Documentation
  url: https://www.metabind.ai/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.metabind.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.metabind.ai/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.metabind.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.metabind.ai/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.metabind.ai/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metabind.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.metabind.ai/signup
- group: start
  title: ''
  type: Login
  url: https://www.metabind.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metabind.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metabind.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.metabind.ai/postman
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metabindai
created: '2026-10-30'
description: Metabind AI provides a platform for building and deploying AI agents that can interact with users through interactive charts, tables, and forms. Their MCP (Metabind Connect Platform) enables agents to run in any brand environment, integrate with Claude, ChatGPT, and other large language models, and be embedded in native applications. The service offers a developer portal, comprehensive documentation, API reference, quickstart guides, pricing plans, and open-source SDKs. Metabind focuses on simplifying the creation of AI‑driven user interfaces and supports seamless integration across multiple MCP hosts.
finops:
- has_sources: true
  method: derived
  name: metabind-ai Finops
  primary_unit: ''
  service_category: ''
  slug: metabind-ai-finops
  template: true
image: https://www.metabind.ai/metabind-favicon-512x512.png
json_schemas:
- name: NewPlant
  property_count: 3
  slug: metabind-ai-new-plant
- name: Plant
  property_count: 2
  slug: metabind-ai-plant
jsonld:
- class_count: 2
  name: Metabind Ai Context
  property_count: 4
  slug: metabind-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.metabind.ai.
  name: metabind-ai MCP Server
  slug: metabind-ai-mcp-yml
modified: '2026-10-30'
name: metabind-ai
nav: Providers
network: true
overview: 'metabind-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including OpenAPI Plant Store Bindjs API, and 1 more. Tagged areas include Company, Artificial Intelligence, MCP, Agents, and Platform.


  The metabind-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  metabind-ai''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: metabind-ai Plans Pricing
  plan_count: 4
  slug: metabind-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: metabind-ai API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: metabind-ai-rules
scopes:
- name: metabind-ai Scopes
  scope_count: 0
  slug: metabind-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.21
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metabind-ai/metabind-ai-2026-11-03T135555.png
security:
- kind: authentication
  name: metabind-ai Authentication
  slug: metabind-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: metabind-ai Domain Security
  slug: metabind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metabind-ai
tags:
- Company
- Artificial Intelligence
- MCP
- Agents
- Platform
- Integration
website: https://www.metabind.ai/
---
