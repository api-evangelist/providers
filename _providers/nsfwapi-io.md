---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: NSFW API Agentic Access
  operation_count: 10
  slug: nsfwapi-io-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP. Without credentials it exposes read-only documentation tools; with a Bearer API key it adds tools to list models, quote, create and retrieve tasks, check the ba
  name: NSFW API MCP Server
  slug: nsfw-api-mcp
- baseURL: https://nsfwapi.io/api/v1
  baseurl_source: declared
  description: The Balance API from NSFW API, for balance.
  name: NSFW API Balance API
  slug: nsfwapi-io-balance-api
- baseURL: https://nsfwapi.io/api/v1
  baseurl_source: declared
  description: The Files API from NSFW API, for files.
  name: NSFW API Files API
  slug: nsfwapi-io-files-api
- baseURL: https://nsfwapi.io/api/v1
  baseurl_source: declared
  description: The Models API from NSFW API, for models.
  name: NSFW API Models API
  slug: nsfwapi-io-models-api
- baseURL: https://nsfwapi.io/api/v1
  baseurl_source: declared
  description: The Tasks API from NSFW API, for tasks.
  name: NSFW API Tasks API
  slug: nsfwapi-io-tasks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Nsfwapi Io Webhooks
  slug: nsfwapi-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nsfwapi-io/agentic-access/nsfwapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nsfwapi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nsfwapi-io/rate-limits/nsfwapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nsfwapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nsfwapi-io/plans/nsfwapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nsfwapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/rules/nsfwapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nsfwapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/json-ld/nsfwapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nsfwapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/vocabulary/nsfwapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nsfwapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nsfwapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/asyncapi/nsfwapi-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nsfwapi-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/data-model/nsfwapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nsfwapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/conventions/nsfwapi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nsfwapi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/conventions/nsfwapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nsfwapi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/lifecycle/nsfwapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nsfwapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/errors/nsfwapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nsfwapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nsfwapi-io/conformance/nsfwapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nsfwapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nsfwapi-io/llms/nsfwapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nsfwapi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nsfwapi-io/mcp/nsfwapi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nsfwapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nsfwapi-io/mcp/nsfwapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nsfwapi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nsfwapi-io/hosts/nsfwapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nsfwapi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nsfwapi-io/integrations/nsfwapi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nsfwapi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nsfwapi-io/vendors/nsfwapi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nsfwapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nsfwapi-io/packages/nsfwapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nsfwapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nsfwapi-io/packages/nsfwapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/nsfwapi-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://nsfwapi.io/dashboard/webhooks
- group: start
  title: ''
  type: Sandbox
  url: https://nsfwapi.io/dashboard/playground
- group: auth
  href: https://artifacts.apis.io/nsfwapi-io/authentication/nsfwapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nsfwapi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nsfwapi-io/security/nsfwapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nsfwapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nsfwapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nsfwapi.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nsfwapi.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nsfwapi.io/docs/api/create-task
- group: company
  title: ''
  type: Blog
  url: https://nsfwapi.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nsfwapi
- group: start
  title: ''
  type: Login
  url: https://nsfwapi.io/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://nsfwapi.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nsfwapi.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nsfwapi.io/legal/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nsfwapi.io/legal/privacy
created: '2026-12-25'
description: NSFW API (nsfwapi.io) is an uncensored AI image, image-editing and video generation API platform. Hosted image and video models (Seedream, Seedance, Wan) sit behind a single asynchronous POST /api/v1/tasks contract with Bearer API keys, pay-per-call USD pricing funded by cryptocurrency top-ups, automatic refunds on failed tasks, Idempotency-Key replay protection, HMAC-signed webhooks, a file upload API, an OpenAPI 3.1 description, llms.txt docs and a remote MCP server.
image: https://nsfwapi.io/preview.png
json_schemas:
- name: Input_seedance_2_0_fast
  property_count: 12
  slug: nsfwapi-io-input-seedance-2-0-fast
- name: Input_seedance_2_0
  property_count: 12
  slug: nsfwapi-io-input-seedance-2-0
- name: Input_seedance_2_5
  property_count: 16
  slug: nsfwapi-io-input-seedance-2-5
- name: Input_wan_3_0_prime
  property_count: 15
  slug: nsfwapi-io-input-wan-3-0-prime
- name: Input_wan_3_0
  property_count: 15
  slug: nsfwapi-io-input-wan-3-0
- name: Task
  property_count: 10
  slug: nsfwapi-io-task
jsonld:
- class_count: 18
  name: Nsfwapi Io Context
  property_count: 60
  slug: nsfwapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at nsfwapi.io over streamable HTTP requiring an API key; 14 tools listed.
  name: NSFW API MCP Server
  slug: nsfwapi
modified: '2026-12-25'
name: NSFW API
nav: Providers
network: true
overview: 'NSFW API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Balance API, Files API, Models API, and 2 more. Tagged areas include Company, Artificial Intelligence, Image Generation, Video Generation, and Generative AI.


  The NSFW API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NSFW API''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: NSFW API Plans Pricing
  plan_count: 10
  slug: nsfwapi-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: NSFW API Rate Limits
  slug: nsfwapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: NSFW API API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 3
  slug: nsfwapi-io-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 17.9
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.33
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NSFW API Authentication
  slug: nsfwapi-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NSFW API Domain Security
  slug: nsfwapi-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: nsfwapi-io-edit-with-reference-file
  slug: nsfwapi-io-edit-with-reference-file
  url: https://artifacts.apis.io/nsfwapi-io/skills/nsfwapi-io-edit-with-reference-file.md
- name: nsfwapi-io-generate-media
  slug: nsfwapi-io-generate-media
  url: https://artifacts.apis.io/nsfwapi-io/skills/nsfwapi-io-generate-media.md
- name: nsfwapi-io-recover-lost-task
  slug: nsfwapi-io-recover-lost-task
  url: https://artifacts.apis.io/nsfwapi-io/skills/nsfwapi-io-recover-lost-task.md
slug: nsfwapi-io
tags:
- Company
- Artificial Intelligence
- Image Generation
- Video Generation
- Generative AI
- MCP
- Media
website: https://nsfwapi.io/
---
