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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Thinkific Agentic Access
  operation_count: 83
  slug: thinkific-agentic-access
  summary_line: 83 operations · 41 acting
api_count: 1
apis:
- baseURL: https://api.thinkific.com/api/v2
  baseurl_source: declared
  description: The Thinkific Webhooks API (v2) provides real-time event-driven notifications for site events including user creation, enrollment changes, order processing, product updates, lead captures, payment eve
  name: Thinkific Webhooks API
  slug: webhooks-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Bundle operations
  name: Thinkific Bundles API
  slug: thinkific-bundles-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Categories operations
  name: Thinkific Categories API
  slug: thinkific-categories-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Category Memberships operations
  name: Thinkific Category Memberships API
  slug: thinkific-category-memberships-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Chapters operations
  name: Thinkific Chapters API
  slug: thinkific-chapters-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Contents operations
  name: Thinkific Contents API
  slug: thinkific-contents-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Coupons operations
  name: Thinkific Coupons API
  slug: thinkific-coupons-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Course Reviews operations
  name: Thinkific Course Reviews API
  slug: thinkific-course-reviews-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Courses operations
  name: Thinkific Courses API
  slug: thinkific-courses-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Custom Profile Field Definitions
  name: Thinkific Custom Profile Field Definitions API
  slug: thinkific-custom-profile-field-definitions-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Enrollments operations
  name: Thinkific Enrollments API
  slug: thinkific-enrollments-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Events operations
  name: Thinkific Events API
  slug: thinkific-events-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Please note that any External Orders created through the API do not appear on the orders report or dashboard in your Thinkific site. Using the External Orders endpoints will simply store the informati
  name: Thinkific External Orders API
  slug: thinkific-external-orders-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Group Analyst operations
  name: Thinkific Group Analysts API
  slug: thinkific-group-analysts-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Group Users operations
  name: Thinkific Group Users API
  slug: thinkific-group-users-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Groups operations
  name: Thinkific Groups API
  slug: thinkific-groups-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Instructors operations
  name: Thinkific Instructors API
  slug: thinkific-instructors-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Orders operations
  name: Thinkific Orders API
  slug: thinkific-orders-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Product Publish Request operations
  name: Thinkific Product Publish Request API
  slug: thinkific-product-publish-request-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Products operations
  name: Thinkific Products API
  slug: thinkific-products-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Promotions operations
  name: Thinkific Promotions API
  slug: thinkific-promotions-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Site Scripts operations [Scope Required](https://developers.thinkific.com/building-apps/site-scripts/#oauth-scope)
  name: Thinkific Site Scripts API
  slug: thinkific-site-scripts-api
- baseURL: https://api.thinkific.com/api/public/v1
  baseurl_source: declared
  description: Users operations
  name: Thinkific Users API
  slug: thinkific-users-api
artifact_total: 153
collections:
- collection_type: postman
  name: Thinkific Admin Bundles API
  slug: postman-thinkific-bundles-api
- collection_type: postman
  name: Thinkific Admin Bundles Categories API
  slug: postman-thinkific-categories-api
- collection_type: postman
  name: Thinkific Admin Bundles Category Memberships API
  slug: postman-thinkific-category-memberships-api
- collection_type: postman
  name: Thinkific Admin Bundles Chapters API
  slug: postman-thinkific-chapters-api
- collection_type: postman
  name: Thinkific Admin Bundles Contents API
  slug: postman-thinkific-contents-api
- collection_type: postman
  name: Thinkific Admin Bundles Coupons API
  slug: postman-thinkific-coupons-api
- collection_type: postman
  name: Thinkific Admin Bundles Course Reviews API
  slug: postman-thinkific-course-reviews-api
- collection_type: postman
  name: Thinkific Admin Bundles Courses API
  slug: postman-thinkific-courses-api
- collection_type: postman
  name: Thinkific Admin Bundles Custom Profile Field Definitions API
  slug: postman-thinkific-custom-profile-field-definitions-api
- collection_type: postman
  name: Thinkific Admin Bundles Enrollments API
  slug: postman-thinkific-enrollments-api
- collection_type: postman
  name: Thinkific Admin Bundles Events API
  slug: postman-thinkific-events-api
- collection_type: postman
  name: Thinkific Admin Bundles External Orders API
  slug: postman-thinkific-external-orders-api
- collection_type: postman
  name: Thinkific Admin Bundles Group Analysts API
  slug: postman-thinkific-group-analysts-api
- collection_type: postman
  name: Thinkific Admin Bundles Group Users API
  slug: postman-thinkific-group-users-api
- collection_type: postman
  name: Thinkific Admin Bundles Groups API
  slug: postman-thinkific-groups-api
- collection_type: postman
  name: Thinkific Admin Bundles Instructors API
  slug: postman-thinkific-instructors-api
- collection_type: postman
  name: Thinkific Admin Bundles Orders API
  slug: postman-thinkific-orders-api
- collection_type: postman
  name: Thinkific Admin Bundles Product Publish Request API
  slug: postman-thinkific-product-publish-request-api
- collection_type: postman
  name: Thinkific Admin Bundles Products API
  slug: postman-thinkific-products-api
- collection_type: postman
  name: Thinkific Admin Bundles Promotions API
  slug: postman-thinkific-promotions-api
- collection_type: postman
  name: Thinkific Admin Bundles Site Scripts API
  slug: postman-thinkific-site-scripts-api
- collection_type: postman
  name: Thinkific Admin Bundles Users API
  slug: postman-thinkific-users-api
- collection_type: postman
  name: Thinkific Admin Bundles Webhooks API
  slug: postman-thinkific-webhooks-api
- collection_type: open
  name: Thinkific Admin Bundles API
  slug: open-thinkific-bundles-api
- collection_type: open
  name: Thinkific Admin Bundles Categories API
  slug: open-thinkific-categories-api
- collection_type: open
  name: Thinkific Admin Bundles Category Memberships API
  slug: open-thinkific-category-memberships-api
- collection_type: open
  name: Thinkific Admin Bundles Chapters API
  slug: open-thinkific-chapters-api
- collection_type: open
  name: Thinkific Admin Bundles Contents API
  slug: open-thinkific-contents-api
- collection_type: open
  name: Thinkific Admin Bundles Coupons API
  slug: open-thinkific-coupons-api
- collection_type: open
  name: Thinkific Admin Bundles Courses API
  slug: open-thinkific-courses-api
- collection_type: open
  name: Thinkific Admin Bundles Custom Profile Field Definitions API
  slug: open-thinkific-custom-profile-field-definitions-api
- collection_type: open
  name: Thinkific Admin Bundles Enrollments API
  slug: open-thinkific-enrollments-api
- collection_type: open
  name: Thinkific Admin Bundles Events API
  slug: open-thinkific-events-api
- collection_type: open
  name: Thinkific Admin Bundles External Orders API
  slug: open-thinkific-external-orders-api
- collection_type: open
  name: Thinkific Admin Bundles Group Analysts API
  slug: open-thinkific-group-analysts-api
- collection_type: open
  name: Thinkific Admin Bundles Group Users API
  slug: open-thinkific-group-users-api
- collection_type: open
  name: Thinkific Admin Bundles Groups API
  slug: open-thinkific-groups-api
- collection_type: open
  name: Thinkific Admin Bundles Instructors API
  slug: open-thinkific-instructors-api
- collection_type: open
  name: Thinkific Admin Bundles Orders API
  slug: open-thinkific-orders-api
- collection_type: open
  name: Thinkific Admin Bundles Product Publish Request API
  slug: open-thinkific-product-publish-request-api
- collection_type: open
  name: Thinkific Admin Bundles Products API
  slug: open-thinkific-products-api
- collection_type: open
  name: Thinkific Admin Bundles Promotions API
  slug: open-thinkific-promotions-api
- collection_type: open
  name: Thinkific Admin Bundles Site Scripts API
  slug: open-thinkific-site-scripts-api
- collection_type: open
  name: Thinkific Admin Bundles Users API
  slug: open-thinkific-users-api
- collection_type: open
  name: Thinkific Admin Bundles Webhooks API
  slug: open-thinkific-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/thinkific/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thinkific/rules/thinkific-rules.yml
  title: ''
  type: Spectral
  url: rules/thinkific-rules.yml
- group: design
  href: https://artifacts.apis.io/thinkific/rules/thinkific-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/thinkific-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/thinkific/json-ld/thinkific-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thinkific-context.jsonld
- group: design
  href: https://artifacts.apis.io/thinkific/data-model/thinkific-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thinkific-data-model.yml
- group: operate
  href: https://artifacts.apis.io/thinkific/changelog/thinkific-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thinkific-changelog.yml
- group: design
  href: https://artifacts.apis.io/thinkific/errors/thinkific-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thinkific-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thinkific/conformance/thinkific-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thinkific-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thinkific/llms/thinkific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thinkific-llms.txt
- group: agent
  href: https://artifacts.apis.io/thinkific/mcp/thinkific-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thinkific-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thinkific/well-known/thinkific-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thinkific-well-known.yml
- group: other
  href: https://artifacts.apis.io/thinkific/hosts/thinkific-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thinkific-hosts.yml
- group: build
  href: https://artifacts.apis.io/thinkific/integrations/thinkific-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/thinkific-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thinkific/vendors/thinkific-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thinkific-vendors.yml
- group: build
  href: https://artifacts.apis.io/thinkific/packages/thinkific-packages.yml
  title: ''
  type: SDKs
  url: packages/thinkific-packages.yml
- group: build
  href: https://artifacts.apis.io/thinkific/packages/thinkific-packages.yml
  title: ''
  type: Packages
  url: packages/thinkific-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thinkific.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.thinkific.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thinkific.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.thinkific.com/press/
- group: start
  title: ''
  type: Login
  url: https://courses.thinkific.com/onboarding/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.thinkific.com/
- group: other
  href: https://artifacts.apis.io/thinkific/capabilities/thinkific-capability-edges.yml
  title: Thinkific Business Capability Map
  type: CapabilityMap
  url: capabilities/thinkific-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/thinkific/overview
- group: agent
  href: https://artifacts.apis.io/thinkific/agentic-access/thinkific-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thinkific-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thinkific/security/thinkific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinkific-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thinkific/authentication/thinkific-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thinkific-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.thinkific.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.thinkific.com/api/api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://support.thinkific.dev/hc/en-us/articles/4422684433815-Getting-Started-with-Thinkific
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thinkific
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thinkific/
- group: company
  title: ''
  type: Blog
  url: https://www.thinkific.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.thinkific.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thinkific.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.thinkific.com/
- group: other
  title: ''
  type: X
  url: https://x.com/thinkific
- group: commercial
  href: https://artifacts.apis.io/thinkific/plans/thinkific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thinkific-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thinkific/rate-limits/thinkific-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thinkific-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thinkific/finops/thinkific-finops.yml
  title: ''
  type: FinOps
  url: finops/thinkific-finops.yml
- group: design
  href: https://artifacts.apis.io/thinkific/vocabulary/thinkific-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thinkific-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thinkific/json-ld/thinkific-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/thinkific-context.jsonld
created: '2026-06-12'
description: Thinkific is an online course creation and delivery platform that enables creators and businesses to build, market, and sell courses, communities, and digital products. The Thinkific Admin REST API provides programmatic access to site data including courses, enrollments, users, products, orders, bundles, and groups. The Webhooks API (v2) delivers real-time event notifications for user actions, payment events, product changes, and lead captures. API access is available on the Grow plan and above, with higher rate limits available to Plus customers. Developers can authenticate via API key or OAuth to build public apps listed in the Thinkific App Store or private integrations.
examples:
- key_count: 19
  name: Thinkific Course Example
  slug: thinkific-course-example
- key_count: 15
  name: Thinkific Enrollment Example
  slug: thinkific-enrollment-example
- key_count: 10
  name: Thinkific Instructor Example
  slug: thinkific-instructor-example
- key_count: 18
  name: Thinkific User Example
  slug: thinkific-user-example
finops:
- has_sources: true
  method: derived
  name: Thinkific Finops
  primary_unit: site
  service_category: ''
  slug: thinkific-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thinkific.png
json_schemas:
- name: AuthenticationResponse
  property_count: 2
  slug: thinkific-authentication-response
- name: BulkCreateCouponRequest
  property_count: 3
  slug: thinkific-bulk-create-coupon-request
- name: BundleResponse
  property_count: 7
  slug: thinkific-bundle-response
- name: BundleResponse
  property_count: 7
  slug: thinkific-bundle
- name: ChapterResponse
  property_count: 6
  slug: thinkific-chapter-response
- name: CollectionRequest
  property_count: 3
  slug: thinkific-collection-request
- name: CollectionResponse
  property_count: 7
  slug: thinkific-collection-response
- name: ContentResponse
  property_count: 7
  slug: thinkific-content-response
- name: CouponResponse
  property_count: 7
  slug: thinkific-coupon-response
- name: CouponResponse
  property_count: 7
  slug: thinkific-coupon
- name: CourseResponse
  property_count: 19
  slug: thinkific-course-response
- name: CourseReviewResponse
  property_count: 8
  slug: thinkific-course-review-response
- name: CourseResponse
  property_count: 19
  slug: thinkific-course
- name: CreateBulkCouponResponse
  property_count: 1
  slug: thinkific-create-bulk-coupon-response
- name: CreateCouponRequest
  property_count: 3
  slug: thinkific-create-coupon-request
- name: CreateCourseReviewRequest
  property_count: 5
  slug: thinkific-create-course-review-request
- name: CreateEnrollmentRequest
  property_count: 4
  slug: thinkific-create-enrollment-request
- name: CreateGroupUsersRequest
  property_count: 2
  slug: thinkific-create-group-users-request
- name: CreateUserRequest
  property_count: 17
  slug: thinkific-create-user-request
- name: EnrollmentResponse
  property_count: 15
  slug: thinkific-enrollment-response
- name: EnrollmentResponse
  property_count: 15
  slug: thinkific-enrollment
- name: EventResponse
  property_count: 5
  slug: thinkific-event-response
- name: ExternalOrderRequest
  property_count: 5
  slug: thinkific-external-order-request
- name: ExternalOrderTransaction
  property_count: 4
  slug: thinkific-external-order-transaction
- name: GetChaptersResponse
  property_count: 2
  slug: thinkific-get-chapters-response
- name: GetCollectionsResponse
  property_count: 2
  slug: thinkific-get-collections-response
- name: GetContentsResponse
  property_count: 2
  slug: thinkific-get-contents-response
- name: GetCouponResponse
  property_count: 2
  slug: thinkific-get-coupon-response
- name: GetCourseReviewsResponse
  property_count: 2
  slug: thinkific-get-course-reviews-response
- name: GetCoursesResponse
  property_count: 2
  slug: thinkific-get-courses-response
- name: GetCustomProfileFieldDefinitions
  property_count: 2
  slug: thinkific-get-custom-profile-field-definitions
- name: GetEnrollmentsResponse
  property_count: 2
  slug: thinkific-get-enrollments-response
- name: GetGroupAnalystsResponse
  property_count: 1
  slug: thinkific-get-group-analysts-response
- name: GetGroupsResponse
  property_count: 2
  slug: thinkific-get-groups-response
- name: GetInstructorsResponse
  property_count: 2
  slug: thinkific-get-instructors-response
- name: GetOrdersResponse
  property_count: 2
  slug: thinkific-get-orders-response
- name: GetProductPublishResponse
  property_count: 2
  slug: thinkific-get-product-publish-response
- name: GetProductsResponse
  property_count: 2
  slug: thinkific-get-products-response
- name: GetPromotionsResponse
  property_count: 2
  slug: thinkific-get-promotions-response
- name: GetSiteScriptsResponse
  property_count: 2
  slug: thinkific-get-site-scripts-response
- name: GetUsersResponse
  property_count: 2
  slug: thinkific-get-users-response
- name: GetWebhooksResponse
  property_count: 2
  slug: thinkific-get-webhooks-response
- name: GroupAddAnalystRequest
  property_count: 1
  slug: thinkific-group-add-analyst-request
- name: GroupAnalystsAddGroupRequest
  property_count: 1
  slug: thinkific-group-analysts-add-group-request
- name: GroupRequest
  property_count: 1
  slug: thinkific-group-request
- name: GroupResponse
  property_count: 4
  slug: thinkific-group-response
- name: GroupResponse
  property_count: 4
  slug: thinkific-group
- name: InstructorRequest
  property_count: 8
  slug: thinkific-instructor-request
- name: InstructorResponse
  property_count: 10
  slug: thinkific-instructor-response
- name: InstructorResponse
  property_count: 10
  slug: thinkific-instructor
- name: MembershipsRequest
  property_count: 1
  slug: thinkific-memberships-request
- name: OrderResponse
  property_count: 15
  slug: thinkific-order-response
- name: OrderResponse
  property_count: 15
  slug: thinkific-order
- name: ProductPublishRequestBody
  property_count: 3
  slug: thinkific-product-publish-request-body
- name: ProductPublishRequest
  property_count: 8
  slug: thinkific-product-publish-request
- name: ProductResponse
  property_count: 22
  slug: thinkific-product-response
- name: PromotionRequest
  property_count: 9
  slug: thinkific-promotion-request
- name: PromotionResponse
  property_count: 9
  slug: thinkific-promotion-response
- name: SiteScriptRequest
  property_count: 8
  slug: thinkific-site-script-request
- name: SiteScriptResponse
  property_count: 11
  slug: thinkific-site-script-response
- name: UpdateCoupon
  property_count: 4
  slug: thinkific-update-coupon
- name: UpdateEnrollmentRequest
  property_count: 2
  slug: thinkific-update-enrollment-request
- name: UpdateUserRequest
  property_count: 15
  slug: thinkific-update-user-request
- name: UserResponse
  property_count: 18
  slug: thinkific-user-response
- name: UserResponse
  property_count: 18
  slug: thinkific-user
- name: WebhookResponse
  property_count: 8
  slug: thinkific-webhook-response
jsonld:
- class_count: 57
  name: Thinkific Context
  property_count: 6
  slug: thinkific-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.thinkific.com over HTTP.
  name: Thinkific MCP Server
  slug: thinkific
modified: '2026-06-12'
name: Thinkific
nav: Providers
network: true
overview: 'Thinkific publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Webhooks API, Bundles API, Categories API, and 20 more. Tagged areas include Online Courses, E-Learning, LMS, Course Creation, and Enrollment.


  The Thinkific catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Thinkific''s developer surface includes changelog, support, authentication, documentation, getting-started guide, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Thinkific Plans Pricing
  plan_count: 8
  slug: thinkific-plans-pricing
- name: Thinkific Price Estimates
  plan_count: 0
  slug: thinkific-price-estimates
random_paper: 33
rate_limits:
- limit_count: 3
  name: Thinkific Rate Limits
  slug: thinkific-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Thinkific — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: thinkific-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Thinkific API Rules
  rule_count: 64
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 16
  slug: thinkific-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 18.4
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.54
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 74.5
    developer_ergonomics: 58.7
    discoverability: 76.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thinkific/thinkific-2026-06-20T195305.png
security:
- kind: authentication
  name: Thinkific Authentication
  slug: thinkific-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Thinkific Domain Security
  slug: thinkific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: thinkific-create-and-retrieve-user
  slug: thinkific-create-and-retrieve-user
  url: https://artifacts.apis.io/thinkific/skills/thinkific-create-and-retrieve-user.md
- name: thinkific-enrollments-create-and-retrieve
  slug: thinkific-enrollments-create-and-retrieve
  url: https://artifacts.apis.io/thinkific/skills/thinkific-enrollments-create-and-retrieve.md
- name: thinkific-external-order-workflow
  slug: thinkific-external-order-workflow
  url: https://artifacts.apis.io/thinkific/skills/thinkific-external-order-workflow.md
- name: thinkific-webhook-management
  slug: thinkific-webhook-management
  url: https://artifacts.apis.io/thinkific/skills/thinkific-webhook-management.md
slug: thinkific
tags:
- Online Courses
- E-Learning
- LMS
- Course Creation
- Enrollment
- User
- Education
- Digital Products
- Webhook
- Canada
website: https://www.thinkific.com
---
