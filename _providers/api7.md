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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 17
apis:
- description: API7 Enterprise Developer Portal APIs allow creation and management of developer portal resources.
  name: API7 Enterprise Developer Portal
  slug: api7-enterprise-developer-portal
- baseURL: http://test1.com
  baseurl_source: declared
  description: The A2A API from API7.ai — 2 operation(s) for a2a.
  name: API7.ai A2A API
  phrasing_intents:
  - id: post_a2a_agent
    intent: Call an agent over A2A JSON-RPC
    question: How do I call an agent over A2A JSON-RPC?
  - id: get_a2a_agent_well_known_agent_card_json
    intent: Get an agent's agent card
    question: Where is an agent's agent card published?
  phrasing_ops: 2
  slug: api7-a2a-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Anything API from API7.ai — 4 operation(s) for anything.
  name: API7.ai Anything API
  phrasing_intents:
  - id: get_anything
    intent: Echo back anything sent to the server
    question: How do I send a request body and get it echoed back?
  - id: get_anything_body_match
    intent: Match a request body and echo it back
    question: Can I send a body and have it returned only if it matches a pattern?
  - id: post_anything_body_match
    intent: Send a body and get it echoed back
    question: How do I send a JSON body and get it echoed back?
  - id: get_anything_johndoe_hello
    intent: Say hello to a named user
    question: How do I say hello to a specific person through the API?
  - id: get_anything_user_userid_profile
    intent: Get a user's profile
    question: How do I fetch a user's profile by ID?
  phrasing_ops: 5
  slug: api7-anything-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The API7.ai API API from API7.ai — 1 operation(s) for api7.ai api.
  name: API7.ai API7.ai API
  phrasing_intents:
  - id: get_v1_v1id
    intent: List model aliases my key can access
    question: Which model aliases can my API key use?
  - id: post_v1_v1id
    intent: Run batch, file and fine-tuning jobs
    question: How do I run batch processing on a v1 model?
  phrasing_ops: 2
  slug: api7-api7-ai-api-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Apisix API from API7.ai — 7 operation(s) for apisix.
  name: API7.ai Apisix API
  phrasing_intents:
  - id: put_apisix_admin_plugin_metadata_http_logger
    intent: Update the HTTP logger plugin metadata
    question: How do I change the HTTP logger plugin's metadata?
  - id: get_apisix_admin_plugins_pluginName
    intent: Get a plugin's JSON Schema definition
    question: What does the JSON Schema look like for a given plugin?
  - id: put_apisix_admin_routes_body_match
    intent: Update the body match route
    question: How do I change the body match route configuration?
  - id: get_apisix_admin_schema_resource
    intent: Get the JSON Schema for an admin resource
    question: What JSON Schema does the admin API use to validate a resource?
  - id: get_apisix_admin_secrets
    intent: List configured secret manager integrations
    question: Which secret managers are configured in APISIX?
  - id: patch_apisix_admin_services_srv_custom_var
    intent: Patch a custom variable on a service
    question: How do I change a custom variable on a service?
  - id: put_apisix_admin_adminid
    intent: Update an admin user
    question: How do I change an admin user's details?
  phrasing_ops: 7
  slug: api7-apisix-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Audio API from API7.ai — 1 operation(s) for audio.
  name: API7.ai Audio API
  phrasing_intents:
  - id: post_v1_audio_audioid
    intent: Send text to be spoken
    question: How do I turn text into speech with a custom audio ID?
  phrasing_ops: 1
  slug: api7-audio-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Debug API from API7.ai — 1 operation(s) for debug.
  name: API7.ai Debug API
  phrasing_intents:
  - id: get_debug_pprof_heap
    intent: Download the heap profile for debugging
    question: How do I get a heap profile for debugging memory issues?
  phrasing_ops: 1
  slug: api7-debug-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Fine Tuning API from API7.ai — 1 operation(s) for fine tuning.
  name: API7.ai Fine Tuning API
  phrasing_intents:
  - id: post_v1_fine_tuning_jobs
    intent: Start a fine-tuning job
    question: How do I fine-tune a model with my own training data?
  phrasing_ops: 1
  slug: api7-fine-tuning-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Get API from API7.ai — 1 operation(s) for get.
  name: API7.ai Get API
  phrasing_intents:
  - id: get_get
    intent: Send a GET request to the API7 endpoint
    question: How do I call the simple GET endpoint on API7?
  phrasing_ops: 1
  slug: api7-get-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Images API from API7.ai — 1 operation(s) for images.
  name: API7.ai Images API
  phrasing_intents:
  - id: post_v1_images_imageid
    intent: Edit an image with a prompt
    question: How do I edit a generated image by describing changes?
  phrasing_ops: 1
  slug: api7-images-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Livez API from API7.ai — 1 operation(s) for livez.
  name: API7.ai Livez API
  phrasing_intents:
  - id: get_livez
    intent: Check whether the proxy listener is alive
    question: Is the API7 proxy listener up and running?
  phrasing_ops: 1
  slug: api7-livez-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Messages API from API7.ai — 1 operation(s) for messages.
  name: API7.ai Messages API
  phrasing_intents:
  - id: post_v1_messages_count_tokens
    intent: Count tokens in a messages request
    question: How many tokens would a prompt take up before sending it to an Anthropic-backed model?
  phrasing_ops: 1
  slug: api7-messages-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Metrics API from API7.ai — 1 operation(s) for metrics.
  name: API7.ai Metrics API
  phrasing_intents:
  - id: get_metrics
    intent: List metrics
    question: What metrics are available for my API?
  phrasing_ops: 1
  slug: api7-metrics-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Readyz API from API7.ai — 1 operation(s) for readyz.
  name: API7.ai Readyz API
  phrasing_intents:
  - id: get_readyz
    intent: Check whether the instance should receive traffic
    question: Is my instance ready to receive traffic right now?
  phrasing_ops: 1
  slug: api7-readyz-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Status API from API7.ai — 1 operation(s) for status.
  name: API7.ai Status API
  phrasing_intents:
  - id: get_status_config
    intent: Inspect the active or rejected configuration
    question: What is the current active configuration?
  phrasing_ops: 1
  slug: api7-status-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Videos API from API7.ai — 2 operation(s) for videos.
  name: API7.ai Videos API
  phrasing_intents:
  - id: get_v1_videos_videoId
    intent: Get a text-to-video task
    question: Has my text-to-video generation finished?
  - id: get_v1_videos_videoId_content
    intent: Download a generated video
    question: How do I download the video once it's ready?
  phrasing_ops: 2
  slug: api7-videos-api
- baseURL: http://test1.com
  baseurl_source: declared
  description: The Chat Completions API from API7.ai — 1 operation(s) for chat completions.
  name: API7.ai Chat Completions API
  phrasing_intents:
  - id: post_v1_chat_completions
    intent: Send a chat request with audio input and output
    question: Can I send a chat request with audio input and get audio output back?
  phrasing_ops: 1
  slug: api7-chat-completions-api
artifact_total: 34
asyncapis:
- description: ''
  name: Api7 Webhooks
  slug: api7-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/api7/rate-limits/api7-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api7-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api7/plans/api7-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api7-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/api7/rules/api7-rules.yml
  title: ''
  type: Spectral
  url: rules/api7-rules.yml
- group: design
  href: https://artifacts.apis.io/api7/json-ld/api7-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/api7-context.jsonld
- group: design
  href: https://artifacts.apis.io/api7/vocabulary/api7-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api7-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/api7/asyncapi/api7-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/api7-webhooks.yml
- group: design
  href: https://artifacts.apis.io/api7/data-model/api7-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api7-data-model.yml
- group: build
  href: https://artifacts.apis.io/api7/cli/api7-cli.yml
  title: ''
  type: CLI
  url: cli/api7-cli.yml
- group: operate
  href: https://artifacts.apis.io/api7/changelog/api7-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/api7-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://api7.ai/trust
- group: auth
  href: https://artifacts.apis.io/api7/authentication/api7-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api7-authentication.yml
- group: design
  href: https://artifacts.apis.io/api7/conformance/api7-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api7-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api7/llms/api7-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api7-llms.txt
- group: other
  href: https://artifacts.apis.io/api7/hosts/api7-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api7-hosts.yml
- group: other
  href: https://artifacts.apis.io/api7/vendors/api7-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api7-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api7.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api7.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://api7.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://api7.ai/news
- group: company
  title: ''
  type: Blog
  url: https://api7.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api7.ai/ai-gateway/agent-gateway/setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api7.ai/
- group: auth
  href: https://artifacts.apis.io/api7/security/api7-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/api7-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/api7/security/api7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api7-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api7.ai/
- group: commercial
  href: https://artifacts.apis.io/api7/terms/api7-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/api7-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/api7/privacy/api7-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/api7-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/api7/compliance/api7-compliance.yml
  title: ''
  type: Attestations
  url: compliance/api7-compliance.yml
- group: other
  href: https://artifacts.apis.io/api7/eligibility/api7-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/api7-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/api7/data-license/api7-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/api7-data-license.yml
coverage:
  checked: '2026-10-15'
  detail: Documentation provides API references but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.api7.ai/ai-gateway/reference/admin-api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: API7.ai provides an enterprise‑grade API gateway and AI gateway platform, enabling organizations to manage, secure, and monitor APIs as well as LLM and AI‑agent traffic. Built by the original creators of Apache APISIX, the solution offers features such as traffic routing, rate‑limiting, observability, and AI‑native capabilities through its AISIX product. The company offers cloud‑hosted and on‑premises deployments, comprehensive documentation, pricing plans, and a developer portal for integration.
finops:
- has_sources: true
  method: derived
  name: API7.ai Finops
  primary_unit: ''
  service_category: ''
  slug: api7-finops
  template: true
image: https://static.api7.ai/uploads/2023/03/28/hnmYHcii_api7.ai.webp
json_schemas:
- name: GetAnythingJohndoeHelloResponse
  property_count: 9
  slug: api7-get-anything-johndoe-hello-response
- name: GetAnythingResponse
  property_count: 5
  slug: api7-get-anything-response
- name: GetAnythingUserUseridProfileResponse
  property_count: 5
  slug: api7-get-anything-user-userid-profile-response
- name: GetGetResponse
  property_count: 4
  slug: api7-get-get-response
- name: PatchApisixAdminServicesSrvCustomVarResponse
  property_count: 9
  slug: api7-patch-apisix-admin-services-srv-custom-var-response
- name: PostV1AudioAudioidRequest
  property_count: 3
  slug: api7-post-v1-audio-audioid-request
- name: PostV1AudioAudioidResponse
  property_count: 1
  slug: api7-post-v1-audio-audioid-response
- name: PutApisixAdminAdminidResponse
  property_count: 4
  slug: api7-put-apisix-admin-adminid-response
jsonld:
- class_count: 9
  name: Api7 Context
  property_count: 13
  slug: api7-context
layout: provider
modified: '2026-10-15'
name: API7.ai
nav: Providers
network: true
overview: 'API7.ai is listed with 17 APIs on the [APIs.io](https://apis.io/) network, including A2A API, Anything API, API7.ai API, and 14 more. Tagged areas include Company, API Gateway, AI Gateway, Open Source, and Cloud.


  The API7.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  API7.ai''s developer surface includes CLI, changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: API7.ai Plans Pricing
  plan_count: 2
  slug: api7-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: API7.ai Rate Limits
  slug: api7-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: API7.ai API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 1
  slug: api7-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.05
  coverage:
    artifact_dirs: 36
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 34.6
    developer_ergonomics: 44.2
    discoverability: 80.4
    operational_transparency: 40.5
  previous_composite: 50.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 100.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/api7/api7-2026-11-03T120933.png
security:
- kind: authentication
  name: API7.ai Authentication
  slug: api7-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: API7.ai Domain Security
  slug: api7-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: API7.ai Trust Center
  slug: api7-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: api7
tags:
- Company
- API Gateway
- AI Gateway
- Open Source
- Cloud
website: https://api7.ai/
---
