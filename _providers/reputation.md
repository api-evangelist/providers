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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Reputation Agentic Access
  operation_count: 67
  slug: reputation-agentic-access
  summary_line: 67 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Manage image assets
  name: Reputation Asset Library API
  phrasing_intents:
  - id: post_asset_library_upload_image
    intent: Upload images to the asset library
    question: How do I upload photos to my asset library?
  - id: post_asset_library_upload_image_url
    intent: Add images to the asset library from URLs
    question: Can I add images to the asset library using a public URL?
  phrasing_ops: 2
  slug: reputation-asset-library-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Authorization management
  name: Reputation Authorize API
  phrasing_intents:
  - id: post_authorize
    intent: Authorize a user on the platform
    question: How do I grant a user access to my Reputation account through the API?
  phrasing_ops: 1
  slug: reputation-authorize-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Business listing categories
  name: Reputation Categories API
  phrasing_intents:
  - id: get_categories
    intent: List business listing categories
    question: What industries and identifiers are associated with each business listing category?
  phrasing_ops: 1
  slug: reputation-categories-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: OAuth credential management
  name: Reputation Credentials API
  phrasing_intents:
  - id: get_credentials_oauth
    intent: Check OAuth connection status for review sources
    question: Are my connections to Facebook, Instagram and LinkedIn still valid?
  phrasing_ops: 1
  slug: reputation-credentials-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Audit business listings across sources
  name: Reputation Listing Audits API
  phrasing_intents:
  - id: get_listing_audits
    intent: List listing audits
    question: How do I check the integrity of my listings over a time period?
  phrasing_ops: 1
  slug: reputation-listing-audits-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Manage business locations
  name: Reputation Locations API
  phrasing_intents:
  - id: get_locations
    intent: List location profiles
    question: Which location profiles exist in my Reputation account?
  - id: post_locations
    intent: Submit a location profile
    question: How do I add a new location profile to Reputation?
  - id: get_locations_search
    intent: Search location profiles
    question: How do I find a location profile by name or type?
  - id: post_locations_search
    intent: Search location profiles with a request body
    question: Can I send search parameters in the body of a request to find location profiles?
  - id: get_locations_faceted_search
    intent: Count location profiles by attribute
    question: How many location profiles are there for each phone type?
  - id: get_locations_locationID
    intent: Get a location profile
    question: What details are stored for one location profile?
  - id: delete_locations_locationID
    intent: Delete a location profile
    question: How do I permanently remove a location profile?
  - id: put_locations_locationID_opt_out
    intent: Opt a location out of audit sources
    question: How do I stop Reputation from auditing a location on certain sources?
  phrasing_ops: 12
  slug: reputation-locations-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Reputation metrics and insights
  name: Reputation Metrics API
  phrasing_intents:
  - id: get_metrics
    intent: Get deprecated page and post metrics
    question: Is the old page and post metrics endpoint still available?
  - id: get_page_metrics
    intent: Get page-specific metrics
    question: How do I get page reach, views and clicks for a location?
  - id: get_post_metrics
    intent: Get post-level metrics
    question: How do I see impressions and engagement for each post?
  - id: get_aggregate_page_metrics
    intent: Get total page performance metrics
    question: What is the total number of page views across all sources for a location?
  - id: get_aggregate_post_metrics
    intent: Get total post performance metrics
    question: How do I get total post impressions across all sources for a location?
  phrasing_ops: 5
  slug: reputation-metrics-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Report generation and export
  name: Reputation Reports API
  phrasing_intents:
  - id: put_reports_reportID_export
    intent: Run a reputation report
    question: How do I export a reputation report for a location?
  phrasing_ops: 1
  slug: reputation-reports-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Review request management
  name: Reputation Requests API
  phrasing_intents:
  - id: get_request_urls
    intent: Get deprecated request URLs
    question: Can I still fetch the old request URLs by location?
  - id: get_requests_metrics
    intent: Get request process metrics
    question: How many review requests have been sent by mode or location?
  - id: get_requests_request_urls
    intent: List review request URLs
    question: Where can I find the review request links to share with customers?
  - id: post_requests_send_email
    intent: Send a review request email
    question: How do I email a customer a review request?
  - id: post_requests_send_sms
    intent: Send a review request SMS
    question: Can I text a customer a review request?
  - id: post_requests_unsubscribe_email
    intent: Unsubscribe an email from marketing
    question: How do I stop a customer's email from getting my marketing emails?
  - id: post_requests_unsubscribe_phone
    intent: Unsubscribe a phone number from SMS
    question: How do I stop a customer's phone from receiving my SMS marketing?
  - id: get_requests_unsubscribes
    intent: List review request unsubscribes
    question: Which customers have opted out of review requests?
  phrasing_ops: 9
  slug: reputation-requests-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Review management and responses
  name: Reputation Reviews API
  phrasing_intents:
  - id: get_reviews
    intent: List customer reviews with pagination
    question: How do I get the customer reviews collected across my locations in Reputation?
  - id: get_reviews_reviewID_responses
    intent: Get responses to a review
    question: What responses have customers left on a review?
  - id: post_reviews_reviewID_respond
    intent: Respond to a review
    question: How do I reply publicly to a customer's review?
  - id: get_reviews3
    intent: List reviews via the v3 endpoint
    question: Which v3 endpoint returns reviews?
  - id: get_reviews3_reviewID_responses
    intent: Get responses to a review (legacy)
    question: What responses exist on a review through the legacy endpoint?
  - id: post_reviews3_reviewID_respond
    intent: Respond to a review (legacy)
    question: Can I reply to a review through the legacy endpoint?
  phrasing_ops: 6
  slug: reputation-reviews-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: FAQs, menus, and product content
  name: Reputation Rich Content API
  phrasing_intents:
  - id: get_rich_content_faqs
    intent: List FAQs for locations
    question: What FAQs are published for my business locations?
  - id: get_rich_content_faqs_faqId
    intent: Get a FAQ by ID
    question: How do I read one FAQ's full content?
  - id: get_rich_content_menus
    intent: List food menus for locations
    question: Which menus are published for my locations?
  - id: get_rich_content_products
    intent: List products for locations
    question: What products are listed for my locations?
  phrasing_ops: 4
  slug: reputation-rich-content-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Reputation summary data
  name: Reputation Summary API
  phrasing_intents:
  - id: get_summary
    intent: Get a review summary for my business
    question: What is my overall review count and average rating across locations?
  phrasing_ops: 1
  slug: reputation-summary-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Survey management and results
  name: Reputation Surveys API
  phrasing_intents:
  - id: get_survey_results
    intent: List customer survey results
    question: What have customers said in my latest surveys?
  - id: post_survey_results
    intent: Submit a survey result
    question: How do I save a customer's survey answers into the system?
  - id: get_survey_results_surveyID
    intent: Get one survey result
    question: How do I look up a single survey result by its ID?
  - id: get_surveys3_templates
    intent: List survey templates
    question: Which survey templates are available for me to create a new survey?
  - id: post_surveys_link
    intent: Generate a survey link
    question: How do I get a personalized survey link to send a customer?
  - id: get_surveys2_results
    intent: List survey results (legacy)
    question: Can I still list survey results with the older v2 endpoint?
  - id: post_surveys2_results
    intent: Submit a survey result (legacy)
    question: Can I still save a survey result with the older v2 endpoint?
  - id: post_surveys2_results_create_url_from_encrypted
    intent: Resume a survey from encrypted info (legacy)
    question: Can I create a survey URL from encrypted information with the older endpoint?
  phrasing_ops: 10
  slug: reputation-surveys-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Tenant/account management
  name: Reputation Tenants API
  phrasing_intents:
  - id: get_tenants
    intent: List tenants
    question: Which tenants are on the Reputation platform?
  - id: post_tenants
    intent: Create or save a tenant
    question: How do I add a new tenant to Reputation?
  - id: get_tenants_tenantID
    intent: Get a tenant
    question: What are the details of one tenant?
  - id: put_tenants_tenantID_pause
    intent: Pause a tenant
    question: How do I temporarily disable a tenant?
  - id: put_tenants_tenantID_unpause
    intent: Unpause a tenant
    question: How do I reactivate a paused tenant?
  phrasing_ops: 5
  slug: reputation-tenants-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: Customer service ticket management
  name: Reputation Tickets API
  phrasing_intents:
  - id: get_tickets
    intent: List customer feedback tickets
    question: How do I see all customer feedback tickets across my locations?
  - id: post_tickets
    intent: Create or update a customer feedback ticket
    question: How do I log a customer complaint as a ticket?
  - id: get_ticket_queues
    intent: List ticket queues
    question: What ticket queues are set up for handling feedback?
  - id: get_ticket_stages
    intent: List ticket stages
    question: What stages does a ticket go through before it is closed?
  - id: get_ticket_types
    intent: List ticket types
    question: What ticket types are available for logging feedback?
  phrasing_ops: 5
  slug: reputation-tickets-api
- baseURL: https://api.reputation.com
  baseurl_source: declared
  description: User management
  name: Reputation Users API
  phrasing_intents:
  - id: get_users
    intent: List users in the system
    question: How do I see all the users in my Reputation account?
  - id: post_users
    intent: Create or update a user profile
    question: How do I add a new user or update an existing one?
  - id: get_users_userID
    intent: Get a user's profile
    question: How do I look up one user's role and scopes?
  phrasing_ops: 3
  slug: reputation-users-api
artifact_total: 53
collections:
- collection_type: open
  name: Reputation Asset Library API
  slug: open-reputation-asset-library-api
- collection_type: open
  name: Reputation Asset Library Authorize API
  slug: open-reputation-authorize-api
- collection_type: open
  name: Reputation Asset Library Categories API
  slug: open-reputation-categories-api
- collection_type: open
  name: Reputation Asset Library Credentials API
  slug: open-reputation-credentials-api
- collection_type: open
  name: Reputation Asset Library Listing Audits API
  slug: open-reputation-listing-audits-api
- collection_type: open
  name: Reputation Asset Library Locations API
  slug: open-reputation-locations-api
- collection_type: open
  name: Reputation Asset Library Metrics API
  slug: open-reputation-metrics-api
- collection_type: open
  name: Reputation Asset Library Reports API
  slug: open-reputation-reports-api
- collection_type: open
  name: Reputation Asset Library Requests API
  slug: open-reputation-requests-api
- collection_type: open
  name: Reputation Asset Library Rich Content API
  slug: open-reputation-rich-content-api
- collection_type: open
  name: Reputation Asset Library Summary API
  slug: open-reputation-summary-api
- collection_type: open
  name: Reputation Asset Library Surveys API
  slug: open-reputation-surveys-api
- collection_type: open
  name: Reputation Asset Library Tenants API
  slug: open-reputation-tenants-api
- collection_type: open
  name: Reputation Asset Library Tickets API
  slug: open-reputation-tickets-api
- collection_type: open
  name: Reputation Asset Library Users API
  slug: open-reputation-users-api
common:
- group: other
  href: https://artifacts.apis.io/reputation/capabilities/reputation-capability-edges.yml
  title: Reputation Business Capability Map
  type: CapabilityMap
  url: capabilities/reputation-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reputation/agentic-access/reputation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reputation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reputation/security/reputation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reputation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reputation/authentication/reputation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reputation-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://reputation.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.reputation.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/reputation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reputation-com
- group: company
  title: ''
  type: Blog
  url: https://reputation.com/resources/articles/
- group: commercial
  title: ''
  type: Pricing
  url: https://reputation.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reputation.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/Reputation_Com
- group: design
  href: https://artifacts.apis.io/reputation/vocabulary/reputation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reputation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reputation/json-ld/reputation-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/reputation-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/reputation/plans/reputation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reputation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reputation/rate-limits/reputation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reputation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reputation/finops/reputation-finops.yml
  title: ''
  type: FinOps
  url: finops/reputation-finops.yml
- group: design
  href: https://artifacts.apis.io/reputation/conventions/reputation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reputation-conventions.yml
- group: design
  href: https://artifacts.apis.io/reputation/errors/reputation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reputation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reputation/lifecycle/reputation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reputation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reputation/conformance/reputation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reputation-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://reputation.com/security-posture/
- group: auth
  href: https://artifacts.apis.io/reputation/security/reputation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reputation-trust-center.yml
- group: design
  href: https://artifacts.apis.io/reputation/data-model/reputation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reputation-data-model.yml
- group: build
  href: https://artifacts.apis.io/reputation/packages/reputation-packages.yml
  title: ''
  type: Packages
  url: packages/reputation-packages.yml
- group: agent
  href: https://artifacts.apis.io/reputation/llms/reputation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reputation-llms.txt
- group: agent
  href: https://artifacts.apis.io/reputation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/reputation/examples/reputation-get-reviews-example.json
  title: ''
  type: Examples
  url: examples/reputation-get-reviews-example.json
- group: build
  href: https://artifacts.apis.io/reputation/examples/reputation-get-locations-example.json
  title: ''
  type: Examples
  url: examples/reputation-get-locations-example.json
- group: build
  href: https://artifacts.apis.io/reputation/examples/reputation-respond-to-review-example.json
  title: ''
  type: Examples
  url: examples/reputation-respond-to-review-example.json
- group: build
  href: https://artifacts.apis.io/reputation/examples/reputation-send-review-request-example.json
  title: ''
  type: Examples
  url: examples/reputation-send-review-request-example.json
- group: design
  href: https://artifacts.apis.io/reputation/rules/reputation-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/reputation-jsonschema-spectral-rules.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.reputation.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.reputation.com/
- group: build
  title: ''
  type: Postman
  url: https://apidocs.reputation.com/
- group: operate
  title: ''
  type: Support
  url: https://support.reputation.com/
- group: start
  title: ''
  type: Login
  url: https://app.reputation.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reputation.com/legal-information/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reputation.com/legal-information/privacy-notice
- group: commercial
  href: https://artifacts.apis.io/reputation/terms/reputation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reputation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reputation/privacy/reputation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reputation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reputation/compliance/reputation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reputation-compliance.yml
- group: other
  href: https://artifacts.apis.io/reputation/eligibility/reputation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reputation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reputation/ai-preferences/reputation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reputation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reputation/data-license/reputation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reputation-data-license.yml
created: '2026-06-13'
description: Reputation is an AI-powered reputation performance platform providing a REST API for managing online reviews, social listening, business listings, surveys, and competitive intelligence across multiple locations.
examples:
- key_count: 3
  name: Reputation Get Locations Example
  slug: reputation-get-locations-example
- key_count: 3
  name: Reputation Get Reviews Example
  slug: reputation-get-reviews-example
- key_count: 3
  name: Reputation Respond To Review Example
  slug: reputation-respond-to-review-example
- key_count: 3
  name: Reputation Send Review Request Example
  slug: reputation-send-review-request-example
finops:
- has_sources: true
  method: derived
  name: Reputation Finops
  primary_unit: location
  service_category: ''
  slug: reputation-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reputation.png
json_schemas:
- name: Location
  property_count: 18
  slug: reputation-location
- name: Metric
  property_count: 9
  slug: reputation-metric
- name: Review
  property_count: 15
  slug: reputation-review
- name: SurveyResult
  property_count: 10
  slug: reputation-survey
- name: Ticket
  property_count: 14
  slug: reputation-ticket
jsonld:
- class_count: 37
  name: Reputation Context
  property_count: 3
  slug: reputation-context
layout: provider
modified: '2026-08-13'
name: Reputation
nav: Providers
network: true
overview: 'Reputation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Asset Library API, Authorize API, Categories API, and 13 more. Tagged areas include Reputation Management, Online Reviews, Business Listings, Surveys, and Social Listening.


  The Reputation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reputation''s developer surface includes authentication, documentation, engineering blog, pricing, code examples, API reference, support, and 38 more developer resources.'
plans:
- name: Reputation Plans Pricing
  plan_count: 4
  slug: reputation-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Reputation Rate Limits
  slug: reputation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Reputation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: reputation-jsonschema-spectral-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.35
  coverage:
    artifact_dirs: 42
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 41.7
    contract_quality: 71.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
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
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reputation/reputation-2026-06-20T192944.png
security:
- kind: authentication
  name: Reputation Authentication
  slug: reputation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reputation Domain Security
  slug: reputation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reputation Trust Center
  slug: reputation-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR, Gramm-Leach-Bliley Act Safeguards Rule, CCPA
skill_count: 4
skills:
- name: Manage locations and listings
  slug: reputation-manage-locations-and-listings
  url: https://artifacts.apis.io/reputation/skills/reputation-manage-locations-and-listings.md
- name: Monitor and respond to reviews
  slug: reputation-monitor-and-respond-to-reviews
  url: https://artifacts.apis.io/reputation/skills/reputation-monitor-and-respond-to-reviews.md
- name: Read reputation metrics and triage tickets
  slug: reputation-read-metrics-and-triage-tickets
  url: https://artifacts.apis.io/reputation/skills/reputation-read-metrics-and-triage-tickets.md
- name: Request reviews and run surveys
  slug: reputation-request-reviews-and-surveys
  url: https://artifacts.apis.io/reputation/skills/reputation-request-reviews-and-surveys.md
slug: reputation
tags:
- Reputation Management
- Online Reviews
- Business Listings
- Surveys
- Social Listening
- Competitive Intelligence
- Customer Experience
- Local SEO
website: https://reputation.com
---
