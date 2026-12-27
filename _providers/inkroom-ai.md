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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.inkroom.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible /v1 image endpoints for listing callable image models and generating or editing images with a Bearer public API Key, billed in InkRoom credits per image.
  name: InkRoom OpenAI-Compatible Image API
  slug: openai-compatible-image-api
- description: Gemini-compatible /v1beta endpoints for listing and retrieving image models and calling generateContent with IMAGE response modality, authenticated with x-goog-api-key.
  name: InkRoom Gemini-Compatible Image API
  slug: gemini-compatible-image-api
- baseURL: https://api.inkroom.ai
  baseurl_source: declared
  description: 'Asynchronous image batch extension: read options, preview a short-lived quote, confirm creation with a stable requestId, poll status, stop, continue, replay, download a result package and delete compl'
  name: InkRoom Asynchronous Image Batch API
  slug: async-image-batch-api
- description: Remote Streamable HTTP MCP server for image generation, reference editing, upscaling, batch jobs, cost previews and receipt-based task recovery; anonymous clients see public help, model catalog and pr
  name: InkRoom Remote MCP Server
  slug: remote-mcp-server
artifact_total: 20
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.inkroom.ai</td
- group: commercial
  href: https://artifacts.apis.io/inkroom-ai/plans/inkroom-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inkroom-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/rules/inkroom-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/inkroom-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/json-ld/inkroom-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inkroom-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/inkroom-ai/vocabulary/inkroom-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inkroom-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inkroom-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/data-model/inkroom-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inkroom-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/inkroom-ai/cli/inkroom-ai-cli.yml
  title: ''
  type: CLI
  url: cli/inkroom-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/inkroom-ai/changelog/inkroom-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inkroom-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/conventions/inkroom-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inkroom-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/conventions/inkroom-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inkroom-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inkroom-ai/security/inkroom-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/inkroom-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inkroom-ai/authentication/inkroom-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inkroom-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/lifecycle/inkroom-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inkroom-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/errors/inkroom-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/inkroom-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/inkroom-ai/conformance/inkroom-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inkroom-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inkroom-ai/llms/inkroom-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkroom-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/inkroom-ai/mcp/inkroom-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/inkroom-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/inkroom-ai/mcp/inkroom-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inkroom-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/inkroom-ai/well-known/inkroom-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inkroom-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/inkroom-ai/well-known/inkroom-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inkroom-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/inkroom-ai/hosts/inkroom-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inkroom-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/inkroom-ai/integrations/inkroom-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/inkroom-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/inkroom-ai/packages/inkroom-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/inkroom-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/inkroom-ai/packages/inkroom-ai-packages.yml
  title: ''
  type: Packages
  url: packages/inkroom-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/inkroom-ai/security/inkroom-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inkroom-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inkroom-ai/security/inkroom-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkroom-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkroom.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://inkroom.ai/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://inkroom.ai/en/docs?section=image-batches
- group: start
  title: ''
  type: GettingStarted
  url: https://inkroom.ai/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://inkroom.ai/en/models
- group: operate
  title: ''
  type: ChangeLog
  url: https://inkroom.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://inkroom.ai/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InkRoom-AI
- group: operate
  title: ''
  type: HelpCenter
  url: https://inkroom.ai/en/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inkroom.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inkroom.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://inkroom.ai/privacy
created: '2026-12-24'
description: InkRoom AI (inkroom.ai) is an image generation and visual production platform for ecommerce product photos, reference-image editing, character and storyboard creation, and batch visual workflows. It exposes an OpenAI-compatible /v1 image API, a Gemini-compatible /v1beta generateContent API, an asynchronous image-batch API with cost preview and confirmation, and a remote Streamable HTTP MCP server at mcp.inkroom.ai, plus a standalone Go client and Agent Skills. It is distinct from the similarly named inkroom.app.
image: https://static.inkroom.ai/cdn/static/09bbc3ff9924ce9a6026/og-image.png
json_schemas:
- name: PostApiAsyncImageBatchesPreviewRequest
  property_count: 3
  slug: inkroom-ai-post-api-async-image-batches-preview-request
- name: PostApiAsyncImageBatchesRequest
  property_count: 3
  slug: inkroom-ai-post-api-async-image-batches-request
- name: PostApiAsyncImageBatchesResponse
  property_count: 3
  slug: inkroom-ai-post-api-async-image-batches-response
- name: PostV1ImagesEditsRequest
  property_count: 2
  slug: inkroom-ai-post-v1-images-edits-request
- name: PostV1ImagesEditsResponse
  property_count: 3
  slug: inkroom-ai-post-v1-images-edits-response
- name: PostV1ImagesGenerationsRequest
  property_count: 3
  slug: inkroom-ai-post-v1-images-generations-request
jsonld:
- class_count: 7
  name: Inkroom Ai Context
  property_count: 14
  slug: inkroom-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.inkroom.ai over streamable HTTP requiring an API key; 10 tools listed.
  name: InkRoom Remote MCP Server
  slug: inkroom-remote-mcp-server
modified: '2026-12-24'
name: InkRoom AI
nav: Providers
network: true
overview: 'InkRoom AI is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including InkRoom OpenAI-Compatible Image API, InkRoom Asynchronous Image Batch API, and 2 more. Tagged areas include Company, Image Generation, Artificial Intelligence, E-Commerce, and MCP.


  The InkRoom AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InkRoom AI''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: InkRoom AI Plans Pricing
  plan_count: 7
  slug: inkroom-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: InkRoom AI Rate Limits
  slug: inkroom-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: InkRoom AI API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: inkroom-ai-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.0
      facet: regulatory
      mean: 17.9
      score: 31.2
      weight: 0.15
    base: 47.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 73.8
    discoverability: 90.0
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: InkRoom AI Authentication
  slug: inkroom-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: InkRoom AI Domain Security
  slug: inkroom-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: InkRoom AI Vulnerability Disclosure
  slug: inkroom-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: inkroom-ai-generate-product-image
  slug: inkroom-ai-generate-product-image
  url: https://artifacts.apis.io/inkroom-ai/skills/inkroom-ai-generate-product-image.md
- name: inkroom-ai-run-async-image-batch
  slug: inkroom-ai-run-async-image-batch
  url: https://artifacts.apis.io/inkroom-ai/skills/inkroom-ai-run-async-image-batch.md
slug: inkroom-ai
tags:
- Company
- Image Generation
- Artificial Intelligence
- E-Commerce
- MCP
- Generative AI
- Batch Processing
website: https://inkroom.ai/
---
