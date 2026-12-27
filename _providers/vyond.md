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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Vyond Agentic Access
  operation_count: 20
  slug: vyond-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: APIs for content generation
  name: Vyond Content Generation API
  phrasing_intents:
  - id: ContentGenerationController.createGeneration
    intent: Generate a video from text or a file
    question: How do I generate a video from a script or text description?
  - id: ContentGenerationV2Controller.createGeneration
    intent: Generate a video with Vyond Go or AI Avatar
    question: Can I generate a video with Vyond Go or an AI Avatar?
  - id: ContentGenerationV2Controller.getGeneration
    intent: Get a video generation task
    question: Has my video generation finished?
  phrasing_ops: 3
  slug: vyond-content-generation-api
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: APIs for getting parameters information
  name: Vyond Parameter API
  phrasing_intents:
  - id: ParameterController.getParameters
    intent: Get API parameter information
    question: What data type and valid values does an API parameter have?
  phrasing_ops: 1
  slug: vyond-parameter-api
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: SCIM 2.0 APIs
  name: Vyond SCIM API
  phrasing_intents:
  - id: ScimController.getUsers
    intent: List users in the account
    question: Which users are in my Vyond account?
  - id: ScimController.createUser
    intent: Create a user in the account
    question: How do I provision a new user into the account?
  - id: ScimController.getUser
    intent: Get a user by ID
    question: What are the details of a specific user?
  - id: ScimController.updateUser
    intent: Replace a user's profile
    question: How do I fully replace a user's profile with new details?
  - id: ScimController.patchUser
    intent: Patch individual user attributes
    question: Can I change just one field of a user, like their email?
  - id: ScimController.getSchemas
    intent: List SCIM schemas
    question: What SCIM schemas does the account support?
  - id: ScimController.getSchema
    intent: Get a SCIM schema
    question: What does a particular SCIM schema contain?
  phrasing_ops: 7
  slug: vyond-scim-api
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: 'APIs for creating and tracking Turbo video generation tasks. Turbo lets you generate a video from a text prompt, optionally grounded on reference files (e.g. `.txt`, `.pdf`, `.docx`, `.pptx`). Submit '
  name: Vyond Turbo API
  phrasing_intents:
  - id: TurboController.createTurbo
    intent: Generate a video with Turbo
    question: How do I generate a video from a prompt with Turbo?
  - id: TurboController.getTurbo
    intent: Get a Turbo video generation
    question: Has my Turbo video finished generating?
  phrasing_ops: 2
  slug: vyond-turbo-api
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: APIs related to user
  name: Vyond User API
  phrasing_intents:
  - id: UserController.getUser
    intent: Get the current user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: vyond-user-api
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: The Video API from Vyond — 1 operation(s) for video.
  name: Vyond Video API
  phrasing_intents:
  - id: VideoController.getVideoExportDownload
    intent: Get a video export download URL
    question: Where do I get the download link for a completed video export?
  phrasing_ops: 1
  slug: vyond-video-api
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: APIs for video export
  name: Vyond Video Export API
  phrasing_intents:
  - id: VideoController.exportVideo
    intent: Export a video in a format and resolution
    question: How do I export a Vyond video as MP4 at a specific resolution?
  phrasing_ops: 1
  slug: vyond-video-export-api
- baseURL: https://api.vyond.com
  baseurl_source: declared
  description: 'APIs for managing webhook ## Verifying Vyond Signatures Vyond webhook events are sent with a signature, which the destination server can use to verify that the events are authentic from Vyond. It is r'
  name: Vyond Webhook API
  phrasing_intents:
  - id: WebhookController.getWebhooks
    intent: List my webhooks
    question: Which webhooks have I registered?
  - id: WebhookController.createWebhook
    intent: Register a webhook
    question: How do I get notified when a video is published?
  - id: WebhookController.updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: WebhookController.deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 4
  slug: vyond-webhook-api
arazzos:
- description: Read the parameter vocabulary, create a Vyond Go or AI-avatar content generation, poll the task to completion, export the resulting video, then retrieve the expiring download URL.
  name: Generate a Vyond video and export it
  slug: vyond-generate-and-export-video
- description: Discover the SCIM schemas, search for an existing user by filter, create the user, then deactivate them with a PATCH.
  name: Provision and deactivate a Vyond user over SCIM 2.0
  slug: vyond-scim-provision-user
- description: Register a webhook subscription for Turbo events, submit a text prompt to Turbo, and poll the task as a fallback until it reaches a terminal status.
  name: Turbo text-to-video with a webhook subscription
  slug: vyond-turbo-with-webhook
artifact_total: 34
asyncapis:
- description: ''
  name: Vyond Webhooks
  slug: vyond-webhooks
collections:
- collection_type: open
  name: Vyond API Documentation Content Generation API
  slug: open-vyond-content-generation-api
- collection_type: open
  name: Vyond API Documentation
  slug: open-vyond-openapi-original
- collection_type: open
  name: Vyond API Documentation Parameter API
  slug: open-vyond-parameter-api
- collection_type: open
  name: Vyond API Documentation SCIM API
  slug: open-vyond-scim-api
- collection_type: open
  name: Vyond API Documentation Turbo API
  slug: open-vyond-turbo-api
- collection_type: open
  name: Vyond API Documentation User API
  slug: open-vyond-user-api
- collection_type: open
  name: Vyond API Documentation Video API
  slug: open-vyond-video-api
- collection_type: open
  name: Vyond API Documentation Video Export API
  slug: open-vyond-video-export-api
- collection_type: open
  name: Vyond API Documentation Webhook API
  slug: open-vyond-webhook-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vyond.com/feed/
- group: commercial
  href: https://artifacts.apis.io/vyond/plans/vyond-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vyond-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vyond/capabilities/vyond-capability-edges.yml
  title: Vyond Business Capability Map
  type: CapabilityMap
  url: capabilities/vyond-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vyond/agentic-access/vyond-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vyond-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vyond/security/vyond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vyond-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vyond/authentication/vyond-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vyond-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.vyond.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.vyond.com/doc/
- group: docs
  title: ''
  type: APIReference
  url: https://api.vyond.com/doc/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.vyond.com/hc/en-us/articles/51873650828052-How-do-I-use-the-Vyond-API
- group: operate
  title: ''
  type: Support
  url: https://help.vyond.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.vyond.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.vyond.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vyond.com/plans/
- group: start
  title: ''
  type: SignUp
  url: https://think.vyond.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vyond.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vyond.com/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.vyond.com/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.vyond.com/trust-center/
- group: operate
  title: ''
  type: ChangeLog
  url: https://product.vyond.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/vyond_stock/
- group: build
  href: https://artifacts.apis.io/vyond/packages/vyond-packages.yml
  title: ''
  type: Packages
  url: packages/vyond-packages.yml
- group: agent
  href: https://artifacts.apis.io/vyond/well-known/vyond-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vyond-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vyond/mcp/vyond-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/vyond-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vyond/llms/vyond-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vyond-llms.txt
- group: other
  href: https://artifacts.apis.io/vyond/overlays/vyond-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vyond-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/vyond/conformance/vyond-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vyond-conformance.yml
- group: design
  href: https://artifacts.apis.io/vyond/errors/vyond-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vyond-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vyond/lifecycle/vyond-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vyond-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/vyond/scopes/vyond-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vyond-scopes.yml
- group: design
  href: https://artifacts.apis.io/vyond/conventions/vyond-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vyond-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vyond/security/vyond-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vyond-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/vyond/changelog/vyond-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vyond-changelog.yml
- group: design
  href: https://artifacts.apis.io/vyond/data-model/vyond-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vyond-data-model.yml
- group: design
  href: https://artifacts.apis.io/vyond/asyncapi/vyond-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vyond-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vyond/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vyond/arazzo/vyond-generate-and-export-video.yml
  title: Generate a Vyond video and export it
  type: Arazzo
  url: arazzo/vyond-generate-and-export-video.yml
- group: design
  href: https://artifacts.apis.io/vyond/arazzo/vyond-turbo-with-webhook.yml
  title: Turbo text-to-video with a webhook subscription
  type: Arazzo
  url: arazzo/vyond-turbo-with-webhook.yml
- group: design
  href: https://artifacts.apis.io/vyond/arazzo/vyond-scim-provision-user.yml
  title: Provision and deactivate a Vyond user over SCIM 2.0
  type: Arazzo
  url: arazzo/vyond-scim-provision-user.yml
- group: commercial
  href: https://artifacts.apis.io/vyond/terms/vyond-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vyond-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vyond/privacy/vyond-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vyond-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vyond/eligibility/vyond-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vyond-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vyond/ai-preferences/vyond-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vyond-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vyond/data-license/vyond-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vyond-data-license.yml
created: '2026-08-05'
description: 'Vyond is a business video creation platform — formerly GoAnimate — used by enterprise learning, HR, sales enablement and internal-communications teams to produce animated, AI-avatar, mixed-media and screen-recorded video. Alongside the Vyond Studio web application and the generative Vyond Go and Turbo products, Vyond publishes a public OpenAPI 3.0 contract at api.vyond.com/doc/ covering two distinct surfaces: a versioned REST API (/rest/{version}/) for content generation, Turbo text-to-video tasks, video export, parameter lookup and HMAC-signed webhook subscriptions, and a SCIM 2.0 API (/scim/v2/) for enterprise user provisioning against identity providers such as Okta. Access is bearer-token based — API tokens for SCIM, OAuth 2.0 access tokens for REST — and is scoped per feature (VYOND_GO, VIDEO_EXPORT).'
finops:
- has_sources: true
  method: derived
  name: Vyond Finops
  primary_unit: user
  service_category: ''
  slug: vyond-finops
  template: false
image: https://www.vyond.com/wp-content/uploads/2025/05/vyond-social-promo-card-1200x630-1.webp
layout: provider
modified: '2026-10-06'
name: Vyond
nav: Providers
network: true
overview: 'Vyond publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Content Generation API, Parameter API, SCIM API, and 5 more. Tagged areas include Video, Animation, Video Generation, Artificial Intelligence, and E-Learning.


  The Vyond catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Vyond''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Vyond Plans Pricing
  plan_count: 4
  slug: vyond-plans-pricing
- name: Vyond Price Estimates
  plan_count: 0
  slug: vyond-price-estimates
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Vyond API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 8
  slug: vyond-rules
scopes:
- name: Vyond Scopes
  scope_count: 2
  slug: vyond-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 17.9
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.39
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 69.4
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vyond/vyond-2026-08-17T082830.png
security:
- kind: authentication
  name: Vyond Authentication
  slug: vyond-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vyond Domain Security
  slug: vyond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vyond Trust Center
  slug: vyond-trust-center
  summary_line: ISO/IEC 27001:2022, FedRAMP, PCI DSS Level 1, EU-U.S. Data Privacy Framework, Swiss-U.S. Data Privacy Framework, GDPR, CCPA, VPAT / Section 508 (ACR)
skill_count: 4
skills:
- name: Generate a Vyond video and export it
  slug: vyond-generate-and-export-video
  url: https://artifacts.apis.io/vyond/skills/vyond-generate-and-export-video.md
- name: Provision Vyond users over SCIM 2.0
  slug: vyond-scim-user-provisioning
  url: https://artifacts.apis.io/vyond/skills/vyond-scim-user-provisioning.md
- name: Generate a video from a text prompt with Vyond Turbo
  slug: vyond-turbo-text-to-video
  url: https://artifacts.apis.io/vyond/skills/vyond-turbo-text-to-video.md
- name: Subscribe to Vyond webhooks and verify the signature
  slug: vyond-verify-webhook-signature
  url: https://artifacts.apis.io/vyond/skills/vyond-verify-webhook-signature.md
slug: vyond
tags:
- Video
- Animation
- Video Generation
- Artificial Intelligence
- E-Learning
- Learning and Development
- Content Generation
- SCIM
- Identity Provisioning
- Webhook
- Enterprise
- Media
website: https://www.vyond.com/
---
