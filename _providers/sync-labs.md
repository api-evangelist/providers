---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sync Labs Agentic Access
  operation_count: 10
  slug: sync-labs-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 2
apis:
- description: Official Python SDK for integrating the Sync Labs lip-sync API into Python applications. Supports Python 3.8+. Install via pip install syncsdk.
  name: Sync Labs Python SDK
  slug: sync-labs-python-sdk
- description: Official TypeScript/Node.js SDK for integrating the Sync Labs API. Supports Node.js 18+. Install via npm install @sync.so/sdk.
  name: Sync Labs TypeScript SDK
  slug: sync-labs-typescript-sdk
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Uploaded asset management
  name: Sync Labs Assets API
  slug: sync-labs-assets-api
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Batch processing multiple videos
  name: Sync Labs Batch API
  slug: sync-labs-batch-api
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Lip-sync video generation operations
  name: Sync Labs Generate API
  slug: sync-labs-generate-api
- baseURL: https://api.sync.so/v2
  baseurl_source: declared
  description: Available AI model listing
  name: Sync Labs Models API
  slug: sync-labs-models-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Account API from Sync Labs, for account.
  name: Sync Labs Account API
  slug: sync-labs-account-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Analytics API from Sync Labs, for analytics.
  name: Sync Labs Analytics API
  slug: sync-labs-analytics-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Asset analysis API from Sync Labs, for asset analysis.
  name: Sync Labs Asset analysis API
  slug: sync-labs-asset-analysis-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Audio trims API from Sync Labs, for audio trims.
  name: Sync Labs Audio trims API
  slug: sync-labs-audio-trims-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Billing API from Sync Labs, for billing.
  name: Sync Labs Billing API
  slug: sync-labs-billing-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Dialogue Edits API from Sync Labs, for dialogue edits.
  name: Sync Labs Dialogue Edits API
  slug: sync-labs-dialogue-edits-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Dubbing API from Sync Labs, for dubbing.
  name: Sync Labs Dubbing API
  slug: sync-labs-dubbing-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Dubbing drafts API from Sync Labs, for dubbing drafts.
  name: Sync Labs Dubbing drafts API
  slug: sync-labs-dubbing-drafts-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Errors API from Sync Labs, for errors.
  name: Sync Labs Errors API
  slug: sync-labs-errors-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Feedback API from Sync Labs, for feedback.
  name: Sync Labs Feedback API
  slug: sync-labs-feedback-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Generation Health API from Sync Labs, for generation health.
  name: Sync Labs Generation Health API
  slug: sync-labs-generation-health-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Generations API from Sync Labs, for generations.
  name: Sync Labs Generations API
  slug: sync-labs-generations-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Invitations API from Sync Labs, for invitations.
  name: Sync Labs Invitations API
  slug: sync-labs-invitations-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Organizations API from Sync Labs, for organizations.
  name: Sync Labs Organizations API
  slug: sync-labs-organizations-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Projects API from Sync Labs, for projects.
  name: Sync Labs Projects API
  slug: sync-labs-projects-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Reviewed dubbing API from Sync Labs, for reviewed dubbing.
  name: Sync Labs Reviewed dubbing API
  slug: sync-labs-reviewed-dubbing-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Text-to-Speech API from Sync Labs, for text-to-speech.
  name: Sync Labs Text To Speech API
  slug: sync-labs-text-to-speech-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Transcriptions API from Sync Labs, for transcriptions.
  name: Sync Labs Transcriptions API
  slug: sync-labs-transcriptions-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Usage API from Sync Labs, for usage.
  name: Sync Labs Usage API
  slug: sync-labs-usage-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Voices API from Sync Labs, for voices.
  name: Sync Labs Voices API
  slug: sync-labs-voices-api
- baseURL: https://api.sync.so
  baseurl_source: declared
  description: The Health Check API from Sync Labs, for health check.
  name: Sync Labs Health Check API
  slug: sync-labs-health-check-api
artifact_total: 58
asyncapis:
- description: ''
  name: Sync Labs Webhooks
  slug: sync-labs-webhooks
collections:
- collection_type: open
  name: Sync Labs Assets API
  slug: open-sync-labs-assets-api
- collection_type: open
  name: Sync Labs Assets Batch API
  slug: open-sync-labs-batch-api
- collection_type: open
  name: Sync Labs Assets Generate API
  slug: open-sync-labs-generate-api
- collection_type: open
  name: Sync Labs Assets Models API
  slug: open-sync-labs-models-api
- collection_type: open
  name: Sync Labs API
  slug: open-sync-labs
common:
- group: design
  href: https://artifacts.apis.io/sync-labs/asyncapi/sync-labs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sync-labs-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/conventions/sync-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sync-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/conventions/sync-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sync-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/rules/sync-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/sync-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/rules/sync-labs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sync-labs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/json-ld/sync-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sync-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/sync-labs/vocabulary/sync-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sync-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sync-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/data-model/sync-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sync-labs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sync-labs/changelog/sync-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sync-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/errors/sync-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sync-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sync-labs/conformance/sync-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sync-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sync-labs/llms/sync-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sync-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/sync-labs/mcp/sync-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sync-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sync-labs/well-known/sync-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sync-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/sync-labs/hosts/sync-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sync-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/sync-labs/integrations/sync-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sync-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sync-labs/vendors/sync-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sync-labs-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sync.so/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sync.so/terms
- group: operate
  title: ''
  type: Support
  url: https://support.sync.so/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sync.so/privacy
- group: start
  title: ''
  type: Login
  url: https://sync.so/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.sync.so/
- group: operate
  title: ''
  type: ChangeLog
  url: https://sync.so/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://sync.so/docs/api-reference/api-overview
- group: commercial
  href: https://artifacts.apis.io/sync-labs/plans/sync-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sync-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sync-labs/rate-limits/sync-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sync-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sync-labs/finops/sync-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/sync-labs-finops.yml
- group: other
  href: https://artifacts.apis.io/sync-labs/capabilities/sync-labs-capability-edges.yml
  title: Sync Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/sync-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sync-labs/agentic-access/sync-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sync-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sync-labs/security/sync-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sync-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sync-labs/authentication/sync-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sync-labs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synchronicity-labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synclabs-ai
- group: company
  title: ''
  type: Website
  url: https://sync.so
- group: docs
  title: ''
  type: Documentation
  url: https://sync.so/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://sync.so/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://sync.so/pricing
- group: auth
  title: ''
  type: API Keys
  url: https://sync.so/settings/api-keys
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@sync.so
- group: other
  title: ''
  type: Y Combinator
  url: https://www.ycombinator.com/companies/sync-2
- group: agent
  title: ''
  type: LlmsText
  url: https://sync.so/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://sync.so/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/synchronicity-labs/skills
created: '2026-05-03'
description: Sync Labs (sync.so) provides a suite of studio-grade AI lip-sync and visual dubbing APIs. Their technology synchronizes video lip movements with any audio track using state-of-the-art models, enabling professional video dubbing, content localization, and personalized video generation at scale. Models include sync-3, lipsync-2-pro, lipsync-2, lipsync-1.9, and react-1, with support for batch processing (up to 500 videos), webhooks, Python and TypeScript SDKs, Adobe Premiere plugin, and ComfyUI integration. Backed by Y Combinator.
examples:
- key_count: 6
  name: Sync Labs Create Generation Example
  slug: sync-labs-create-generation-example
finops:
- has_sources: true
  method: generated
  name: Sync Labs Finops
  primary_unit: ''
  service_category: AI Infrastructure / Media Generation
  slug: sync-labs-finops
  template: false
image: https://sync.so/favicon.ico
json_schemas:
- name: AccountOverviewDto
  property_count: 14
  slug: sync-labs-account-overview-dto
- name: BatchRequest
  property_count: 2
  slug: sync-labs-batch-request
- name: BatchResponse
  property_count: 8
  slug: sync-labs-batch-response
- name: DialogueEditJobDto
  property_count: 20
  slug: sync-labs-dialogue-edit-job-dto
- name: GenerationDto
  property_count: 32
  slug: sync-labs-generation-dto
- name: GenerationRequest
  property_count: 9
  slug: sync-labs-generation-request
- name: GenerationResponse
  property_count: 9
  slug: sync-labs-generation-response
- name: Sync Labs Generation
  property_count: 9
  slug: sync-labs-generation
- name: Model
  property_count: 7
  slug: sync-labs-model
- name: PaginatedProjectsResponseDto
  property_count: 2
  slug: sync-labs-paginated-projects-response-dto
- name: ProjectDto
  property_count: 13
  slug: sync-labs-project-dto
- name: ReviewProductionDto
  property_count: 14
  slug: sync-labs-review-production-dto
json_structures:
- name: Sync Labs Generation Structure
  property_count: 0
  slug: sync-labs-generation-structure
jsonld:
- class_count: 0
  name: Sync Labs Context
  property_count: 22
  slug: sync-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sync.so over HTTP.
  name: Sync Labs MCP Server
  slug: sync-labs
modified: '2026-05-19'
name: Sync Labs
nav: Providers
network: true
overview: 'Sync Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Assets API, Batch API, Generate API, and 24 more. Tagged areas include Artificial Intelligence, Content Localization, Dubbing, Lip Sync, and Media.


  The Sync Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Sync Labs'' developer surface includes changelog, support, API reference, authentication, documentation, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: Sync Labs Plans Pricing
  plan_count: 5
  slug: sync-labs-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 7
  name: Sync Labs Rate Limits
  slug: sync-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sync Labs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sync-labs-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Sync Labs API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 1
    info: 1
    warn: 5
  slug: sync-labs-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.94
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 69.5
    developer_ergonomics: 57.6
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sync-labs/sync-labs-2026-06-20T194835.png
security:
- kind: authentication
  name: Sync Labs Authentication
  slug: sync-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sync Labs Domain Security
  slug: sync-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: sync-labs-batch-create-and-monitor
  slug: sync-labs-batch-create-and-monitor
  url: https://artifacts.apis.io/sync-labs/skills/sync-labs-batch-create-and-monitor.md
slug: sync-labs
tags:
- Artificial Intelligence
- Content Localization
- Dubbing
- Lip Sync
- Media
- Video
- Visual AI
website: https://sync.so
---
