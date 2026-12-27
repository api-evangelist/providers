---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: sudomock-com Agentic Access
  operation_count: 53
  slug: sudomock-com-agentic-access
  summary_line: 53 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  conformant_ops: 0
  description: Read the current account, its plan and its remaining credits.
  name: sudomock-com Account API
  phrasing_intents:
  - id: get_plans_api_v1_packages_plans_get
    intent: List subscription plans and limits
    question: What subscription plans are available and what API limits come with each?
  - id: get_current_user_info_api_v1_me_get
    intent: Get my account and usage stats
    question: What subscription plan is my account on and how much usage have I used?
  phrasing_ops: 2
  slug: sudomock-com-account-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Isolate a subject from its background as a standalone step.
  name: sudomock-com Background removal API
  phrasing_intents:
  - id: remove_background_api_v1_remove_background_post
    intent: Remove the background from an image
    question: How do I turn a product photo into a transparent cutout?
  phrasing_ops: 1
  slug: sudomock-com-background-removal-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Upload and manage the fonts available to text layers.
  name: sudomock-com Fonts API
  phrasing_intents:
  - id: list_fonts_api_v1_fonts_get
    intent: List fonts
    question: Which fonts can I use for text layers?
  - id: upload_font_api_v1_fonts_post
    intent: Upload a custom font
    question: How do I add my own font to the catalog?
  - id: get_font_api_v1_fonts__uuid__get
    intent: Get a font
    question: What are the details of one font?
  - id: delete_font_api_v1_fonts__uuid__delete
    intent: Delete a font
    question: How do I remove a font I uploaded?
  phrasing_ops: 4
  slug: sudomock-com-fonts-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Poll queued renders and read their results.
  name: sudomock-com Jobs API
  phrasing_intents:
  - id: list_jobs_api_v1_jobs_get
    intent: List my async jobs
    question: Which video, render or upload jobs have I submitted?
  - id: get_job_api_v1_jobs__job_id__get
    intent: Check an async job's status
    question: Has my video render finished yet?
  phrasing_ops: 2
  slug: sudomock-com-jobs-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Turn a product photo into a reusable mockup, then render artwork onto it.
  name: sudomock-com Photo mockups API
  phrasing_intents:
  - id: create_public_2d_mockup_api_v1_photo_mockups_post
    intent: Create a photo mockup from a product photo
    question: How do I turn a product photo into a reusable mockup?
  - id: list_2d_mockups_api_v1_photo_mockups_get
    intent: List photo mockups (legacy)
    question: Which photo mockups have I created with the older photo-mockups endpoint?
  - id: replace_public_2d_print_areas_api_v1_photo_mockups__mockup_id__print_areas_put
    intent: Replace a photo mockup's print areas
    question: How do I fix the printable areas on a photo mockup?
  - id: get_2d_mockup_public_api_v1_photo_mockups__mockup_id__get
    intent: Get a photo mockup (legacy)
    question: What status and print areas does a photo mockup have?
  - id: update_2d_mockup_api_v1_photo_mockups__mockup_id__patch
    intent: Rename a photo mockup or set its named colours
    question: Can I rename a photo mockup?
  - id: delete_2d_mockup_api_v1_photo_mockups__mockup_id__delete
    intent: Delete a photo mockup (legacy)
    question: How do I permanently delete a photo mockup?
  - id: render_2d_mockup_public_api_v1_photo_mockups__mockup_id__render_post
    intent: Render artwork onto a photo mockup
    question: How do I put artwork onto a photo mockup?
  - id: create_public_2d_mockup_api_v1_sudoai_2d_mockups_post
    intent: Turn a product photo into a mockup
    question: What's the way to convert a single product photo into a reusable mockup for 25 credits?
  phrasing_ops: 14
  slug: sudomock-com-photo-mockups-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Turn a Photoshop file into a reusable mockup, then render it.
  name: sudomock-com PSD mockups API
  phrasing_intents:
  - id: upload_psd_api_v1_psd_upload_post
    intent: Create a PSD mockup from a URL
    question: How do I turn a PSD file on my server into a mockup template?
  - id: render_mockup_api_v1_renders_post
    intent: Render a mockup with user images
    question: How do I put my product image into a PSD mockup?
  - id: list_mockups_api_v1_psd_mockups_get
    intent: List PSD mockups (v1 path)
    question: Which PSD mockups do I have on the v1 PSD mockups path?
  - id: get_mockup_detail_api_v1_psd_mockups__uuid__get
    intent: Get a PSD mockup (v1 path)
    question: What layers and colours does a PSD mockup have, from the v1 PSD mockups path?
  - id: update_mockup_api_v1_psd_mockups__uuid__patch
    intent: Rename a PSD mockup (v1 path)
    question: How do I rename a PSD mockup on the v1 PSD mockups path?
  - id: get_mockup_layers_api_v1_psd_mockups__uuid__layers_get
    intent: List layers of a PSD mockup (v1 path)
    question: Which layers are inside a PSD mockup, from the v1 PSD mockups path?
  - id: delete_mockup_api_v1_psd_mockups__mockup_uuid__delete
    intent: Delete a PSD mockup (v1 path)
    question: How do I delete a PSD mockup on the v1 PSD mockups path?
  - id: list_mockups_api_v1_mockups_get
    intent: List PSD mockups
    question: Which PSD templates have I saved?
  phrasing_ops: 12
  slug: sudomock-com-psd-mockups-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Open an embedded editor session and read what the customer produced in it.
  name: sudomock-com Studio API
  phrasing_intents:
  - id: create_studio_session_api_v1_studio_create_session_post
    intent: Open a Studio session for a mockup
    question: How do I open the Studio editor from my Shopify storefront?
  - id: get_studio_config_api_v1_studio_config_get
    intent: Get the Studio config
    question: What Studio appearance and controls are set for my API key?
  - id: update_studio_config_api_v1_studio_config_put
    intent: Update the Studio config
    question: How do I change the Studio appearance for my API key?
  - id: consume_action_api_v1_studio_actions_consume_post
    intent: Confirm a Studio render
    question: How do I confirm a Studio render was received?
  phrasing_ops: 4
  slug: sudomock-com-studio-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Render a mockup as a short video.
  name: sudomock-com Video mockups API
  phrasing_intents:
  - id: render_video_api_v1_renders_video_post
    intent: Render an animated video mockup
    question: How do I turn a PSD mockup into an animated video?
  phrasing_ops: 1
  slug: sudomock-com-video-mockups-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Inspect, replay and retry what those endpoints received.
  name: sudomock-com Webhook deliveries API
  phrasing_intents:
  - id: list_events_api_v1_webhook_endpoints_events_get
    intent: List all webhook deliveries across endpoints
    question: How do I see every webhook delivery across all my endpoints?
  - id: webhook_overview_api_v1_webhook_endpoints_overview_get
    intent: Get a delivery overview for all endpoints
    question: What is the overall webhook delivery success rate across all my endpoints?
  - id: list_deliveries_api_v1_webhook_endpoints__endpoint_id__deliveries_get
    intent: List deliveries for one endpoint
    question: How do I see the delivery history of a single webhook endpoint?
  - id: get_delivery_detail_api_v1_webhook_endpoints__endpoint_id__deliveries__delivery_id__get
    intent: Get a single webhook delivery
    question: How do I see the full request and response for one failed webhook delivery?
  - id: replay_delivery_api_v1_webhook_endpoints__endpoint_id__deliveries__delivery_id__replay_post
    intent: Re-send a single webhook delivery
    question: How do I resend one failed webhook delivery?
  - id: replay_failed_deliveries_api_v1_webhook_endpoints__endpoint_id__deliveries_replay_failed_post
    intent: Re-send all failed deliveries for an endpoint
    question: How do I bulk resend every failed delivery on one endpoint?
  phrasing_ops: 6
  slug: sudomock-com-webhook-deliveries-api
- baseURL: https://api.sudomock.com
  baseurl_source: declared
  description: Register signed endpoints and manage their secrets.
  name: sudomock-com Webhook endpoints API
  phrasing_intents:
  - id: create_webhook_endpoint_api_v1_webhook_endpoints_post
    intent: Create a webhook endpoint
    question: How do I receive photo-mockup events at my own URL?
  - id: list_webhook_endpoints_api_v1_webhook_endpoints_get
    intent: List webhook endpoints
    question: Which webhook endpoints are configured on my account?
  - id: get_webhook_endpoint_api_v1_webhook_endpoints__endpoint_id__get
    intent: Retrieve a webhook endpoint
    question: What URL and event types does a given endpoint have?
  - id: update_webhook_endpoint_api_v1_webhook_endpoints__endpoint_id__patch
    intent: Update a webhook endpoint
    question: How do I change which events an endpoint receives?
  - id: delete_webhook_endpoint_api_v1_webhook_endpoints__endpoint_id__delete
    intent: Delete a webhook endpoint
    question: How do I stop events being delivered to a URL?
  - id: rotate_webhook_secret_api_v1_webhook_endpoints__endpoint_id__rotate_secret_post
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret on an endpoint?
  - id: send_test_event_api_v1_webhook_endpoints__endpoint_id__test_post
    intent: Send a test event to an endpoint
    question: How do I check that my endpoint receives signed events?
  phrasing_ops: 7
  slug: sudomock-com-webhook-endpoints-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/sudomock-com/capabilities/sudomock-com-capability-edges.yml
  title: sudomock-com Business Capability Map
  type: CapabilityMap
  url: capabilities/sudomock-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/sudomock-com/well-known/sudomock-com-sudomock-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sudomock-com-sudomock-security.txt
- group: auth
  href: https://artifacts.apis.io/sudomock-com/well-known/sudomock-com-n8n-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sudomock-com-n8n-security.txt
- group: agent
  href: https://artifacts.apis.io/sudomock-com/agentic-access/sudomock-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sudomock-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sudomock-com/rate-limits/sudomock-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sudomock-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sudomock-com/rules/sudomock-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sudomock-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sudomock-com/json-ld/sudomock-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sudomock-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sudomock-com/vocabulary/sudomock-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sudomock-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sudomock-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sudomock-com/data-model/sudomock-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sudomock-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sudomock-com/conventions/sudomock-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sudomock-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sudomock-com/conventions/sudomock-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sudomock-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sudomock-com/authentication/sudomock-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sudomock-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sudomock-com/conformance/sudomock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sudomock-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sudomock-com/llms/sudomock-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sudomock-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sudomock-com/well-known/sudomock-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sudomock-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sudomock-com/hosts/sudomock-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sudomock-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sudomock-com/vendors/sudomock-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sudomock-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/sudomock-com/packages/sudomock-com-packages.yml
  title: ''
  type: SDKs
  url: packages/sudomock-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sudomock-com/packages/sudomock-com-packages.yml
  title: ''
  type: Packages
  url: packages/sudomock-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sudomock.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://sudomock.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sudomock.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://sudomock.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://sudomock.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://sudomock.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sudomock.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sudomock.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://sudomock.com/docs/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/sudomock-com/security/sudomock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sudomock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sudomock.com/
- group: commercial
  href: https://artifacts.apis.io/sudomock-com/terms/sudomock-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sudomock-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sudomock-com/privacy/sudomock-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sudomock-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sudomock-com/eligibility/sudomock-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sudomock-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sudomock-com/ai-preferences/sudomock-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sudomock-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sudomock-com/data-license/sudomock-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sudomock-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sudomock.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: SudoMock provides a RESTful mockup rendering API that transforms PSD templates and product photos into realistic product images. Developers can integrate the service via simple HTTP calls or official SDKs for Node and Python. The platform supports bulk mockup generation, async rendering, webhooks, and no‑code integrations with Shopify, WooCommerce, and other e‑commerce platforms. With a free tier of 500 credits and paid plans for higher volume, SudoMock enables automated product photography for print‑on‑demand businesses, designers, and developers.
image: https://sudomock.com/og-image.png
json_schemas:
- name: BackgroundRemovalRequest
  property_count: 4
  slug: sudomock-com-background-removal-request
- name: BackgroundRemovalResponse
  property_count: 2
  slug: sudomock-com-background-removal-response
- name: CreateSessionRequest
  property_count: 9
  slug: sudomock-com-create-session-request
- name: FontResponse
  property_count: 11
  slug: sudomock-com-font-response
- name: JobStatusResponse
  property_count: 13
  slug: sudomock-com-job-status-response
- name: MeResponse
  property_count: 2
  slug: sudomock-com-me-response
- name: PhotoMockupCreateAcceptedResponse
  property_count: 4
  slug: sudomock-com-photo-mockup-create-accepted-response
- name: PhotoMockupCreateRequest
  property_count: 5
  slug: sudomock-com-photo-mockup-create-request
- name: PhotoMockupDetailResponse
  property_count: 2
  slug: sudomock-com-photo-mockup-detail-response
- name: PhotoMockupList
  property_count: 5
  slug: sudomock-com-photo-mockup-list
- name: PhotoMockupPrintAreasUpdateResponse
  property_count: 2
  slug: sudomock-com-photo-mockup-print-areas-update-response
- name: PhotoMockupRender
  property_count: 3
  slug: sudomock-com-photo-mockup-render
- name: RenderRequest
  property_count: 8
  slug: sudomock-com-render-request
- name: VideoRenderRequest
  property_count: 6
  slug: sudomock-com-video-render-request
- name: WebhookDeliveryDetailResponse
  property_count: 14
  slug: sudomock-com-webhook-delivery-detail-response
- name: WebhookEndpointCreateRequest
  property_count: 4
  slug: sudomock-com-webhook-endpoint-create-request
- name: WebhookEndpointResponse
  property_count: 9
  slug: sudomock-com-webhook-endpoint-response
- name: WebhookEndpointSecretResponse
  property_count: 9
  slug: sudomock-com-webhook-endpoint-secret-response
- name: WebhookEndpointUpdateRequest
  property_count: 5
  slug: sudomock-com-webhook-endpoint-update-request
- name: WebhookTestEventResponse
  property_count: 3
  slug: sudomock-com-webhook-test-event-response
jsonld:
- class_count: 120
  name: Sudomock Com Context
  property_count: 257
  slug: sudomock-com-context
layout: provider
modified: '2026-10-31'
name: sudomock-com
nav: Providers
network: true
overview: 'sudomock-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Background removal API, Fonts API, and 7 more. Tagged areas include Mockup, PSD, E-Commerce, and Automation.


  The sudomock-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  sudomock-com''s developer surface includes authentication, changelog, engineering blog, getting-started guide, API reference, and 32 more developer resources.'
plans:
- name: sudomock-com Plans Pricing
  plan_count: 0
  slug: sudomock-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: sudomock-com Rate Limits
  slug: sudomock-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: sudomock-com API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: sudomock-com-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.75
  coverage:
    artifact_dirs: 44
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sudomock-com/sudomock-com-2026-11-03T143959.png
security:
- kind: authentication
  name: sudomock-com Authentication
  slug: sudomock-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sudomock-com Domain Security
  slug: sudomock-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: upload-render
  slug: sudomock-com-upload-render
  url: https://artifacts.apis.io/sudomock-com/skills/sudomock-com-upload-render.md
slug: sudomock-com
tags:
- Mockup
- PSD
- E-Commerce
- Automation
website: https://sudomock.com/
---
