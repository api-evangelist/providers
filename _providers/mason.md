---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Mason Agentic Access
  operation_count: 16
  slug: mason-agentic-access
  summary_line: 16 operations · 11 acting
api_count: 6
apis:
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Apps API from Mason — 2 operation(s) for apps.
  name: Mason Apps API
  phrasing_intents:
  - id: Create_an_app_v1_app_post
    intent: Create a new app
    question: How do I create a new app for my team?
  - id: Get_app_v1_app_get
    intent: Get my app's details
    question: What are the details of my registered app?
  - id: Delete_app_v1_app__app_id__delete
    intent: Delete an app
    question: How do I delete an app I no longer use?
  phrasing_ops: 3
  slug: mason-apps-api
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Create Image API from Mason — 1 operation(s) for create image.
  name: Mason Create Image API
  phrasing_intents:
  - id: Generation_api_v1_genie_images_post
    intent: Generate an image from a template
    question: How do I generate an image from a template?
  phrasing_ops: 1
  slug: mason-create-image-api
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Images API from Mason — 2 operation(s) for images.
  name: Mason Images API
  phrasing_intents:
  - id: Creative_task_v1_task_creative_post
    intent: Generate a batch of creatives
    question: How do I generate a batch of creatives asynchronously?
  - id: Creative_task_status_v1_creative_status_post
    intent: Check creative generation task status
    question: How far along is my creative generation batch?
  phrasing_ops: 2
  slug: mason-images-api
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Retrieve an Image API from Mason — 1 operation(s) for retrieve an image.
  name: Mason Retrieve an Image API
  phrasing_intents:
  - id: Get_Image_api_v1_genie_images__uid__get
    intent: Check a generation image's status
    question: Has my image generation finished?
  phrasing_ops: 1
  slug: mason-retrieve-an-image-api
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Search API from Mason — 1 operation(s) for search.
  name: Mason Search API
  phrasing_intents:
  - id: Asset_Search_v1_search_get
    intent: Search the assets store
    question: How do I find an image or video in the Mason assets store?
  phrasing_ops: 1
  slug: mason-search-api
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Template Mappings API from Mason — 1 operation(s) for template mappings.
  name: Mason Template Mappings API
  phrasing_intents:
  - id: Get_Template_Mappings_api_v1_genie_template__template_id__get
    intent: Get a template's mappings
    question: Which mappings does a template use?
  phrasing_ops: 1
  slug: mason-template-mappings-api
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Tiered Discounts API from Mason — 4 operation(s) for tiered discounts.
  name: Mason Tiered Discounts API
  phrasing_intents:
  - id: create_tiered_discounts_api_v1_scrooge_tiered_discounts_put
    intent: Create tiered discounts for a store
    question: How do I set up tiered discounts that apply to specific collections?
  - id: create_bulk_discounts_api_v1_scrooge_discounts_bulk_put
    intent: Create many discounts in one request
    question: Can I create tiered, BxGy and timed discounts in a single bulk request?
  - id: cleanup_tiered_discounts_api_v1_scrooge_discounts_bulk_delete_put
    intent: Delete tiered discounts in bulk
    question: How do I remove tiered discounts from several collections at once?
  - id: cleanup_tiered_discounts_api_v1_scrooge_tiered_discounts_delete_put
    intent: Delete tiered discounts for a store
    question: Can I remove tiered discounts from a store?
  phrasing_ops: 4
  slug: mason-tiered-discounts-api
- baseURL: https://api.getmason.io
  baseurl_source: declared
  description: The Webhooks API from Mason — 2 operation(s) for webhooks.
  name: Mason Webhooks API
  phrasing_intents:
  - id: Register_a_Webhook_v1_webhook_post
    intent: Register a webhook
    question: How do I send webhook notifications to my own endpoint?
  - id: Get_Webhook_v1_webhook_get
    intent: List registered webhooks
    question: Which webhooks are registered on my workspace?
  - id: Delete_Webhook_v1_webhook__id__delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving notifications?
  phrasing_ops: 3
  slug: mason-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Mason Webhooks
  slug: mason-webhooks
collections:
- collection_type: open
  name: Mason Apps API
  slug: open-mason-apps-api
- collection_type: open
  name: Mason Apps Create Image API
  slug: open-mason-create-image-api
- collection_type: open
  name: Mason Apps Images API
  slug: open-mason-images-api
- collection_type: open
  name: Mason Apps Retrieve an Image API
  slug: open-mason-retrieve-an-image-api
- collection_type: open
  name: Mason Apps Search API
  slug: open-mason-search-api
- collection_type: open
  name: Mason Apps Template Mappings API
  slug: open-mason-template-mappings-api
- collection_type: open
  name: Mason Apps Tiered Discounts API
  slug: open-mason-tiered-discounts-api
- collection_type: open
  name: Mason Apps Webhooks API
  slug: open-mason-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/mason/plans/mason-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mason-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mason/capabilities/mason-capability-edges.yml
  title: Mason Business Capability Map
  type: CapabilityMap
  url: capabilities/mason-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mason/overlays/mason-apps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mason-apps-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/mason/security/mason-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mason-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://getmason.io/security/
- group: auth
  href: https://artifacts.apis.io/mason/security/mason-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mason-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mason/agentic-access/mason-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mason-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mason/scopes/mason-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mason-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mason/authentication/mason-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mason-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://getmason.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.getmason.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getmason.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://www.getmason.dev/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.getmason.dev/docs/getting-to-know-mason
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getmason.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://getmason.io/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://getmason.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.getmason.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmason.io/termsofuse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmason.io/privacypolicy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kubric
- group: agent
  href: https://artifacts.apis.io/mason/llms/mason-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mason-llms.txt
- group: design
  href: https://artifacts.apis.io/mason/errors/mason-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mason-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mason/conventions/mason-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mason-conventions.yml
- group: design
  href: https://artifacts.apis.io/mason/data-model/mason-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mason-data-model.yml
- group: design
  href: https://artifacts.apis.io/mason/asyncapi/mason-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mason-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mason/mcp/mason-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mason-mcp.yml
- group: design
  href: https://artifacts.apis.io/mason/conformance/mason-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mason-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mason/well-known/mason-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mason-well-known.yml
- group: design
  href: https://artifacts.apis.io/mason/lifecycle/mason-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mason-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mason/changelog/mason-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mason-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mason/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mason/terms/mason-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mason-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mason/privacy/mason-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mason-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mason/eligibility/mason-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mason-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mason/ai-preferences/mason-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mason-ai-preferences.yml
created: '2026-07-17'
description: Mason (getmason.io), the company behind the ModeMagic Shopify app, is an AI-powered "agentic shopping engine" for ecommerce brands. Built by Kubric, the platform pairs merchandising, promotion, conversion and gamification AI agents with a developer platform for programmatic creative generation and commerce automation. Its public developer hub at getmason.dev documents a REST API (OAuth2 bearer, base host https://api.getmason.io) spanning app provisioning, template-driven image/creative generation (Genie), long-running creative tasks, asset search, webhook subscriptions, and a promotion/discount engine (Scrooge) for tiered, bulk and Buy-X-Get-Y discounts, plus a custom-checkout integration contract. Surfaced as a portfolio company of Accel, GGV Capital, Point Nine and Y Combinator; this profile was enriched by the API Evangelist pipeline from Mason's published OpenAPI, llms.txt and developer documentation.
finops:
- has_sources: true
  method: derived
  name: Mason Finops
  primary_unit: orders
  service_category: ''
  slug: mason-finops
  template: false
image: https://media.getmason.io/api/assetlib/e5067013-1809-44f3-8847-8d66857625c7.png
layout: provider
modified: '2026-07-20'
name: Mason
nav: Providers
network: true
overview: 'Mason publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Apps API, Create Image API, Images API, and 5 more. Tagged areas include Company, E-Commerce, Commerce, Artificial Intelligence, and Agents.


  The Mason catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mason''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Mason Plans Pricing
  plan_count: 3
  slug: mason-plans-pricing
- name: Mason Price Estimates
  plan_count: 0
  slug: mason-price-estimates
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Mason API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: mason-rules
scopes:
- name: Mason Scopes
  scope_count: 0
  slug: mason-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.13
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mason/mason-2026-07-25T230331.png
security:
- kind: authentication
  name: Mason Authentication
  slug: mason-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Mason Domain Security
  slug: mason-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mason Vulnerability Disclosure
  slug: mason-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: Create and clean up store discounts
  slug: mason-create-store-discounts
  url: https://artifacts.apis.io/mason/skills/mason-create-store-discounts.md
- name: Generate a creative image from a template
  slug: mason-generate-creative-image
  url: https://artifacts.apis.io/mason/skills/mason-generate-creative-image.md
- name: Subscribe to Mason events with webhooks
  slug: mason-manage-webhooks
  url: https://artifacts.apis.io/mason/skills/mason-manage-webhooks.md
slug: mason
tags:
- Company
- E-Commerce
- Commerce
- Artificial Intelligence
- Agents
- Content Generation
- Discounts
- Promotions
- Webhook
- Shopify
website: https://getmason.io/
---
