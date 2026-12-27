---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
    cli: false
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Meta Agentic Access
  operation_count: 8
  slug: meta-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 19
apis:
- description: Access Instagram user profiles, media, and account information for Business and Creator accounts via the Instagram Graph API.
  name: Instagram Graph API - User
  slug: instagram-graph-api-user
- description: Access and manage Facebook Page settings, content, posts, and metrics using the Graph API Page node.
  name: Facebook Graph API - Page
  slug: facebook-graph-api-page
- description: Create, read, update, and delete posts on Facebook using the Graph API Post node.
  name: Facebook Graph API - Post
  slug: facebook-graph-api-post
- description: Manage Facebook Groups including members, posts, and settings using the Graph API Group node.
  name: Facebook Graph API - Group
  slug: facebook-graph-api-group
- description: Access and manage Facebook Events including details, attendees, and RSVPs using the Graph API Event node.
  name: Facebook Graph API - Event
  slug: facebook-graph-api-event
- description: Create, manage, and optimize advertising campaigns across Facebook, Instagram, and Audience Network programmatically.
  name: Facebook Marketing API
  slug: facebook-marketing-api
- description: Send web, app, and offline conversion events directly from your server to Meta for improved ad measurement and optimization.
  name: Meta Conversions API
  slug: conversions-api
- description: Search and retrieve publicly visible ads across Meta platforms for transparency and research purposes via the ads_archive Graph API endpoint.
  name: Meta Ad Library API
  slug: ad-library-api
- description: Send and receive messages, manage phone numbers, and build messaging experiences on WhatsApp using Meta's cloud-hosted API.
  name: WhatsApp Cloud API
  slug: whatsapp-cloud-api
- description: Manage WhatsApp Business accounts, phone numbers, message templates, and business profiles programmatically.
  name: WhatsApp Business Management API
  slug: whatsapp-business-management-api
- description: Build messaging experiences on Facebook Messenger including chatbots, rich media messages, and customer service integrations.
  name: Messenger Platform API
  slug: messenger-platform-api
- description: Create and manage content, retrieve profiles, and access insights on Meta's Threads social media platform.
  name: Threads API
  slug: threads-api
- description: Publish photos, videos, carousels, reels, and stories to Instagram Business and Creator accounts programmatically.
  name: Instagram Graph API - Content Publishing
  slug: instagram-graph-api-content-publishing
- description: Send and receive messages on Instagram using the Messenger Platform, enabling customer service and automated messaging for Business accounts.
  name: Instagram Messaging API
  slug: instagram-messaging-api
- description: Programmatic access to the full public content archive from Facebook, Instagram, and Threads for qualified academic and non-profit researchers.
  name: Meta Content Library API
  slug: meta-content-library-api
- description: Access Meta's Llama large language models including Llama 4 and Llama 3 family for building AI-powered applications via a hosted API.
  name: Meta Llama API
  slug: llama-api
- baseURL: https://graph.facebook.com/v22.0
  baseurl_source: spec
  description: Manage user membership in custom audiences
  name: Meta Custom Audiences API
  phrasing_intents:
  - id: addUsersToCustomAudience
    intent: Add users to a custom audience
    question: How do I upload email hashes to a custom audience?
  - id: removeUsersFromCustomAudience
    intent: Remove users from a custom audience
    question: How do I take users out of a custom audience?
  phrasing_ops: 2
  slug: meta-custom-audiences-api
- baseURL: https://graph.facebook.com/v22.0
  baseurl_source: spec
  description: Page-related user operations
  name: Meta Pages API
  phrasing_intents:
  - id: unblockPageUser
    intent: Unblock a user from a page
    question: How do I let a user post on my page again after blocking them?
  phrasing_ops: 1
  slug: meta-pages-api
- baseURL: https://graph.facebook.com/v22.0
  baseurl_source: spec
  description: Operations on the User node
  name: Meta Users API
  phrasing_intents:
  - id: getMe
    intent: Get the user behind the access token
    question: Which user does my current access token belong to?
  - id: getUser
    intent: Read another user's profile
    question: How do I read someone else's profile fields?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's name or settings?
  - id: deleteUser
    intent: Delete a test user account
    question: How do I remove a test user account?
  - id: getUserFeed
    intent: Get a user's timeline feed
    question: What posts has a user published on their timeline?
  phrasing_ops: 5
  slug: meta-users-api
arazzos:
- description: Resolve the authenticated user and add them to a custom audience.
  name: Meta Add Current User To Audience
  slug: meta-add-current-user-to-audience-workflow
- description: Resolve the current user, read their full profile node, then pull their feed.
  name: Meta Audit Current User
  slug: meta-audit-current-user-workflow
- description: Snapshot a user, remove them from a custom audience, then delete the test user.
  name: Meta Decommission User Account
  slug: meta-decommission-user-account-workflow
- description: Resolve the current user from the access token and read their timeline feed.
  name: Meta Get Current User Feed
  slug: meta-get-current-user-feed-workflow
- description: Confirm a user exists, then add a hashed payload to a custom audience.
  name: Meta Onboard User To Audience
  slug: meta-onboard-user-to-audience-workflow
- description: Configure a test user with an update, then delete the test user to clean up.
  name: Meta Provision Then Cleanup Test User
  slug: meta-provision-then-cleanup-test-user-workflow
- description: Read a target user's feed and resolve the caller's own identity for context.
  name: Meta Read User Feed And Identity
  slug: meta-read-user-feed-and-identity-workflow
- description: Read a specific user's profile and then pull their timeline feed.
  name: Meta Read User Then Feed
  slug: meta-read-user-then-feed-workflow
- description: Resolve the caller, add a new cohort to an audience, then remove stale members.
  name: Meta Refresh Audience Cohort
  slug: meta-refresh-audience-cohort-workflow
- description: Add a fresh set of hashed users to a custom audience and remove a stale set.
  name: Meta Sync Custom Audience Membership
  slug: meta-sync-custom-audience-membership-workflow
- description: Unblock a user from a page, then add them to a custom audience.
  name: Meta Unblock And Add To Audience
  slug: meta-unblock-and-add-to-audience-workflow
- description: Resolve the current user, update their profile, then read it back to confirm.
  name: Meta Update Current User Profile
  slug: meta-update-current-user-profile-workflow
- description: Read a user, branch on whether it exists, and apply an update when found.
  name: Meta Verify And Update User
  slug: meta-verify-and-update-user-workflow
artifact_total: 70
collections:
- collection_type: postman
  name: Meta Graph API - User
  slug: postman-meta
- collection_type: open
  name: Meta Custom Audiences API
  slug: open-meta-custom-audiences-api
- collection_type: open
  name: Meta Pages API
  slug: open-meta-pages-api
- collection_type: open
  name: Meta Users API
  slug: open-meta-users-api
- collection_type: open
  name: Meta Graph API - User
  slug: open-meta
common:
- group: company
  title: ''
  type: Website
  url: https://www.meta.com
- group: operate
  href: https://artifacts.apis.io/meta/rate-limits/meta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meta/plans/meta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meta-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meta/rules/meta-rules.yml
  title: ''
  type: Spectral
  url: rules/meta-rules.yml
- group: design
  href: https://artifacts.apis.io/meta/rules/meta-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/meta-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/meta/vocabulary/meta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meta-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/meta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.facebook.com/docs/graph-api/guides/versioning
- group: other
  href: https://artifacts.apis.io/meta/hosts/meta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meta-hosts.yml
- group: build
  href: https://artifacts.apis.io/meta/integrations/meta-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/meta-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/meta/finops/meta-finops.yml
  title: ''
  type: FinOps
  url: finops/meta-finops.yml
- group: other
  href: https://artifacts.apis.io/meta/capabilities/meta-capability-edges.yml
  title: Meta Business Capability Map
  type: CapabilityMap
  url: capabilities/meta-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/meta/agentic-access/meta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/meta/security/meta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meta/security/meta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/meta/authentication/meta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meta/scopes/meta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meta-scopes.yml
- group: agent
  href: https://artifacts.apis.io/meta/well-known/meta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/meta/well-known/meta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meta-security.txt
- group: agent
  href: https://artifacts.apis.io/meta/mcp/meta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meta-mcp.yml
- group: other
  href: https://artifacts.apis.io/meta/overlays/meta-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meta-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/meta/conformance/meta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meta-conformance.yml
- group: design
  href: https://artifacts.apis.io/meta/errors/meta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meta/lifecycle/meta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meta-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/meta/conventions/meta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meta-conventions.yml
- group: operate
  href: https://artifacts.apis.io/meta/changelog/meta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meta-changelog.yml
- group: design
  href: https://artifacts.apis.io/meta/components/meta-components.yml
  title: ''
  type: Components
  url: components/meta-components.yml
- group: design
  href: https://artifacts.apis.io/meta/data-model/meta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meta-data-model.yml
- group: start
  href: https://artifacts.apis.io/meta/sandbox/meta-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/meta-sandbox.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/meta/overview
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-add-current-user-to-audience-workflow.yml
  title: Meta Add Current User To Audience
  type: Arazzo
  url: arazzo/meta-add-current-user-to-audience-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-audit-current-user-workflow.yml
  title: Meta Audit Current User
  type: Arazzo
  url: arazzo/meta-audit-current-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-decommission-user-account-workflow.yml
  title: Meta Decommission User Account
  type: Arazzo
  url: arazzo/meta-decommission-user-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-get-current-user-feed-workflow.yml
  title: Meta Get Current User Feed
  type: Arazzo
  url: arazzo/meta-get-current-user-feed-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-onboard-user-to-audience-workflow.yml
  title: Meta Onboard User To Audience
  type: Arazzo
  url: arazzo/meta-onboard-user-to-audience-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-provision-then-cleanup-test-user-workflow.yml
  title: Meta Provision Then Cleanup Test User
  type: Arazzo
  url: arazzo/meta-provision-then-cleanup-test-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-read-user-feed-and-identity-workflow.yml
  title: Meta Read User Feed And Identity
  type: Arazzo
  url: arazzo/meta-read-user-feed-and-identity-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-read-user-then-feed-workflow.yml
  title: Meta Read User Then Feed
  type: Arazzo
  url: arazzo/meta-read-user-then-feed-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-refresh-audience-cohort-workflow.yml
  title: Meta Refresh Audience Cohort
  type: Arazzo
  url: arazzo/meta-refresh-audience-cohort-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-sync-custom-audience-membership-workflow.yml
  title: Meta Sync Custom Audience Membership
  type: Arazzo
  url: arazzo/meta-sync-custom-audience-membership-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-unblock-and-add-to-audience-workflow.yml
  title: Meta Unblock And Add To Audience
  type: Arazzo
  url: arazzo/meta-unblock-and-add-to-audience-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-update-current-user-profile-workflow.yml
  title: Meta Update Current User Profile
  type: Arazzo
  url: arazzo/meta-update-current-user-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/meta/arazzo/meta-verify-and-update-user-workflow.yml
  title: Meta Verify And Update User
  type: Arazzo
  url: arazzo/meta-verify-and-update-user-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meta
- group: start
  title: Social technologies | Meta for Developers
  type: Portal
  url: https://developers.facebook.com/?no_redirect=1
- group: docs
  title: Meta Developer Documentation | Meta APIs, SDKs & Guides
  type: Documentation
  url: https://developers.facebook.com/docs/
- group: other
  title: Graph API Overview
  type: Overview
  url: https://developers.facebook.com/docs/graph-api/overview
- group: start
  title: Get Started
  type: GettingStarted
  url: https://developers.facebook.com/docs/graph-api/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.facebook.com/docs/facebook-login
- group: auth
  title: Access Tokens
  type: Authentication
  url: https://developers.facebook.com/docs/access-tokens
- group: operate
  title: Graph API Changelog
  type: ChangeLog
  url: https://developers.facebook.com/docs/graph-api/changelog
- group: docs
  title: Graph API Reference
  type: Reference
  url: https://developers.facebook.com/docs/graph-api/reference
- group: agent
  title: Meta Developer llms.txt
  type: LlmsText
  url: https://developers.facebook.com/llms.txt
- group: other
  href: https://artifacts.apis.io/meta/llms/meta-llms-index.yml
  title: llms.txt hierarchy and content negotiation
  type: AgentGuidance
  url: llms/meta-llms-index.yml
- group: company
  title: News for Developers | Facebook Developers
  type: Blog
  url: https://developers.facebook.com/blog/
- group: operate
  title: Status
  type: StatusPage
  url: https://metastatus.com/
- group: start
  title: Applications
  type: Console
  url: https://developers.facebook.com/apps/
- group: start
  title: Sign Up - Meta for Developers
  type: Signup
  url: https://developers.facebook.com/
- group: commercial
  title: Platform Terms - Meta for Developers
  type: TermsOfService
  url: https://developers.facebook.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facebook.com/privacy/explanation
- group: operate
  title: Developer Support - Meta for Developers
  type: Support
  url: https://developers.facebook.com/support/
- group: other
  title: Platform Bug Reports - Meta for Developers
  type: Bugs
  url: https://developers.facebook.com/support/bugs/
- group: operate
  title: Developer Community Forum - Meta for Developers
  type: Forums
  url: https://developers.facebook.com/community/
- group: operate
  title: Developer FAQ - Meta for Developers
  type: FAQ
  url: https://developers.facebook.com/support/faq/
- group: other
  title: Graph API Explorer
  type: Explorer
  url: https://developers.facebook.com/tools/explorer/
- group: build
  title: Developer Tools - Meta for Developers
  type: Tools
  url: https://developers.facebook.com/tools/
- group: other
  title: All Apps - Meta for Developers
  type: Applications
  url: https://developers.facebook.com/apps/
- group: operate
  title: Report an Incident - Meta for Developers
  type: Incident Report
  url: https://developers.facebook.com/incident/report/
- group: company
  title: Meta for Developers Newsletter | Meta for Developers
  type: Newsletter
  url: https://developers.facebook.com/m/signup/
- group: learn
  title: Videos for Developers
  type: Videos
  url: https://developers.facebook.com/videos/
- group: design
  title: Webhooks - Graph API
  type: Webhooks
  url: https://developers.facebook.com/docs/graph-api/webhooks
- group: auth
  title: Facebook Login Security
  type: Security
  url: https://developers.facebook.com/docs/facebook-login/security
- group: operate
  title: Rate Limits - Graph API
  type: RateLimits
  url: https://developers.facebook.com/docs/graph-api/overview/rate-limiting/
- group: design
  title: Versioning - Graph API
  type: Versioning
  url: https://developers.facebook.com/docs/graph-api/guides/versioning
- group: design
  title: Paginated Results
  type: Pagination
  url: https://developers.facebook.com/docs/graph-api/results
- group: build
  title: Meta Open Source on GitHub
  type: GitHubOrganization
  url: https://github.com/facebook
- group: other
  title: Meta Open Source
  type: Open Source
  url: https://opensource.fb.com/
- group: operate
  title: Stack Overflow - Facebook Graph API
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/facebook-graph-api
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/facebook/facebook-python-business-sdk
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/facebook/facebook-nodejs-business-sdk
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/facebook/facebook-php-business-sdk
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/facebook/facebook-java-business-sdk
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/facebook/facebook-ruby-business-sdk
- group: build
  title: iOS SDK
  type: SDKs
  url: https://github.com/facebook/facebook-ios-sdk
- group: build
  title: Android SDK
  type: SDKs
  url: https://github.com/facebook/facebook-android-sdk
- group: docs
  href: https://artifacts.apis.io/meta/json-schema/user.json
  title: User Schema
  type: JSONSchema
  url: json-schema/user.json
- group: docs
  href: https://artifacts.apis.io/meta/json-schema/page.json
  title: Page Schema
  type: JSONSchema
  url: json-schema/page.json
- group: docs
  href: https://artifacts.apis.io/meta/json-schema/post.json
  title: Post Schema
  type: JSONSchema
  url: json-schema/post.json
- group: docs
  href: https://artifacts.apis.io/meta/json-schema/ad-campaign.json
  title: Ad Campaign Schema
  type: JSONSchema
  url: json-schema/ad-campaign.json
- group: docs
  href: https://artifacts.apis.io/meta/json-schema/message.json
  title: Message Schema
  type: JSONSchema
  url: json-schema/message.json
- group: docs
  href: https://artifacts.apis.io/meta/json-schema/media.json
  title: Media Schema
  type: JSONSchema
  url: json-schema/media.json
- group: design
  href: https://artifacts.apis.io/meta/json-ld/meta-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/meta-context.jsonld
- group: commercial
  title: Plans
  type: Plans
  url: ''
- group: operate
  title: Rate Limits - Graph API
  type: RateLimits
  url: https://developers.facebook.com/docs/graph-api/overview/rate-limiting/
- group: design
  title: Versioning - Graph API
  type: Versioning
  url: https://developers.facebook.com/docs/graph-api/guides/versioning
- group: design
  title: Offset-based Pagination
  type: Pagination
  url: ''
- group: design
  title: Time-based Pagination
  type: Pagination
  url: ''
- group: design
  title: Cursor-based Pagination
  type: Pagination
  url: ''
- group: commercial
  href: https://artifacts.apis.io/meta/terms/meta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meta/privacy/meta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meta/eligibility/meta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/meta/data-license/meta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meta-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are HTML and no OpenAPI/GraphQL spec could be retrieved.
  evidence:
  - status: 200
    url: https://developers.facebook.com/docs/graph-api/reference/page/
  reason: js-rendered-docs
  state: unreadable
created: '2024-04-14T00:00:00.000Z'
description: Collection of Meta (Facebook) platform APIs for social networking, messaging, advertising, content publishing, AI, and developer tools across Facebook, Instagram, WhatsApp, Threads, and Messenger.
features:
- 'Meta (Facebook + Instagram + WhatsApp + Threads): hundreds of services across Social + Messaging + Ads'
- 'Detailed pricing: see https://developers.facebook.com/docs/marketing-api'
- 'Service: Facebook Graph API'
- 'Service: Marketing API'
- 'Service: Instagram Graph API'
- 'Service: Instagram Basic Display API'
- 'Service: WhatsApp Business Platform / Cloud API'
- 'Service: Threads API'
- 'Service: Messenger Platform'
- 'Service: Workplace by Meta API (sunset)'
- 'Service: Meta Conversion API (server-side events)'
finops:
- has_sources: true
  method: generated
  name: Meta Finops
  primary_unit: ''
  service_category: Social + Messaging + Ads
  slug: meta-finops
  template: false
image: https://about.meta.com/brand/resources/meta/our-logo/
json_schemas:
- name: Meta Marketing API Ad Campaign
  property_count: 24
  slug: ad-campaign
- name: Meta Graph API Media
  property_count: 26
  slug: media
- name: Meta Messaging API Message
  property_count: 17
  slug: message
- name: PagedList
  property_count: 2
  slug: meta-paged-list
- name: SuccessResponse
  property_count: 1
  slug: meta-success-response
- name: User
  property_count: 6
  slug: meta-user
- name: Meta Graph API Page
  property_count: 32
  slug: page
- name: Meta Graph API Post
  property_count: 28
  slug: post
- name: Meta Graph API User
  property_count: 26
  slug: user
jsonld:
- class_count: 0
  name: Meta Context
  property_count: 6
  slug: meta-context
layout: provider
mcp_servers:
- description: Meta operates two official MCP servers. (1) Developer Tools MCP connects an AI coding agent to Meta's developer platform to discover APIs, troubleshoot errors, check app health, monitor compliance, an
  name: Meta MCP Server
  slug: meta-mcp-yml
modified: '2026-06-20'
name: Meta
nav: Providers
network: true
overview: 'Meta is listed with 19 APIs on the [APIs.io](https://apis.io/) network, including Custom Audiences API, Pages API, Users API, and 16 more. Tagged areas include Meta, Advertising, Analytics, Artificial Intelligence, and Messaging.


  The Meta catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Meta''s developer surface includes authentication, changelog, sandbox, developer portal, documentation, getting-started guide, engineering blog, and 91 more developer resources.'
plans:
- name: Meta Plans Pricing
  plan_count: 3
  slug: meta-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Meta Rate Limits
  slug: meta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Meta — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: meta-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Meta API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: meta-rules
scopes:
- name: Meta Scopes
  scope_count: 15
  slug: meta-scopes
  summary_line: 15 scopes · implicit
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.16
  coverage:
    artifact_dirs: 46
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 57.7
    developer_ergonomics: 82.0
    discoverability: 63.3
    operational_transparency: 61.9
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meta/meta-2026-06-20T185238.png
security:
- kind: authentication
  name: Meta Authentication
  slug: meta-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Meta Domain Security
  slug: meta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meta Vulnerability Disclosure
  slug: meta-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: meta-user-profile-management
  slug: meta-user-profile-management
  url: https://artifacts.apis.io/meta/skills/meta-user-profile-management.md
slug: meta
tags:
- Meta
- Advertising
- Analytics
- Artificial Intelligence
- Messaging
- Social
- Social Media
- Virtual Reality
website: https://www.meta.com
---
