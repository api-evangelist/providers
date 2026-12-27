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
  - sandbox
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Pinin Agentic Access
  operation_count: 23
  slug: pinin-ai-agentic-access
  summary_line: 23 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol endpoint (Streamable HTTP, stateless) that forwards a Pinin API key to the REST API and exposes restoration, job, download, cancel, account, usage and mode tools to AI cl
  name: Pinin MCP Server
  slug: pinin-mcp-server
- baseURL: https://pinin.ai/api/v1
  baseurl_source: declared
  description: 'The account behind the key: plan, credits and effective limits.'
  name: Pinin Account API
  slug: pinin-ai-account-api
- baseURL: https://pinin.ai/api/v1
  baseurl_source: declared
  description: Liveness, version and dependency status. No key required.
  name: Pinin Health API
  slug: pinin-ai-health-api
- baseURL: https://pinin.ai/api/v1
  baseurl_source: declared
  description: Create, rotate, edit and revoke API keys.
  name: Pinin Keys API
  slug: pinin-ai-keys-api
- baseURL: https://pinin.ai/api/v1
  baseurl_source: declared
  description: The restoration modes this plan can request.
  name: Pinin Modes API
  slug: pinin-ai-modes-api
- baseURL: https://pinin.ai/api/v1
  baseurl_source: declared
  description: Submit photos, follow jobs to completion, download the result.
  name: Pinin Restorations API
  slug: pinin-ai-restorations-api
- baseURL: https://pinin.ai/api/v1
  baseurl_source: declared
  description: Requests, errors, restorations and credits, by day and by key.
  name: Pinin Usage API
  slug: pinin-ai-usage-api
- baseURL: https://pinin.ai/api/v1
  baseurl_source: declared
  description: Endpoints that receive `restoration.completed` and `restoration.failed`.
  name: Pinin Webhooks API
  slug: pinin-ai-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Pinin Ai Webhooks
  slug: pinin-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/pinin-ai/asyncapi/pinin-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pinin-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pinin-ai/agentic-access/pinin-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinin-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pinin-ai/rate-limits/pinin-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinin-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinin-ai/plans/pinin-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinin-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinin-ai/rules/pinin-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pinin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pinin-ai/json-ld/pinin-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinin-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinin-ai/vocabulary/pinin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinin-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pinin-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pinin-ai/data-model/pinin-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinin-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pinin-ai/changelog/pinin-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pinin-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/pinin-ai/conventions/pinin-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pinin-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinin-ai/conventions/pinin-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinin-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/pinin-ai/sandbox/pinin-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pinin-ai-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://pinin.ai/developers/docs/#errors
- group: design
  href: https://artifacts.apis.io/pinin-ai/lifecycle/pinin-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pinin-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pinin-ai/errors/pinin-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinin-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinin-ai/conformance/pinin-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinin-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinin-ai/llms/pinin-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinin-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/pinin-ai/mcp/pinin-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pinin-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pinin-ai/mcp/pinin-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pinin-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/pinin-ai/hosts/pinin-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pinin-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/pinin-ai/integrations/pinin-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pinin-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pinin-ai/vendors/pinin-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pinin-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/pinin-ai/packages/pinin-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pinin-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pinin-ai/packages/pinin-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pinin-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/pinin-ai/authentication/pinin-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinin-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pinin-ai/security/pinin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinin.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pinin.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://pinin.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://pinin.ai/developers/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://pinin.ai/docs/category/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://pinin.ai/support/
- group: company
  title: ''
  type: Blog
  url: https://blog.pinin.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pinin-ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://pinin.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://pinin.ai/photo-restoration/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinin.ai/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinin.ai/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pinin.ai/changelog/
- group: company
  title: ''
  type: Newsroom
  url: https://pinin.ai/press/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pinin.ai/
- group: other
  title: ''
  type: Subprocessors
  url: https://pinin.ai/trust-subprocessors/
- group: other
  title: ''
  type: DataResidency
  url: https://pinin.ai/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pinin.ai/trust-subprocessors/
created: '2026-12-24'
description: Pinin is an AI photo restoration service, operated on EU infrastructure, that repairs, enhances, colorizes and upscales damaged, blurry, faded or old photographs. Beside the web app it runs a REST API at pinin.ai/api/v1 (scoped bearer keys, idempotent batch submits, signed webhooks, per-key rate limits and credit caps, a self-served OpenAPI 3.1 contract), a hosted Model Context Protocol server at pinin.ai/api/mcp with an npm stdio bridge, and n8n, Zapier and Make integrations. API access is billed in credits, one per restored photo.
image: https://assets.pinin.ai/cdn-cgi/image/width=1200,quality=80,format=auto/Pinin_Opengraph.png
json_schemas:
- name: Mode
  property_count: 3
  slug: pinin-ai-mode
- name: Scope
  property_count: 0
  slug: pinin-ai-scope
- name: WebhookEvent
  property_count: 0
  slug: pinin-ai-webhook-event
jsonld:
- class_count: 5
  name: Pinin Ai Context
  property_count: 4
  slug: pinin-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at pinin.ai requiring an API key; 8 tools listed.
  name: Pinin MCP Server
  slug: pinin
modified: '2026-12-24'
name: Pinin
nav: Providers
network: true
overview: 'Pinin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Health API, Keys API, and 5 more. Tagged areas include Company, Photo Restoration, Artificial Intelligence, Image Processing, and Colorization.


  The Pinin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pinin''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Pinin Plans Pricing
  plan_count: 5
  slug: pinin-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Pinin Rate Limits
  slug: pinin-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Pinin API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: pinin-ai-rules
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.66
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pinin Authentication
  slug: pinin-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pinin Domain Security
  slug: pinin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: pinin-manage-api-keys
  slug: pinin-ai-manage-api-keys
  url: https://artifacts.apis.io/pinin-ai/skills/pinin-ai-manage-api-keys.md
- name: pinin-manage-webhooks
  slug: pinin-ai-manage-webhooks
  url: https://artifacts.apis.io/pinin-ai/skills/pinin-ai-manage-webhooks.md
- name: pinin-restore-photos
  slug: pinin-ai-restore-photos
  url: https://artifacts.apis.io/pinin-ai/skills/pinin-ai-restore-photos.md
slug: pinin-ai
tags:
- Company
- Photo Restoration
- Artificial Intelligence
- Image Processing
- Colorization
- Upscaling
- MCP
- Webhook
website: https://pinin.ai/
---
