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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: OnDeck AI Agentic Access
  operation_count: 37
  slug: ondeck-ai-agentic-access
  summary_line: 37 operations · 18 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server hosted on the OnDeck docs site that exposes search and read-only retrieval tools over the OnDeck Vision API documentation, plus a documentation feedback tool. It d
  name: OnDeck Vision API Docs MCP Server
  slug: ondeck-vision-docs-mcp
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: Authentication and API tokens
  name: OnDeck AI Auth API
  slug: ondeck-ai-auth-api
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: Group inputs for multi-file queries
  name: OnDeck AI Collections API
  slug: ondeck-ai-collections-api
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: Provide feedback on results
  name: OnDeck AI Feedback API
  slug: ondeck-ai-feedback-api
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: Upload and manage video and image files
  name: OnDeck AI Inputs API
  slug: ondeck-ai-inputs-api
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: Organization management
  name: OnDeck AI Organizations API
  slug: ondeck-ai-organizations-api
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: Project organization and access control
  name: OnDeck AI Projects API
  slug: ondeck-ai-projects-api
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: Query inputs and collections for visual understanding
  name: OnDeck AI Queries API
  slug: ondeck-ai-queries-api
- baseURL: https://api.ondeckai.com/api/v1
  baseurl_source: declared
  description: User management and authentication
  name: OnDeck AI Users API
  slug: ondeck-ai-users-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/ondeck-ai/agentic-access/ondeck-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ondeck-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ondeck-ai/rules/ondeck-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ondeck-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ondeck-ai/json-ld/ondeck-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ondeck-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ondeck-ai/vocabulary/ondeck-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ondeck-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ondeck-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ondeck-ai/data-model/ondeck-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ondeck-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ondeck-ai/conventions/ondeck-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ondeck-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/ondeck-ai/lifecycle/ondeck-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ondeck-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ondeck-ai/errors/ondeck-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ondeck-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ondeck-ai/conformance/ondeck-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ondeck-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/ondeck-ai/overlays/ondeck-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ondeck-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ondeck-ai/llms/ondeck-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ondeck-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ondeck-ai/a2a/ondeck-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ondeck-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/ondeck-ai/mcp/ondeck-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ondeck-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ondeck-ai/mcp/ondeck-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ondeck-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ondeck-ai/well-known/ondeck-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ondeck-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ondeck-ai/hosts/ondeck-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ondeck-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ondeck-ai/vendors/ondeck-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ondeck-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ondeck-ai/authentication/ondeck-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ondeck-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ondeckai.com
- group: auth
  href: https://artifacts.apis.io/ondeck-ai/security/ondeck-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ondeck-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ondeckai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ondeckai.com/api-reference/inputs/list-inputs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ondeckai.com/quickstart
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ondeckai.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OnDeckAI
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ondeckai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ondeckai.com/tos
- group: operate
  title: ''
  type: Support
  url: mailto:support@ondeckai.com
- group: operate
  title: ''
  type: Contact
  url: https://cal.com/team/ondeck-ai/intro
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ondeckai/
- group: other
  title: ''
  type: X
  url: https://x.com/OnDeckAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ondeckai.com/privacy
created: '2026-12-23'
description: OnDeck AI is a Vancouver-based visual intelligence research company (Y Combinator backed) building Perception-0, a vision model harness for long-video understanding. Its OnDeck Vision API lets applications upload video and image Inputs through pre-signed URLs, group them into Collections, and run synchronous, asynchronous or background natural-language Queries against them, with organization, project, user and API-token management for multi-tenant access control.
image: https://ondeckai.com/preview.webp
json_schemas:
- name: BackgroundQuery
  property_count: 13
  slug: ondeck-ai-background-query
- name: CreateCollectionQueryRequest
  property_count: 3
  slug: ondeck-ai-create-collection-query-request
- name: CreateQueryRequest
  property_count: 5
  slug: ondeck-ai-create-query-request
- name: Input
  property_count: 10
  slug: ondeck-ai-input
- name: PreSignedUrlRequest
  property_count: 3
  slug: ondeck-ai-pre-signed-url-request
- name: Query
  property_count: 14
  slug: ondeck-ai-query
jsonld:
- class_count: 30
  name: Ondeck Ai Context
  property_count: 48
  slug: ondeck-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.ondeckai.com over streamable HTTP; 3 tools listed.
  name: OnDeck Vision API Docs MCP Server
  slug: ondeck-vision-api
modified: '2026-12-23'
name: OnDeck AI
nav: Providers
network: true
overview: 'OnDeck AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Collections API, Feedback API, and 6 more. Tagged areas include Company, Computer Vision, Video Analysis, Artificial Intelligence, and Visual Intelligence.


  The OnDeck AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OnDeck AI''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 28 more developer resources.'
plans:
- name: OnDeck AI Plans Pricing
  plan_count: 0
  slug: ondeck-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: OnDeck AI Rate Limits
  slug: ondeck-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: OnDeck AI API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 9
  slug: ondeck-ai-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.33
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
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
    score: 0.0
security:
- kind: authentication
  name: OnDeck AI Authentication
  slug: ondeck-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OnDeck AI Domain Security
  slug: ondeck-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: provision-service-account
  slug: ondeck-ai-provision-service-account
  url: https://artifacts.apis.io/ondeck-ai/skills/ondeck-ai-provision-service-account.md
- name: query-a-collection
  slug: ondeck-ai-query-a-collection
  url: https://artifacts.apis.io/ondeck-ai/skills/ondeck-ai-query-a-collection.md
- name: upload-and-query-video
  slug: ondeck-ai-upload-and-query-video
  url: https://artifacts.apis.io/ondeck-ai/skills/ondeck-ai-upload-and-query-video.md
slug: ondeck-ai
tags:
- Company
- Computer Vision
- Video Analysis
- Artificial Intelligence
- Visual Intelligence
- Machine Learning
- Defence
website: https://www.ondeckai.com
---
