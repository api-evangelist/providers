---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: gotolstoy-com Agentic Access
  operation_count: 37
  slug: gotolstoy-com-agentic-access
  summary_line: 37 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gotolstoy.com
  baseurl_source: declared
  description: AI tool invocations (LLM, image, audio)
  name: gotolstoy-com AI Tools API
  phrasing_intents:
  - id: ai-tools_textToImage
    intent: Generate an image from a text prompt
    question: How do I turn a text prompt into a picture with Flux 2 or Nano Banana?
  - id: ai-tools_editImage
    intent: Edit an existing image with a text prompt
    question: Can I change part of an existing image by describing what to add or remove?
  - id: ai-tools_animateImage
    intent: Animate a still image into a video
    question: How do I make a still photo move and become a short video?
  - id: ai-tools_textToVideo
    intent: Generate a video from a text prompt
    question: Can I generate a full video from a written description?
  - id: ai-tools_multiImage2Video
    intent: Create a video from several images
    question: How do I turn a sequence of still images into a video?
  - id: ai-tools_upscaleImage
    intent: Upscale an image's resolution
    question: How do I make a blurry image clearer by increasing its resolution?
  - id: ai-tools_editCameraAngle
    intent: Rotate or tilt the camera angle of an image
    question: Can I make a photo look like it was shot from a different camera angle?
  - id: ai-tools_analyzeMedia
    intent: Analyze media with AI
    question: Can I get an AI analysis of a video or a set of media files?
  phrasing_ops: 21
  slug: gotolstoy-com-ai-tools-api
- baseURL: https://api.gotolstoy.com
  baseurl_source: declared
  description: 'Product catalog: search, media, Shopify collections'
  name: gotolstoy-com Products API
  phrasing_intents:
  - id: products_getProduct
    intent: Get a product by external ID
    question: How do I look up a product in my store by its external ID?
  - id: products_getProductMedia
    intent: Get media for a product
    question: Where do I get the images and videos for a product?
  - id: products_searchProductsCursor
    intent: Search products with cursor pagination
    question: How do I search products in my store with cursor pagination?
  - id: products_getProductsCount
    intent: Count products in a store
    question: How many products are in my store?
  - id: products_getProductCategoryBucketCounts
    intent: Count products per category
    question: How many products fall into each category of my store?
  - id: products_getCollections
    intent: List Shopify collections
    question: Which Shopify collections exist in my store?
  - id: products_getProductCollections
    intent: List collections a product belongs to
    question: Which collections is a given product in?
  - id: products_getCollectionProducts
    intent: List products in a Shopify collection
    question: How do I pull all the products from a Shopify collection into my agent?
  phrasing_ops: 8
  slug: gotolstoy-com-products-api
- baseURL: https://api.gotolstoy.com
  baseurl_source: declared
  description: Stores connected to the authenticated workspace
  name: gotolstoy-com Stores API
  phrasing_intents:
  - id: stores_listStores
    intent: List stores and app URLs
    question: Which stores and app URLs can my API key access?
  phrasing_ops: 1
  slug: gotolstoy-com-stores-api
- baseURL: https://api.gotolstoy.com
  baseurl_source: declared
  description: Studio-generated asset management
  name: gotolstoy-com Studio API
  phrasing_intents:
  - id: studio_getDraftStudioAssetCountsByProductIds
    intent: Count draft assets for products
    question: How many draft studio assets exist for a set of product IDs?
  - id: studio_getStudioAssetComments
    intent: List team comments on a studio image
    question: What comments have my team left on a studio image?
  - id: studio_createStudioAssetComment
    intent: Comment or reply on a studio image
    question: How do I leave a comment on a studio image?
  phrasing_ops: 3
  slug: gotolstoy-com-studio-api
- baseURL: https://api.gotolstoy.com
  baseurl_source: declared
  description: VOD asset search and mutations
  name: gotolstoy-com Video API
  phrasing_intents:
  - id: video_searchVodByIds
    intent: Get VOD assets by ID
    question: Can I fetch several VOD assets by their IDs in one call?
  - id: video_searchVodAssetsByProductId
    intent: List VOD assets for a product
    question: Which videos are available for a product?
  - id: video_getVodLabels
    intent: List playlists in the video library
    question: What playlists are in my video library?
  - id: video_listViews
    intent: List saved dynamic playlists
    question: What dynamic playlists have I saved?
  phrasing_ops: 4
  slug: gotolstoy-com-video-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/gotolstoy-com/capabilities/gotolstoy-com-capability-edges.yml
  title: gotolstoy-com Business Capability Map
  type: CapabilityMap
  url: capabilities/gotolstoy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gotolstoy-com/agentic-access/gotolstoy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gotolstoy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gotolstoy-com/plans/gotolstoy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gotolstoy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gotolstoy-com/rules/gotolstoy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gotolstoy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gotolstoy-com/vocabulary/gotolstoy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gotolstoy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gotolstoy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/gotolstoy-com/cli/gotolstoy-com-cli.yml
  title: ''
  type: CLI
  url: cli/gotolstoy-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/gotolstoy-com/authentication/gotolstoy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gotolstoy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gotolstoy-com/errors/gotolstoy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gotolstoy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gotolstoy-com/conformance/gotolstoy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gotolstoy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gotolstoy-com/llms/gotolstoy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gotolstoy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gotolstoy-com/a2a/gotolstoy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gotolstoy-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/gotolstoy-com/mcp/gotolstoy-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gotolstoy-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gotolstoy-com/mcp/gotolstoy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gotolstoy-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gotolstoy-com/well-known/gotolstoy-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gotolstoy-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/gotolstoy-com/well-known/gotolstoy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gotolstoy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gotolstoy-com/hosts/gotolstoy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gotolstoy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gotolstoy-com/vendors/gotolstoy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gotolstoy-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/gotolstoy-com/packages/gotolstoy-com-packages.yml
  title: ''
  type: SDKs
  url: packages/gotolstoy-com-packages.yml
- group: build
  href: https://artifacts.apis.io/gotolstoy-com/packages/gotolstoy-com-packages.yml
  title: ''
  type: Packages
  url: packages/gotolstoy-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gotolstoy.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoTolstoy
- group: auth
  href: https://artifacts.apis.io/gotolstoy-com/security/gotolstoy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gotolstoy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gotolstoy-com/security/gotolstoy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gotolstoy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gotolstoy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gotolstoy.com/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gotolstoy.com/welcome
- group: operate
  title: ''
  type: Support
  url: https://help.gotolstoy.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.gotolstoy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gotolstoy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gotolstoy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gotolstoy.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gotolstoy.com/en/collections/19680720-getting-started
- group: start
  title: ''
  type: SignUp
  url: https://platform.gotolstoy.com/signup
- group: start
  title: ''
  type: Login
  url: https://platform.gotolstoy.com/login
- group: commercial
  href: https://artifacts.apis.io/gotolstoy-com/terms/gotolstoy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gotolstoy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gotolstoy-com/privacy/gotolstoy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gotolstoy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gotolstoy-com/eligibility/gotolstoy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gotolstoy-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gotolstoy-com/ai-preferences/gotolstoy-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gotolstoy-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gotolstoy-com/data-license/gotolstoy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gotolstoy-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gotolstoy/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gotolstoy/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gotolstoy/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gotolstoy/my-closet-plugin
created: '2026-10-29'
description: Tolstoy (operating at gotolstoy.com) provides an AI-native ecommerce platform that empowers brands to create AI Studios and Shop Bots, offers hands‑on support through Tolstoy Forward, and publishes original AI commerce research. The platform enables merchants to build AI‑driven shopping experiences, automate product photography, and scale their brand with AI‑generated content and personalized storefronts.
finops:
- has_sources: true
  method: derived
  name: gotolstoy-com Finops
  primary_unit: subscription
  service_category: ''
  slug: gotolstoy-com-finops
  template: false
image: https://tolstoy-assets.gotolstoy.com/www/webflow/686b80fe5aeca3c0b7ff34b3/689b4f7054ff393e20a1e536_logo%20tolstoy.svg
layout: provider
mcp_servers:
- description: Remote MCP server at developers.gotolstoy.com.
  name: gotolstoy-com MCP Server
  slug: gotolstoy-com-mcp-yml
modified: '2026-10-29'
name: gotolstoy-com
nav: Providers
network: true
overview: 'gotolstoy-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI Tools API, Products API, Stores API, and 2 more. Tagged areas include Artificial Intelligence, E-Commerce, Platform, Automation, and Marketing.


  The gotolstoy-com catalog on APIs.io includes 1 Spectral governance ruleset.


  gotolstoy-com''s developer surface includes CLI, authentication, documentation, support, engineering blog, pricing, getting-started guide, and 37 more developer resources.'
plans:
- name: gotolstoy-com Plans Pricing
  plan_count: 4
  slug: gotolstoy-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: gotolstoy-com Rate Limits
  slug: gotolstoy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: gotolstoy-com API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: gotolstoy-com-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.76
  coverage:
    artifact_dirs: 44
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 71.4
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gotolstoy-com/gotolstoy-com-2026-11-03T132951.png
security:
- kind: authentication
  name: gotolstoy-com Authentication
  slug: gotolstoy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: gotolstoy-com Domain Security
  slug: gotolstoy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: gotolstoy-com Vulnerability Disclosure
  slug: gotolstoy-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: getting-started
  slug: gotolstoy-com-getting-started
  url: https://artifacts.apis.io/gotolstoy-com/skills/gotolstoy-com-getting-started.md
- name: sdks-tools
  slug: gotolstoy-com-sdks-tools
  url: https://artifacts.apis.io/gotolstoy-com/skills/gotolstoy-com-sdks-tools.md
slug: gotolstoy-com
tags:
- Artificial Intelligence
- E-Commerce
- Platform
- Automation
- Marketing
website: https://gotolstoy.com/
---
