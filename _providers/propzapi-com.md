---
access_model:
  confidence: high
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
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: propzapi-com Agentic Access
  operation_count: 22
  slug: propzapi-com-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- description: REST API for rendering HTML/CSS templates into images and PDFs.
  name: propzapi API
  slug: propzapi-api
- baseURL: https://api.propzapi.com
  baseurl_source: declared
  description: The account API from propzapi-com — 2 operation(s) for account.
  name: propzapi-com Account API
  phrasing_intents:
  - id: register_v1_register_post
    intent: Get a free API key with credits
    question: How do I get a free API key with 50 credits?
  - id: account_v1_account_get
    intent: Check my plan and credit balance
    question: How many credits do I have left on my account?
  phrasing_ops: 2
  slug: propzapi-com-account-api
- baseURL: https://api.propzapi.com
  baseurl_source: declared
  description: The billing API from propzapi-com — 2 operation(s) for billing.
  name: propzapi-com Billing API
  phrasing_intents:
  - id: subscribe_billing_subscribe_post
    intent: Start a paid subscription
    question: How do I sign up for a paid plan?
  - id: topup_billing_topup_post
    intent: Buy a one-time image pack
    question: Can I buy a single pack of images without a subscription?
  phrasing_ops: 2
  slug: propzapi-com-billing-api
- baseURL: https://api.propzapi.com
  baseurl_source: declared
  description: The images API from propzapi-com — 7 operation(s) for images.
  name: propzapi-com Images API
  phrasing_intents:
  - id: list_templates_v1_templates_get
    intent: List image templates
    question: Which built-in and custom image templates do I have?
  - id: create_template_ep_v1_templates_post
    intent: Create a reusable image template
    question: How do I save a reusable image template with placeholders?
  - id: create_image_v1_images_post
    intent: Render an image from a template and data
    question: How do I generate a social-card image from a template and my text?
  - id: create_images_batch_v1_images_batch_post
    intent: Render many images in one batch
    question: Can I generate a card for every row of a list in one request?
  - id: create_screenshot_v1_screenshot_post
    intent: Screenshot a public web page
    question: How do I capture a screenshot of a public web page?
  - id: preview_template_v1_templates_preview_post
    intent: Preview a template without spending a credit
    question: Can I see how a template will look with my data before rendering it?
  - id: embed_url_v1_embed_url_post
    intent: Sign a GET URL for a template render
    question: How do I get a signed link to embed a template render?
  - id: get_template_ep_v1_templates__tid__get
    intent: Get one image template
    question: What HTML and variables does a specific template use?
  phrasing_ops: 10
  slug: propzapi-com-images-api
- baseURL: https://api.propzapi.com
  baseurl_source: declared
  description: The meta API from propzapi-com — 2 operation(s) for meta.
  name: propzapi-com Meta API
  phrasing_intents:
  - id: health_health_head
    intent: Check the service is up
    question: Is the Propz API up right now?
  - id: headHealth
    intent: Check the service is up with a HEAD request
    question: Can I send a HEAD request to check the API is up?
  - id: og_preview_v1_og_preview_get
    intent: Read a page's Open Graph tags
    question: What title and image does a web page have for social sharing?
  phrasing_ops: 3
  slug: propzapi-com-meta-api
- baseURL: https://api.propzapi.com
  baseurl_source: declared
  description: The qr API from propzapi-com — 3 operation(s) for qr.
  name: propzapi-com Qr API
  phrasing_intents:
  - id: qr_create_v1_qr_post
    intent: Create a dynamic QR code
    question: How do I generate a QR code that I can track?
  - id: qr_list_v1_qr_get
    intent: List my dynamic QR codes
    question: Which dynamic QR codes have I created?
  - id: qr_update_v1_qr__code__patch
    intent: Re-point a dynamic QR code
    question: Can I change where an existing dynamic QR code points?
  - id: qr_delete_v1_qr__code__delete
    intent: Delete a dynamic QR code
    question: How do I remove a dynamic QR code I no longer need?
  - id: qr_stats_v1_qr__code__analytics_get
    intent: Get scan analytics for a QR code
    question: How many scans has a particular QR code had?
  phrasing_ops: 5
  slug: propzapi-com-qr-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/propzapi-com/agentic-access/propzapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propzapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/propzapi-com/plans/propzapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propzapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/propzapi-com/rules/propzapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/propzapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/propzapi-com/json-ld/propzapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propzapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/propzapi-com/vocabulary/propzapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propzapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propzapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propzapi-com/data-model/propzapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propzapi-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://propzapi.com/contact
- group: auth
  href: https://artifacts.apis.io/propzapi-com/authentication/propzapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propzapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/propzapi-com/errors/propzapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propzapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propzapi-com/conformance/propzapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propzapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propzapi-com/llms/propzapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propzapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/propzapi-com/mcp/propzapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/propzapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/propzapi-com/mcp/propzapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propzapi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/propzapi-com/well-known/propzapi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/propzapi-com-security.txt
- group: auth
  href: https://artifacts.apis.io/propzapi-com/well-known/propzapi-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/propzapi-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/propzapi-com/well-known/propzapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propzapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/propzapi-com/hosts/propzapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propzapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/propzapi-com/vendors/propzapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propzapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/propzapi-com/packages/propzapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/propzapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/propzapi-com/packages/propzapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/propzapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propzapi.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propzapi.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/propzapi-com/security/propzapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/propzapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/propzapi-com/security/propzapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propzapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propzapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://propzapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.propzapi.com/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://propzapi.com/app
- group: commercial
  title: ''
  type: Pricing
  url: https://propzapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://propzapi.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://propzapi.com/app?login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paperandbeyond23-gif
created: '2026-10-31'
description: Propzapi provides a RESTful image generation API that renders HTML/CSS templates into PNG, JPEG, WebP, or PDF images. Designed for developers and AI agents, it offers a free trial with 50 images, pay‑as‑you‑go pricing, and no credit‑card requirement. The service includes built‑in templates, customizable rendering options, and an MCP tool for seamless integration with Claude, Cursor, and other AI platforms. It emphasizes low latency, high fidelity, and transparent credit metering, making it suitable for social cards, Open Graph images, certificates, and more.
finops:
- has_sources: true
  method: derived
  name: propzapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: propzapi-com-finops
  template: true
image: https://propzapi.com/logo.png?v=2
jsonld:
- class_count: 2
  name: Propzapi Com Context
  property_count: 6
  slug: propzapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.propzapi.com.
  name: propzapi-com MCP Server
  slug: propzapi-com-mcp-yml
modified: '2026-10-31'
name: propzapi-com
nav: Providers
network: true
overview: 'propzapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Billing API, Images API, and 3 more. Tagged areas include Company, Image Generation, Rendering, and AI Agents.


  The propzapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  propzapi-com''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, signup flow, and 27 more developer resources.'
plans:
- name: propzapi-com Plans Pricing
  plan_count: 4
  slug: propzapi-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: propzapi-com Rate Limits
  slug: propzapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: propzapi-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: propzapi-com-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 17.9
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 37
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 35.6
    contract_quality: 47.1
    developer_ergonomics: 38.8
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/propzapi-com/propzapi-com-2026-11-03T141638.png
security:
- kind: authentication
  name: propzapi-com Authentication
  slug: propzapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: propzapi-com Domain Security
  slug: propzapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: propzapi-com Vulnerability Disclosure
  slug: propzapi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: generate-image
  slug: propzapi-com-generate_image
  url: https://artifacts.apis.io/propzapi-com/skills/propzapi-com-generate_image.md
- name: list-templates
  slug: propzapi-com-list_templates
  url: https://artifacts.apis.io/propzapi-com/skills/propzapi-com-list_templates.md
slug: propzapi-com
tags:
- Company
- Image Generation
- Rendering
- AI Agents
website: https://propzapi.com/
---
