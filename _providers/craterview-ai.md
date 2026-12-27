---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: craterview-ai Agentic Access
  operation_count: 24
  slug: craterview-ai-agentic-access
  summary_line: 24 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.craterview.ai
  baseurl_source: declared
  description: What you have told us about your account.
  name: craterview-ai Account API
  phrasing_intents:
  - id: get_product_updates_v1_account_product_updates_get
    intent: Check whether product email updates are opted in
    question: Am I opted in to receive product improvement and guide emails?
  - id: put_product_updates_v1_account_product_updates_put
    intent: Opt in or out of product email updates
    question: How do I stop getting product improvement emails?
  phrasing_ops: 2
  slug: craterview-ai-account-api
- baseURL: https://api.craterview.ai
  baseurl_source: declared
  description: The gallery API from craterview-ai — 3 operation(s) for gallery.
  name: craterview-ai Gallery API
  phrasing_intents:
  - id: submit_v1_gallery_post
    intent: Submit a restored image to the gallery
    question: How do I share a finished job's before-and-after with the gallery?
  - id: gallery_v1_gallery_get
    intent: Browse the gallery of restored images
    question: What restored images have people shared in the gallery?
  - id: mine_v1_gallery_submissions_get
    intent: List my own gallery submissions
    question: Which of my gallery submissions have been rejected?
  - id: withdraw_v1_gallery__post_id__delete
    intent: Withdraw a gallery submission
    question: How do I take a shared image out of the gallery?
  phrasing_ops: 4
  slug: craterview-ai-gallery-api
- baseURL: https://api.craterview.ai
  baseurl_source: declared
  description: Submit work and read results.
  name: craterview-ai Jobs API
  phrasing_intents:
  - id: create_upload_v1_uploads_post
    intent: Get a presigned URL to upload an image
    question: How do I upload an image for enhancement without sending it through the API?
  - id: read_upload_v1_uploads_get
    intent: Read an uploaded image
    question: How do I fetch the image I uploaded before starting a job?
  - id: create_job_v1_jobs_post
    intent: Queue an image enhancement job
    question: How do I queue an image for enhancement with a specific model?
  - id: list_jobs_v1_jobs_get
    intent: List my enhancement jobs
    question: What enhancement jobs have I run recently?
  - id: get_job_v1_jobs__job_id__get
    intent: Get an enhancement job's status and result
    question: Has my enhancement job finished, and what did it cost?
  - id: keep_v1_jobs__job_id__keep_post
    intent: Keep a finished enhancement result
    question: How do I keep a finished enhancement result past its expiry?
  - id: forget_v1_jobs__job_id__keep_delete
    intent: Forget kept enhancement images
    question: How do I remove the kept copies of an enhancement result?
  - id: delete_media_v1_jobs__job_id__media_delete
    intent: Delete an enhancement job's images now
    question: How do I delete an enhancement job's pictures immediately instead of waiting?
  phrasing_ops: 8
  slug: craterview-ai-jobs-api
- baseURL: https://api.craterview.ai
  baseurl_source: declared
  description: The keys your account authenticates with.
  name: craterview-ai Keys API
  phrasing_intents:
  - id: list_keys_v1_keys_get
    intent: List my API keys
    question: Which API keys does my account have?
  - id: mint_key_v1_keys_post
    intent: Create a new API key
    question: How do I create another API key for my account?
  - id: current_key_v1_keys_current_get
    intent: Get the key I'm calling with
    question: What is the id and name of the key my current request uses?
  - id: revoke_current_key_v1_keys_current_delete
    intent: Revoke the key I'm calling with
    question: How do I revoke the API key my current request uses?
  - id: revoke_key_v1_keys__key_id__delete
    intent: Revoke an API key by id
    question: How do I revoke an API key by its id?
  - id: close_account_v1_account_delete
    intent: Close my account
    question: How do I close my account permanently?
  - id: get_webhook_secret_v1_webhooks_secret_get
    intent: Get the webhook signing secret
    question: What secret signs my webhook deliveries?
  - id: rotate_webhook_secret_v1_webhooks_secret_rotate_post
    intent: Rotate the webhook signing secret
    question: How do I rotate the webhook signing secret without breaking my receiver?
  phrasing_ops: 8
  slug: craterview-ai-keys-api
- baseURL: https://api.craterview.ai
  baseurl_source: declared
  conformant_ops: 1
  description: What is available and what it accepts.
  name: craterview-ai Models API
  phrasing_intents:
  - id: list_models_v1_models_get
    intent: List available models and their limits
    question: Which image enhancement models are available and what are their limits?
  phrasing_ops: 1
  slug: craterview-ai-models-api
- baseURL: https://api.craterview.ai
  baseurl_source: declared
  description: What this account has consumed, all time.
  name: craterview-ai Usage API
  phrasing_intents:
  - id: get_usage_v1_usage_get
    intent: Check credit balance and model spend
    question: How many credits does my account have left?
  phrasing_ops: 1
  slug: craterview-ai-usage-api
artifact_total: 25
asyncapis:
- description: ''
  name: Craterview Ai Webhooks
  slug: craterview-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/craterview-ai/capabilities/craterview-ai-capability-edges.yml
  title: craterview-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/craterview-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/craterview-ai/agentic-access/craterview-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craterview-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/craterview-ai/plans/craterview-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craterview-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/rules/craterview-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/craterview-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/json-ld/craterview-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/craterview-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/craterview-ai/vocabulary/craterview-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/craterview-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/craterview-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/asyncapi/craterview-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/craterview-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/data-model/craterview-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/craterview-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/conventions/craterview-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/craterview-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/conventions/craterview-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/craterview-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/craterview-ai/authentication/craterview-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craterview-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/errors/craterview-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craterview-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/craterview-ai/conformance/craterview-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craterview-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/craterview-ai/llms/craterview-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craterview-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/craterview-ai/mcp/craterview-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/craterview-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/craterview-ai/mcp/craterview-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/craterview-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/craterview-ai/well-known/craterview-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craterview-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/craterview-ai/hosts/craterview-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craterview-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/craterview-ai/vendors/craterview-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/craterview-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/craterview-ai/packages/craterview-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/craterview-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/craterview-ai/packages/craterview-ai-packages.yml
  title: ''
  type: Packages
  url: packages/craterview-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/craterview-ai/security/craterview-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craterview-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craterview.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://craterview.ai/app
- group: docs
  title: ''
  type: Documentation
  url: https://craterview.ai/guides
- group: docs
  title: ''
  type: APIReference
  url: https://craterview.ai/#how
- group: start
  title: ''
  type: GettingStarted
  url: https://craterview.ai/guides/your-first-api-call
- group: operate
  title: ''
  type: Support
  url: mailto:sales@craterview.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/craterviewai
- group: commercial
  title: ''
  type: Pricing
  url: https://craterview.ai/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craterview.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craterview.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/craterview-ai/terms/craterview-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/craterview-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/craterview-ai/privacy/craterview-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craterview-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/craterview-ai/eligibility/craterview-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/craterview-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/craterview-ai/ai-preferences/craterview-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/craterview-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/craterview-ai/data-license/craterview-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/craterview-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/craterviewai/craterview-ts
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/craterviewai/craterview-python
created: '2026-10-30'
description: CraterView.ai provides an image restoration and upscaling service accessible via a simple HTTP API and a web interface. Users can denoise, enlarge, and restore photographs directly in the browser or programmatically through API calls. The platform offers a range of models for content checking, denoising, enhancement, face restoration, and more. No signup is required to start, and a free tier is available. Documentation includes guides for first API call, connecting assistants via MCP, and installing agent skills. The service is operated by CraterView Vision Technologies Inc., and the API keys are managed within the web app.
finops:
- has_sources: true
  method: derived
  name: craterview-ai Finops
  primary_unit: ''
  service_category: ''
  slug: craterview-ai-finops
  template: true
image: https://craterview.ai/static/mark-180.png
json_schemas:
- name: JobResponse
  property_count: 17
  slug: craterview-ai-job-response
- name: JobSubmission
  property_count: 6
  slug: craterview-ai-job-submission
- name: KeyInfo
  property_count: 7
  slug: craterview-ai-key-info
- name: ModelInfo
  property_count: 27
  slug: craterview-ai-model-info
- name: PostResponse
  property_count: 9
  slug: craterview-ai-post-response
- name: ProductUpdatesAnswer
  property_count: 1
  slug: craterview-ai-product-updates-answer
- name: ProductUpdates
  property_count: 2
  slug: craterview-ai-product-updates
- name: UsageResponse
  property_count: 14
  slug: craterview-ai-usage-response
jsonld:
- class_count: 30
  name: Craterview Ai Context
  property_count: 101
  slug: craterview-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.craterview.ai requiring OAuth.
  name: craterview-ai MCP Server
  slug: craterview-ai-mcp-yml
modified: '2026-10-30'
name: craterview-ai
nav: Providers
network: true
overview: 'craterview-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Gallery API, Jobs API, and 3 more. Tagged areas include Image Processing, Artificial Intelligence, Photo Restoration, Upscaling, and Multimedia.


  The craterview-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  craterview-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 34 more developer resources.'
plans:
- name: craterview-ai Plans Pricing
  plan_count: 4
  slug: craterview-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: craterview-ai Rate Limits
  slug: craterview-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: craterview-ai API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: craterview-ai-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.65
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 63.3
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/craterview-ai/craterview-ai-2026-11-03T125513.png
security:
- kind: authentication
  name: craterview-ai Authentication
  slug: craterview-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: craterview-ai Domain Security
  slug: craterview-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: crater-view-image-enhancement
  slug: craterview-ai-image-enhancement
  url: https://artifacts.apis.io/craterview-ai/skills/craterview-ai-image-enhancement.md
slug: craterview-ai
tags:
- Image Processing
- Artificial Intelligence
- Photo Restoration
- Upscaling
- Multimedia
website: https://craterview.ai/
---
