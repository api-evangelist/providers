---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Trustpilot Agentic Access
  operation_count: 38
  slug: trustpilot-agentic-access
  summary_line: 38 operations · 12 acting
api_count: 4
apis:
- description: The Trustpilot Consumer API provides access to reviews written by individual consumers. Developers can retrieve a consumer's review history with filtering by stars, language, location, and business un
  name: Trustpilot Consumer API
  slug: trustpilot-consumer-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Business unit profile and review operations
  name: Trustpilot Business Units API
  phrasing_intents:
  - id: searchBusinessUnits
    intent: Search business units by name
    question: How do I find a company's business unit on Trustpilot by its name?
  - id: getBusinessUnitProfile
    intent: Get a business unit's profile
    question: How do I get a business unit's contact details and social media links?
  - id: getBusinessUnitCategories
    intent: List a business unit's categories
    question: Which categories is a business unit tagged with?
  - id: getBusinessUnitWebLinks
    intent: Get a business unit's public profile links
    question: Where is a business unit's public profile page on Trustpilot?
  phrasing_ops: 4
  slug: trustpilot-business-units-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Product review conversation management
  name: Trustpilot Conversations API
  phrasing_intents:
  - id: createProductReviewConversation
    intent: Start a conversation on a product review
    question: How do I start a conversation thread on a product review?
  - id: getConversation
    intent: Get a private product review conversation
    question: What is the status of a private conversation on a product review?
  - id: setConversationState
    intent: Set the state of a product review conversation
    question: How do I mark a product review conversation as resolved?
  - id: createConversationComment
    intent: Comment on a product review conversation
    question: How do I reply to a conversation on a product review?
  - id: getPublicConversation
    intent: Get a public product review conversation
    question: What does the public conversation on a product review look like?
  phrasing_ops: 5
  slug: trustpilot-conversations-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Business unit image operations
  name: Trustpilot Images API
  phrasing_intents:
  - id: getBusinessUnitImages
    intent: Get a business unit's profile images
    question: What profile images are available for a business unit?
  - id: getBusinessUnitLogo
    intent: Get a business unit's logo
    question: Where do I get a business unit's logo?
  phrasing_ops: 2
  slug: trustpilot-images-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Review invitation operations
  name: Trustpilot Invitations API
  phrasing_intents:
  - id: getInvitationTemplates
    intent: List review invitation templates
    question: What invitation templates are available for my business unit?
  - id: sendEmailInvitations
    intent: Send email review invitations
    question: How do I email review invitations to my customers after a service?
  - id: createInvitationLink
    intent: Create a service review invitation link
    question: Can I generate a unique link for a service review?
  - id: deleteInvitationData
    intent: Delete invitation data
    question: How do I remove review invitation data for certain emails?
  phrasing_ops: 4
  slug: trustpilot-invitations-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Private product review management
  name: Trustpilot Product Review Management API
  phrasing_intents:
  - id: getPrivateProductReviews
    intent: List private product reviews
    question: Can I see the private product reviews left by customers?
  - id: getPrivateProductReview
    intent: Get one private product review
    question: Can I read a single private product review by ID?
  - id: getPrivateProductReviewsSummaries
    intent: Get private product review summaries
    question: What are the private review summaries for a business unit?
  - id: createProductReviewInvitationLink
    intent: Create a product review invitation link
    question: How do I invite customers to review a product?
  phrasing_ops: 4
  slug: trustpilot-product-review-management-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Product review retrieval operations
  name: Trustpilot Product Reviews API
  phrasing_intents:
  - id: getProductReviewsSummary
    intent: Get a product review summary for a business unit
    question: What is the overall product review score for my business unit?
  - id: getProductReviews
    intent: List public product reviews for a business unit
    question: What public product reviews have customers left for my products?
  - id: getBatchProductReviewsSummaries
    intent: Get product review summaries for several SKUs
    question: Can I get product review summaries for a batch of SKUs in one request?
  - id: getBatchAttributeRatingSummaries
    intent: Get attribute ratings for several products
    question: Can I get attribute rating summaries for a batch of products?
  phrasing_ops: 4
  slug: trustpilot-product-reviews-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Private review management operations
  name: Trustpilot Review Management API
  phrasing_intents:
  - id: getPrivateReview
    intent: Get a private review with consumer details
    question: Can I see the private details of a customer review, like its status and consumer info?
  - id: createReviewReply
    intent: Reply to a service review
    question: How do I post a company reply to a customer review?
  - id: deleteReviewReply
    intent: Remove a company reply from a review
    question: Can I delete a reply I already posted to a review?
  - id: getReviewTags
    intent: List the tags on a review
    question: Which tags have been assigned to a service review?
  - id: setReviewTags
    intent: Replace a review's tags
    question: Can I overwrite all the tags on a review at once?
  - id: addReviewTags
    intent: Add tags to a review
    question: Can I add new tags to a review without replacing the existing ones?
  - id: deleteReviewTag
    intent: Remove one tag from a review
    question: Can I remove a single tag from a review?
  - id: findReviewer
    intent: Identify the reviewer behind a review
    question: How do I identify the person who left a review?
  phrasing_ops: 8
  slug: trustpilot-review-management-api
- baseURL: https://api.trustpilot.com/v1
  baseurl_source: declared
  description: Business unit review retrieval
  name: Trustpilot Reviews API
  phrasing_intents:
  - id: getBusinessUnitReviews
    intent: List public reviews for a business unit
    question: What public reviews has a business unit received, sorted by date?
  - id: getAllBusinessUnitReviews
    intent: Export all public reviews for a business unit
    question: How do I export every public review for a business unit, up to 100,000?
  - id: getPrivateBusinessUnitReviews
    intent: List private reviews for a business unit
    question: Where can I see private reviews that include customer contact details and order IDs?
  - id: getLatestReviews
    intent: Get the newest reviews in a language
    question: What are the most recent reviews written in a given language?
  - id: getReview
    intent: Get a public review
    question: How do I fetch the text and rating of one public review?
  - id: getReviewWebLinks
    intent: Get a review's public page URLs
    question: Where is a specific review published on Trustpilot?
  - id: getReviewLikes
    intent: List consumers who liked a review
    question: Who has liked a particular review?
  phrasing_ops: 7
  slug: trustpilot-reviews-api
artifact_total: 51
collections:
- collection_type: postman
  name: Trustpilot Business Units API
  slug: postman-trustpilot-business-units-api
- collection_type: postman
  name: Trustpilot Business Units Conversations API
  slug: postman-trustpilot-conversations-api
- collection_type: postman
  name: Trustpilot Business Units Images API
  slug: postman-trustpilot-images-api
- collection_type: postman
  name: Trustpilot Business Units Invitations API
  slug: postman-trustpilot-invitations-api
- collection_type: postman
  name: Trustpilot Business Units Product Review Management API
  slug: postman-trustpilot-product-review-management-api
- collection_type: postman
  name: Trustpilot Business Units Product Reviews API
  slug: postman-trustpilot-product-reviews-api
- collection_type: postman
  name: Trustpilot Business Units Review Management API
  slug: postman-trustpilot-review-management-api
- collection_type: postman
  name: Trustpilot Business Units Reviews API
  slug: postman-trustpilot-reviews-api
- collection_type: open
  name: Trustpilot Business Units API
  slug: open-trustpilot-business-units-api
- collection_type: open
  name: Trustpilot Business Units API
  slug: open-trustpilot-business-units
- collection_type: open
  name: Trustpilot Business Units Conversations API
  slug: open-trustpilot-conversations-api
- collection_type: open
  name: Trustpilot Business Units Images API
  slug: open-trustpilot-images-api
- collection_type: open
  name: Trustpilot Invitation API
  slug: open-trustpilot-invitation
- collection_type: open
  name: Trustpilot Business Units Invitations API
  slug: open-trustpilot-invitations-api
common:
- group: commercial
  href: https://artifacts.apis.io/trustpilot/plans/trustpilot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustpilot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trustpilot/rate-limits/trustpilot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trustpilot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trustpilot/finops/trustpilot-finops.yml
  title: ''
  type: FinOps
  url: finops/trustpilot-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://business.trustpilot.com/blog
- group: other
  href: https://artifacts.apis.io/trustpilot/capabilities/trustpilot-capability-edges.yml
  title: Trustpilot Business Capability Map
  type: CapabilityMap
  url: capabilities/trustpilot-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/trustpilot/overview
- group: agent
  href: https://artifacts.apis.io/trustpilot/agentic-access/trustpilot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustpilot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trustpilot/security/trustpilot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustpilot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustpilot/security/trustpilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustpilot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trustpilot/authentication/trustpilot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustpilot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trustpilot/scopes/trustpilot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trustpilot-scopes.yml
- group: company
  title: Trustpilot Website
  type: Website
  url: https://www.trustpilot.com/
- group: start
  title: Developer Portal
  type: Portal
  url: https://developers.trustpilot.com/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://developers.trustpilot.com/
- group: start
  title: Sign Up
  type: Signup
  url: https://www.trustpilot.com/signup/business
- group: start
  title: Login
  type: Login
  url: https://businessapp.b2b.trustpilot.com/login
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.trustpilot.com/pricing
- group: auth
  title: Authentication
  type: Authentication
  url: https://developers.trustpilot.com/authentication
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://developers.trustpilot.com/changelog
- group: operate
  title: Support
  type: Support
  url: https://support.trustpilot.com/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.trustpilot.com/legal/terms-and-conditions-for-businesses
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.trustpilot.com/legal/privacy-policy
- group: company
  title: Trustpilot Blog
  type: Blog
  url: https://blog.trustpilot.com/
- group: operate
  title: Status Page
  type: StatusPage
  url: https://status.trustpilot.com/
- group: other
  title: Trustpilot on X (Twitter)
  type: X
  url: https://twitter.com/trustpilot
- group: company
  title: Trustpilot on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/trustpilot
- group: company
  title: Trustpilot on Facebook
  type: Facebook
  url: https://www.facebook.com/trustpilot
- group: build
  title: Trustpilot on GitHub
  type: GitHub
  url: https://github.com/trustpilot
- group: design
  title: Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/trustpilot/refs/heads/main/rules/trustpilot-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.trustpilot.com/llms.txt
created: '2026-03-24'
description: Trustpilot is a global consumer review platform that connects businesses with their customers to build trust through transparent, verified reviews. Founded in 2007, Trustpilot hosts hundreds of millions of reviews across millions of businesses worldwide. The platform offers business APIs that allow companies to collect, manage, and display reviews programmatically, integrate review data into their own systems, and automate invitation workflows to gather customer feedback at scale. Trustpilot's APIs cover business profile management, service reviews, product reviews, invitation management, consumer profiles, and public review data.
examples:
- key_count: 2
  name: Trustpilot Create Review Reply Example
  slug: trustpilot-create-review-reply-example
- key_count: 2
  name: Trustpilot Get Business Unit Reviews Example
  slug: trustpilot-get-business-unit-reviews-example
- key_count: 2
  name: Trustpilot Search Business Units Example
  slug: trustpilot-search-business-units-example
- key_count: 2
  name: Trustpilot Send Email Invitations Example
  slug: trustpilot-send-email-invitations-example
finops:
- has_sources: true
  method: generated
  name: Trustpilot Finops
  primary_unit: ''
  service_category: Reviews & Reputation SaaS
  slug: trustpilot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trustpilot.png
json_schemas:
- name: Trustpilot Business Unit
  property_count: 9
  slug: trustpilot-business-unit
- name: BusinessUnitImages
  property_count: 3
  slug: trustpilot-businessunitimages
- name: BusinessUnitProfile
  property_count: 9
  slug: trustpilot-businessunitprofile
- name: BusinessUnitSearchResponse
  property_count: 4
  slug: trustpilot-businessunitsearchresponse
- name: BusinessUnitSummary
  property_count: 8
  slug: trustpilot-businessunitsummary
- name: CategoryListResponse
  property_count: 1
  slug: trustpilot-categorylistresponse
- name: PrivateReview
  property_count: 2
  slug: trustpilot-privatereview
- name: PrivateReviewListResponse
  property_count: 2
  slug: trustpilot-privatereviewlistresponse
- name: ProductReviewsSummary
  property_count: 4
  slug: trustpilot-productreviewssummary
- name: Trustpilot Review
  property_count: 13
  slug: trustpilot-review
- name: ReviewListResponse
  property_count: 3
  slug: trustpilot-reviewlistresponse
json_structures:
- name: Trustpilot Review Structure
  property_count: 0
  slug: trustpilot-review-structure
- name: Trustpilot Structure
  property_count: 0
  slug: trustpilot-structure
jsonld:
- class_count: 14
  name: Trustpilot Context
  property_count: 9
  slug: trustpilot-context
layout: provider
modified: '2026-10-06'
name: Trustpilot
nav: Providers
network: true
overview: 'Trustpilot publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Business Units API, Conversations API, Images API, and 6 more. Tagged areas include Consumer Reviews, Reviews, Trust, Ratings, and Business Profiles.


  The Trustpilot catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trustpilot''s developer surface includes engineering blog, authentication, developer portal, documentation, signup flow, pricing, changelog, and 23 more developer resources.'
plans:
- name: Trustpilot Plans Pricing
  plan_count: 5
  slug: trustpilot-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Trustpilot Rate Limits
  slug: trustpilot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trustpilot — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trustpilot-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Trustpilot API Rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 9
  slug: trustpilot-rules
scopes:
- name: Trustpilot Scopes
  scope_count: 4
  slug: trustpilot-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.21
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 13.6
    contract_quality: 57.1
    developer_ergonomics: 38.4
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trustpilot/trustpilot-2026-06-20T195803.png
security:
- kind: authentication
  name: Trustpilot Authentication
  slug: trustpilot-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Trustpilot Domain Security
  slug: trustpilot-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Trustpilot Vulnerability Disclosure
  slug: trustpilot-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trustpilot
tags:
- Consumer Reviews
- Reviews
- Trust
- Ratings
- Business Profiles
- Product Reviews
website: https://www.trustpilot.com/
---
