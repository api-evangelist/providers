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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: AIVeed Agentic Access
  operation_count: 32
  slug: aiveed-io-agentic-access
  summary_line: 32 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Open-source (MIT) Model Context Protocol server, run locally with npx -y aiveed-mcp over stdio (or self-hosted in Streamable HTTP mode), that gives Claude, Cursor, VS Code and other MCP clients tools '
  name: AIVeed MCP Server
  slug: aiveed-mcp
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: API key lifecycle (session JWT only) and identity
  name: AIVeed Auth API
  slug: aiveed-io-auth-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Submit multiple jobs in one call (paid tiers)
  name: AIVeed Batch API
  slug: aiveed-io-batch-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Balance and pricing
  name: AIVeed Credits API
  slug: aiveed-io-credits-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Model catalog and pricing — public, no auth
  name: AIVeed Discovery API
  slug: aiveed-io-discovery-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: This spec and its UI
  name: AIVeed Docs API
  slug: aiveed-io-docs-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Create video, image, and audio jobs
  name: AIVeed Generation API
  slug: aiveed-io-generation-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Job status, listing, and cancellation
  name: AIVeed Jobs API
  slug: aiveed-io-jobs-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: The account's successfully generated videos and images (platform + API), with durable hosted URLs
  name: AIVeed Library API
  slug: aiveed-io-library-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Health and service metadata
  name: AIVeed System API
  slug: aiveed-io-system-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Upload local media for use as generation inputs
  name: AIVeed Uploads API
  slug: aiveed-io-uploads-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Aggregated usage and effective limits
  name: AIVeed Usage API
  slug: aiveed-io-usage-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Signed HTTPS callbacks on job completion/failure
  name: AIVeed Webhooks API
  slug: aiveed-io-webhooks-api
- baseURL: https://api.aiveed.io/v1
  baseurl_source: declared
  description: Server-Sent Events job streams
  name: AIVeed Realtime API
  slug: aiveed-io-realtime-api
artifact_total: 32
asyncapis:
- description: ''
  name: Aiveed Io Webhooks
  slug: aiveed-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/aiveed-io/agentic-access/aiveed-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiveed-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aiveed-io/rate-limits/aiveed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiveed-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aiveed-io/plans/aiveed-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiveed-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/rules/aiveed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aiveed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/json-ld/aiveed-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiveed-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiveed-io/vocabulary/aiveed-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiveed-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aiveed-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/asyncapi/aiveed-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aiveed-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/data-model/aiveed-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiveed-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/aiveed-io/changelog/aiveed-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aiveed-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/conventions/aiveed-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aiveed-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/conventions/aiveed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiveed-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aiveed-io/authentication/aiveed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiveed-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/aiveed-io/lifecycle/aiveed-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aiveed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/lifecycle/aiveed-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aiveed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/errors/aiveed-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiveed-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/errors/aiveed-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiveed-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiveed-io/conformance/aiveed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiveed-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiveed-io/llms/aiveed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiveed-io-llms.txt
- group: build
  href: https://artifacts.apis.io/aiveed-io/mcp/aiveed-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aiveed-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aiveed-io/mcp/aiveed-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiveed-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aiveed-io/well-known/aiveed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiveed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiveed-io/hosts/aiveed-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiveed-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiveed-io/vendors/aiveed-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiveed-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aiveed-io/packages/aiveed-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aiveed-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aiveed-io/packages/aiveed-io-packages.yml
  title: ''
  type: Packages
  url: packages/aiveed-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aiveed-io/security/aiveed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiveed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiveed.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.aiveed.io
- group: docs
  title: ''
  type: Documentation
  url: https://api.aiveed.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.aiveed.io/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.aiveed.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://aiveed.io/support
- group: company
  title: ''
  type: Blog
  url: https://aiveed.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AIVeed-io
- group: commercial
  title: ''
  type: Pricing
  url: https://aiveed.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://aiveed.io/auth?tab=new&return=%2Fvgenerator
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiveed.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiveed.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.aiveed.io/docs/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aiveedio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AIVeedio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aiveed.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://aiveed.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://aiveed.io/terms
created: '2026-12-24'
description: 'AIVeed is an AI video, image and audio generation platform operated by NurtureAxis Technology Private Limited (Bangalore, India). Alongside its web generator it runs an API-first developer platform: a job-based, credit-priced REST API at api.aiveed.io/v1 that fronts third-party models such as Veo 3.1, Kling, Seedance, Grok Imagine, Gemini Omni, Nano Banana and GPT Image, with hosted results, HMAC-signed webhooks, SSE progress streams, idempotency keys, a TOON response format for LLM context windows, a published OpenAPI 3.1 contract, llms.txt, and an open-source MCP server (aiveed-mcp) for Claude, Cursor and VS Code.'
image: https://aiveed.io/images/og-image-1200x630.jpg
json_schemas:
- name: ApiKeyView
  property_count: 9
  slug: aiveed-io-api-key-view
- name: ApiKeyWithSecret
  property_count: 8
  slug: aiveed-io-api-key-with-secret
- name: CreatedJob
  property_count: 7
  slug: aiveed-io-created-job
- name: Image
  property_count: 9
  slug: aiveed-io-image
- name: Job
  property_count: 15
  slug: aiveed-io-job
- name: Video
  property_count: 12
  slug: aiveed-io-video
jsonld:
- class_count: 7
  name: Aiveed Io Context
  property_count: 40
  slug: aiveed-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 12 tools listed.
  name: AIVeed MCP Server
  slug: aiveed-mcp
modified: '2026-12-24'
name: AIVeed
nav: Providers
network: true
overview: 'AIVeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Auth API, Batch API, Credits API, and 11 more. Tagged areas include Artificial Intelligence, Video Generation, Image Generation, Audio Generation, and Generative AI.


  The AIVeed catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AIVeed''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 38 more developer resources.'
plans:
- name: AIVeed Plans Pricing
  plan_count: 7
  slug: aiveed-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 7
  name: AIVeed Rate Limits
  slug: aiveed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AIVeed API Rules
  rule_count: 62
  severity_counts:
    error: 49
    hint: 0
    info: 8
    warn: 5
  slug: aiveed-io-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 17.9
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.78
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 64.5
    discoverability: 81.7
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AIVeed Authentication
  slug: aiveed-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AIVeed Domain Security
  slug: aiveed-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: aiveed-generate-a-video
  slug: aiveed-io-generate-a-video
  url: https://artifacts.apis.io/aiveed-io/skills/aiveed-io-generate-a-video.md
- name: aiveed-monitor-usage-and-limits
  slug: aiveed-io-monitor-usage-and-limits
  url: https://artifacts.apis.io/aiveed-io/skills/aiveed-io-monitor-usage-and-limits.md
- name: aiveed-receive-job-webhooks
  slug: aiveed-io-receive-job-webhooks
  url: https://artifacts.apis.io/aiveed-io/skills/aiveed-io-receive-job-webhooks.md
slug: aiveed-io
tags:
- Artificial Intelligence
- Video Generation
- Image Generation
- Audio Generation
- Generative AI
- Media
- MCP
- Webhook
website: https://aiveed.io/
---
