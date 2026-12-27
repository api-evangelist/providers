---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - https://blng.ai/pricing
  - https://billing.blng.ai/billing/products
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 3
  name: Blng Agentic Access
  operation_count: 101
  slug: blng-agentic-access
  summary_line: 101 operations · 58 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://users.blng.ai
  baseurl_source: declared
  description: REST API that manages BLNG users, roles and permissions, workspaces and workspace members, workspace and subscription invitations, organizations, SSO configuration, marketing consent, tooltips, and us
  name: BLNG User API
  phrasing_intents:
  - id: getUsersByUserId
    intent: Get a user
    question: How do I look up a single user by ID?
  - id: putUsersByUserId
    intent: Update a user
    question: Can I change a user's details after they are created?
  - id: getUsersByUserIdMarketingConsent
    intent: Check a user's marketing consent
    question: Has a user opted in to marketing emails, and is the one-time prompt still due?
  - id: putUsersByUserIdMarketingConsent
    intent: Record a user's marketing consent choice
    question: How do I record that a user opted in to marketing emails?
  - id: postCompositeCreateOrgAndSubscriptionWithUser
    intent: Create an org, subscription and attach a user
    question: Can I create an organization and subscription and attach a user to it in one call?
  - id: postCompositeCreateUserAndSubscription
    intent: Create a user and subscription together
    question: Can I create a new user and subscription in one transaction?
  phrasing_ops: 6
  slug: blng-user-api
- baseURL: https://billing.blng.ai
  baseurl_source: declared
  description: REST API that manages BLNG payment and billing — listing Stripe products and prices, creating Stripe checkout sessions and customer-portal sessions, confirming checkout, and submitting enterprise "con
  name: BLNG Billing API
  phrasing_intents:
  - id: postBillingRequestEnterprise
    intent: Submit an enterprise sales inquiry
    question: How do I contact sales for an enterprise plan?
  - id: getBillingProducts
    intent: List available billing products and prices
    question: Which plans and prices are available?
  - id: postBillingCreateCheckoutSession
    intent: Create a checkout session for a plan
    question: How do I generate a payment link to subscribe someone to a tier plan?
  - id: postBillingCreateCustomerPortal
    intent: Create a link to the customer billing portal
    question: How do I send a user to their billing portal?
  - id: postBillingConfirmCheckoutByStripeCheckoutSessionId
    intent: Confirm a Stripe checkout session
    question: How do I confirm a checkout session that didn't fire a webhook?
  phrasing_ops: 5
  slug: blng-billing-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Chat Prompts API from Blng — 2 operation(s) for chat prompts.
  name: Blng Chat Prompts API
  phrasing_intents:
  - id: submitChatPrompt
    intent: Submit a chat prompt to a design journey
    question: How do I send a design prompt to a shopping journey?
  - id: submitChatPromptV3
    intent: Submit a design-v3 prompt to a journey
    question: How do I submit a design-v3 prompt with a scene and variants?
  phrasing_ops: 2
  slug: blng-chat-prompts-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Composite API from Blng — 2 operation(s) for composite.
  name: Blng Composite API
  phrasing_intents:
  - id: postCompositeCreateOrgAndSubscriptionWithUser
    intent: Create an org, subscription and attach a user
    question: How do I create an organization and a subscription and attach an existing user to it in one call?
  - id: postCompositeCreateUserAndSubscription
    intent: Create a user and subscription together
    question: How do I create a new user and a new subscription in one transaction?
  phrasing_ops: 2
  slug: blng-composite-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Design Journey API from Blng — 16 operation(s) for design journey.
  name: Blng Design Journey API
  phrasing_intents:
  - id: listAssetsForUser
    intent: List a user's design assets
    question: What design assets have I uploaded?
  - id: createAssetUploadUrl
    intent: Create an upload slot for a design asset
    question: How do I upload a new design asset?
  - id: getAsset
    intent: Get a design asset's metadata
    question: What metadata is stored for one of my design assets?
  - id: getAssetDownloadUrl
    intent: Get a download URL for a design asset
    question: How do I download one of my design assets?
  - id: generateImageUploadURL
    intent: Generate a pre-signed URL for an image upload
    question: How do I get a presigned URL so I can upload a design image for a journey?
  - id: getAllImagesForJourney
    intent: List all images in a design journey
    question: What images are in a design journey?
  - id: getImageMetadata
    intent: Get metadata for a journey image
    question: What metadata is stored for one image in a journey?
  - id: deleteImage
    intent: Remove an image from a journey
    question: How do I delete an image from a design journey?
  phrasing_ops: 19
  slug: blng-design-journey-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Invitation API from Blng — 5 operation(s) for invitation.
  name: Blng Invitation API
  phrasing_intents:
  - id: postInvitations
    intent: Invite a user to a subscription
    question: How do I invite a new person to my subscription?
  - id: getInvitations
    intent: Find pending invitations by email
    question: Who has been invited to my subscription but hasn't accepted yet?
  - id: getInvitationsByInvitationId
    intent: Get one invitation
    question: What are the details of a specific invitation?
  - id: putInvitationsByInvitationId
    intent: Update an invitation
    question: Can I change the role or expiry of an invitation?
  - id: deleteInvitationsByInvitationId
    intent: Cancel an invitation
    question: How do I withdraw an invitation before it is accepted?
  - id: postInvitationsByInvitationIdResend
    intent: Resend an invitation
    question: Can I send the invitation email again to someone who didn't get it?
  - id: postInvitationsByInvitationIdAccept
    intent: Accept an invitation
    question: How does a new user accept an invitation to a subscription?
  - id: getInvitationsSubscriptionsBySubscriptionId
    intent: List invitations for a subscription
    question: Which invitations have been sent for a particular subscription?
  phrasing_ops: 8
  slug: blng-invitation-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Journeys API from Blng — 6 operation(s) for journeys.
  name: Blng Journeys API
  phrasing_intents:
  - id: getJourneys
    intent: List a user's journeys
    question: Which shopping or design journeys has a user started?
  - id: startNewJourney
    intent: Start a new journey
    question: How do I start a new shopping or design journey for a user?
  - id: getJourneysByDate
    intent: Get journeys for a user since a date
    question: Which journeys has a user created since a given timestamp?
  - id: restoreJourneysBulk
    intent: Restore several soft-deleted journeys
    question: Can I bring back many soft-deleted journeys at once?
  - id: getJourney
    intent: Get a journey
    question: What are the details of one journey?
  - id: deleteJourney
    intent: Delete a journey
    question: How do I delete a journey?
  - id: restoreJourney
    intent: Restore a soft-deleted journey
    question: Can I bring back a journey I deleted?
  - id: updateJourney
    intent: Update a journey
    question: How do I change the specifics of a journey?
  phrasing_ops: 8
  slug: blng-journeys-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Organization API from Blng — 3 operation(s) for organization.
  name: Blng Organization API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations
    question: Which organizations do I have access to?
  - id: postOrganizations
    intent: Create an organization
    question: How do I create a new organization?
  - id: getOrganizationsByOrganizationId
    intent: Get an organization
    question: What are the details of one organization?
  - id: putOrganizationsByOrganizationId
    intent: Update an organization
    question: How do I rename an organization?
  - id: postCompositeCreateOrgAndSubscriptionWithUser
    intent: Create org, subscription and attach user
    question: Can I create an organization, subscription and attach a user in one call?
  phrasing_ops: 5
  slug: blng-organization-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Prompts API from Blng — 4 operation(s) for prompts.
  name: Blng Prompts API
  phrasing_intents:
  - id: getPromptsForJourney
    intent: List prompts in a journey
    question: What design prompts have been submitted in a journey?
  - id: getPromptById
    intent: Get one prompt in a journey
    question: How do I fetch a single prompt from a journey?
  - id: cancelPromptProcessingBeforePlan
    intent: Cancel prompt processing before a plan
    question: How do I stop a design prompt before a plan is created?
  - id: cancelDesignPlanForPromptInJourney
    intent: Cancel a design plan for a prompt
    question: How do I cancel the plan a prompt generated?
  phrasing_ops: 4
  slug: blng-prompts-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Subscription API from Blng — 4 operation(s) for subscription.
  name: Blng Subscription API
  phrasing_intents:
  - id: postSubscriptions
    intent: Create a subscription
    question: How do I create a subscription for a user?
  - id: getSubscriptionsBySubscriptionId
    intent: Get a subscription
    question: What type and seats does a subscription have?
  - id: putSubscriptionsBySubscriptionId
    intent: Update a subscription
    question: Can I change the seats on an existing subscription?
  - id: postCompositeCreateOrgAndSubscriptionWithUser
    intent: Create org, subscription and attach user
    question: Can I create an organization, a subscription and attach a user in one call?
  - id: postCompositeCreateUserAndSubscription
    intent: Create user and subscription together
    question: Can I create a user and a subscription in one transaction?
  phrasing_ops: 5
  slug: blng-subscription-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The User Subscription API from Blng — 3 operation(s) for user subscription.
  name: Blng User Subscription API
  phrasing_intents:
  - id: getUsersByUserIdSubscriptions
    intent: List subscriptions a user has
    question: Which subscriptions are linked to a given user?
  - id: postUsersByUserIdSubscriptions
    intent: Link a subscription to a user
    question: How do I attach a subscription to a user?
  - id: getUsersByUserIdSubscriptionsBySubscriptionId
    intent: Get one subscription a user has
    question: What are the details of a single subscription a user holds?
  - id: putUsersByUserIdSubscriptionsBySubscriptionId
    intent: Update a user's subscription
    question: Can I change the details of a subscription a user already has?
  - id: getSubscriptionsBySubscriptionIdUsers
    intent: List users on a subscription
    question: Who are the users subscribed to a given subscription?
  phrasing_ops: 5
  slug: blng-user-subscription-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The User Tooltip API from Blng — 2 operation(s) for user tooltip.
  name: Blng User Tooltip API
  phrasing_intents:
  - id: getUsersByUserIdTooltips
    intent: Get tooltips shown to a user
    question: What tooltips are shown to a particular user?
  - id: postUsersByUserIdTooltipsResetAll
    intent: Reset all tooltips for a user
    question: How do I clear every tooltip a user has seen?
  phrasing_ops: 2
  slug: blng-user-tooltip-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Webhook API from Blng — 3 operation(s) for webhook.
  name: Blng Webhook API
  phrasing_intents:
  - id: postBillingWebhookCheckoutSessionCompleted
    intent: Handle a completed checkout session
    question: What happens when a customer finishes a Stripe checkout session?
  - id: postBillingWebhookCustomerSubscriptionUpdated
    intent: Handle a subscription update
    question: How do I react when a customer's subscription changes?
  - id: postBillingWebhookCustomerSubscriptionDeleted
    intent: Handle a subscription deletion
    question: What webhook fires when a customer cancels their subscription?
  phrasing_ops: 3
  slug: blng-webhook-api
- baseURL: https://journeys.blng.ai/v2
  baseurl_source: declared
  description: The Workspace API from Blng — 15 operation(s) for workspace.
  name: Blng Workspace API
  phrasing_intents:
  - id: getUsersByUserIdMemberships
    intent: List a user's workspace memberships
    question: Which workspaces is a given user a member of?
  - id: getUsersByUserIdWorkspaces
    intent: List workspaces a user can switch to
    question: What workspaces can a user switch to in the workspace switcher?
  - id: postUsersByUserIdWorkspaces
    intent: Create a team or enterprise workspace
    question: How do I create a new team or enterprise workspace?
  - id: getUsersByUserIdWorkspacesByWorkspaceId
    intent: Get one workspace a user belongs to
    question: What are the details of a specific workspace a user is in?
  - id: putUsersByUserIdWorkspacesByWorkspaceId
    intent: Update a workspace's name or picture
    question: How do I rename a workspace or change its picture?
  - id: getUsersByUserIdWorkspacesByWorkspaceIdMembers
    intent: List a workspace's members
    question: Who are the members of a workspace?
  - id: getUsersByUserIdWorkspacesByWorkspaceIdInvitations
    intent: List pending workspace invitations
    question: Which invitations are still pending for a workspace?
  - id: postUsersByUserIdWorkspacesByWorkspaceIdInvitations
    intent: Invite someone to a workspace
    question: How do I invite a teammate to a workspace?
  phrasing_ops: 20
  slug: blng-workspace-api
- baseURL: https://users.blng.ai
  baseurl_source: declared
  description: The User Library API from Blng — 2 operation(s) for user library.
  name: Blng User Library API
  phrasing_intents:
  - id: getUsersByUserIdLibrary
    intent: List a user's library items
    question: What does a user have saved in their library?
  - id: postUsersByUserIdLibrary
    intent: Create a library item
    question: How do I save a palette or filter to my library?
  - id: getUsersByUserIdLibraryByItemId
    intent: Get one library item
    question: What are the details of a specific library item?
  - id: putUsersByUserIdLibraryByItemId
    intent: Update a library item
    question: How do I rename a library item?
  - id: deleteUsersByUserIdLibraryByItemId
    intent: Delete a library item
    question: How do I remove an item from my library?
  phrasing_ops: 5
  slug: blng-user-library-api
- baseURL: https://users.blng.ai
  baseurl_source: declared
  description: The User Settings API from Blng — 1 operation(s) for user settings.
  name: Blng User Settings API
  phrasing_intents:
  - id: getUsersByUserIdSettings
    intent: Get a user's settings document
    question: What general settings does a user have?
  - id: putUsersByUserIdSettings
    intent: Replace a user's settings document
    question: How do I save a user's settings in one full write?
  phrasing_ops: 2
  slug: blng-user-settings-api
artifact_total: 30
asyncapis:
- description: ''
  name: Blng Webhooks
  slug: blng-webhooks
common:
- group: other
  href: https://artifacts.apis.io/blng/capabilities/blng-capability-edges.yml
  title: Blng Business Capability Map
  type: CapabilityMap
  url: capabilities/blng-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/blng/overlays/blng-journey-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blng-journey-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blng/agentic-access/blng-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blng-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blng/security/blng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blng-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blng.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blng.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blng.ai/getting-started/
- group: operate
  title: ''
  type: HelpCenter
  url: https://portal.blng.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://blng.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/blng/plans/blng-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blng-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://blng.ai/news
- group: operate
  title: ''
  type: Support
  url: mailto:support@blng.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.blng.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blng.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blng.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blng-ai/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/blng.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blng-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blng.ai/
- group: design
  href: https://artifacts.apis.io/blng/lifecycle/blng-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blng-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.blng.ai/
- group: auth
  href: https://artifacts.apis.io/blng/security/blng-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blng-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blng/authentication/blng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blng-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blng/scopes/blng-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blng-scopes.yml
- group: design
  href: https://artifacts.apis.io/blng/conventions/blng-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blng-conventions.yml
- group: design
  href: https://artifacts.apis.io/blng/errors/blng-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blng-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blng/data-model/blng-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blng-data-model.yml
- group: design
  href: https://artifacts.apis.io/blng/conformance/blng-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blng-conformance.yml
- group: operate
  href: https://artifacts.apis.io/blng/rate-limits/blng-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blng-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/blng/llms/blng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blng-llms.txt
- group: agent
  href: https://artifacts.apis.io/blng/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/blng/terms/blng-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blng-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blng/privacy/blng-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blng-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blng/compliance/blng-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blng-compliance.yml
- group: other
  href: https://artifacts.apis.io/blng/eligibility/blng-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blng-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blng/ai-preferences/blng-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blng-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blng/data-license/blng-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blng-data-license.yml
created: '2026-07-17'
description: BLNG is an AI-driven creative suite for the jewelry industry, giving jewelers, designers, brands, and retailers tools to explore, refine, and present designs fast and without compromise. Its Design product turns sketches, doodles, photos, illustrations, or text prompts into photorealistic renderings on web and iOS; Studio transforms CAD models into market-ready marketing photos and videos at scale; and Retail enables live, made-to-order design in-store. BLNG is a Speedinvest portfolio company. BLNG publishes no developer program, but the web application is backed by three first-party REST APIs whose OpenAPI definitions are served publicly and unauthenticated behind Swagger UI on its own hosts — a Journey API for design journeys, prompts, image assets and 3D model generation, a User API for users, workspaces, invitations, organizations and subscriptions, and a Billing API for Stripe-backed products, checkout and subscription webhooks. All three authenticate with AWS Cognito bearer
  tokens issued at auth.app.blng.ai.
finops:
- has_sources: true
  method: derived
  name: Blng Finops
  primary_unit: user
  service_category: ''
  slug: blng-finops
  template: false
image: https://cdn.sanity.io/images/4x3qe5zn/production/5354c7992cf9027bbe7400e2c4079f2c46e40cd8-4800x2520.png?w=1200&h=630
layout: provider
modified: '2026-08-13'
name: Blng
nav: Providers
network: true
overview: 'Blng publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including User API, Billing API, Chat Prompts API, and 13 more. Tagged areas include Company, Jewelry, Generative AI, Design, and Creative Tools.


  The Blng catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Blng''s developer surface includes documentation, getting-started guide, pricing, engineering blog, support, signup flow, authentication, and 30 more developer resources.'
plans:
- name: Blng Plans Pricing
  plan_count: 5
  slug: blng-plans-pricing
- name: Blng Price Estimates
  plan_count: 0
  slug: blng-price-estimates
random_paper: 19
rate_limits:
- limit_count: 2
  name: Blng Rate Limits
  slug: blng-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Blng API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 11
  slug: blng-rules
scopes:
- name: Blng Scopes
  scope_count: 4
  slug: blng-scopes
  summary_line: 4 scopes · implicit
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 17.9
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.93
  coverage:
    artifact_dirs: 39
    catalog_earned: 61.5
    catalog_earned_first_party: 12.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 52.8
    developer_ergonomics: 48.3
    discoverability: 71.4
    operational_transparency: 28.6
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 62.5
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/blng/blng-2026-07-25T203330.png
security:
- kind: authentication
  name: Blng Authentication
  slug: blng-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Blng Domain Security
  slug: blng-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Blng Trust Center
  slug: blng-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: blng-generate-a-3d-model
  slug: blng-generate-a-3d-model
  url: https://artifacts.apis.io/blng/skills/blng-generate-a-3d-model.md
- name: blng-manage-workspace-membership
  slug: blng-manage-workspace-membership
  url: https://artifacts.apis.io/blng/skills/blng-manage-workspace-membership.md
- name: blng-run-a-design-journey
  slug: blng-run-a-design-journey
  url: https://artifacts.apis.io/blng/skills/blng-run-a-design-journey.md
slug: blng
tags:
- Company
- Jewelry
- Generative AI
- Design
- Creative Tools
- Rendering
- Marketing
- Retail
- 3D Models
- Image Generation
- Workspace
- Billing
- OpenAPI
- AWS Cognito
website: https://blng.ai
---
