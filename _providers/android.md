---
access_model:
  confidence: high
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Android Agentic Access
  operation_count: 21
  slug: android-agentic-access
  summary_line: 21 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Core Android framework APIs for building Android applications.
  name: Android Platform APIs
  slug: android-platform-apis
- description: APIs for integrating Google services into Android apps.
  name: Google Play Services APIs
  slug: google-play-services-apis
- description: Firebase SDKs and APIs for Android app development.
  name: Firebase Android APIs
  slug: firebase-android-apis
- description: Add maps, location, and geospatial data to Android applications.
  name: Google Maps Android API
  slug: google-maps-android-api
- description: Suite of libraries to help developers follow best practices.
  name: Android Jetpack APIs
  slug: android-jetpack-apis
- description: Programmatically manage app releases and track analytics.
  name: Google Play Console API
  slug: google-play-console-api
- description: Implement in-app purchases and subscriptions.
  name: Google Play Billing API
  slug: google-play-billing-api
- description: Native Development Kit for implementing parts of Android apps in C and C++ for performance-critical code.
  name: Android NDK APIs
  slug: android-ndk-apis
- description: On-device machine learning APIs for text recognition, face detection, barcode scanning, image labeling, and more.
  name: Google ML Kit Android APIs
  slug: google-ml-kit-android-apis
- description: Health data platform providing a single consolidated interface for accessing user health and fitness data across apps.
  name: Android Health Connect API
  slug: android-health-connect-api
- description: Jetpack library for camera app development with consistent behavior across Android devices.
  name: Android CameraX API
  slug: android-camerax-api
- description: APIs for building applications for Wear OS smartwatches and wearable devices.
  name: Wear OS APIs
  slug: wear-os-apis
- description: APIs for building apps for Android Auto and Android Automotive OS in-vehicle experiences.
  name: Android for Cars APIs
  slug: android-for-cars-apis
- description: Monetize Android apps with in-app advertising including banner, interstitial, native, and rewarded ad formats.
  name: Google AdMob Android API
  slug: google-admob-android-api
- description: Framework APIs for building accessible applications and custom accessibility services.
  name: Android Accessibility APIs
  slug: android-accessibility-apis
- description: APIs and tools for building apps optimized for the television experience using Compose for TV and Leanback.
  name: Android TV APIs
  slug: android-tv-apis
- description: Verify that interactions and server requests come from genuine apps on genuine Android devices.
  name: Google Play Integrity API
  slug: google-play-integrity-api
- description: Unified API for managing user credentials including passkeys, passwords, and federated sign-in.
  name: Android Credential Manager API
  slug: android-credential-manager-api
- description: On-device generative AI powered by Gemini Nano for summarization, proofreading, rewriting, and image description without network connectivity.
  name: Gemini Nano On-Device AI API
  slug: gemini-nano-on-device-ai-api
- description: Cloud-based Gemini API for integrating generative AI capabilities into Android applications.
  name: Gemini Developer API for Android
  slug: gemini-developer-api-for-android
- baseURL: https://developer.android.com
  baseurl_source: declared
  description: Refund orders placed through Google Play for in-app products and subscriptions.
  name: Android Orders API
  phrasing_intents:
  - id: refundOrder
    intent: Refund a subscription or in-app purchase
    question: How do I refund a user's subscription purchase?
  phrasing_ops: 1
  slug: android-orders-api
- baseURL: https://developer.android.com
  baseurl_source: declared
  description: Manage in-app product and subscription purchases, including verification, acknowledgment, and consumption of purchase tokens.
  name: Android Purchases API
  phrasing_intents:
  - id: getPurchaseProduct
    intent: Check an in-app purchase's status
    question: Has a user's in-app purchase been consumed yet?
  - id: acknowledgePurchaseProduct
    intent: Acknowledge an in-app purchase
    question: What happens if I don't acknowledge an in-app purchase?
  - id: consumePurchaseProduct
    intent: Consume an in-app purchase
    question: How do I mark an in-app purchase as consumed so it can be bought again?
  - id: getPurchaseSubscription
    intent: Check a subscription purchase's status
    question: Is a user's subscription still valid and when does it expire?
  - id: acknowledgePurchaseSubscription
    intent: Acknowledge a subscription purchase
    question: How long do I have to acknowledge a subscription purchase before it is refunded?
  - id: cancelPurchaseSubscription
    intent: Cancel a subscription purchase
    question: How do I cancel a user's subscription purchase?
  - id: deferPurchaseSubscription
    intent: Defer a subscription purchase
    question: Can I pause a subscription and renew it later?
  - id: revokePurchaseSubscription
    intent: Revoke a subscription purchase
    question: Can I immediately revoke a subscription and refund it?
  phrasing_ops: 10
  slug: android-purchases-api
- baseURL: https://developer.android.com
  baseurl_source: declared
  description: Retrieve user reviews from the Google Play Store and post developer replies to those reviews.
  name: Android Reviews API
  phrasing_intents:
  - id: listReviews
    intent: List user reviews for an app
    question: What do users say about my app on Google Play?
  - id: getReview
    intent: Get one user review
    question: What did a specific user say in their review?
  - id: replyToReview
    intent: Reply to a user review
    question: How do I respond to a negative review from a user?
  phrasing_ops: 3
  slug: android-reviews-api
- baseURL: https://developer.android.com
  baseurl_source: declared
  description: Create, manage, and query subscription products and their base plans, offers, and purchase entitlements.
  name: Android Subscriptions API
  phrasing_intents:
  - id: getPurchaseSubscription
    intent: Check a subscription purchase's validity
    question: Is a user's subscription purchase still valid and when does it expire?
  - id: acknowledgePurchaseSubscription
    intent: Acknowledge a subscription purchase
    question: What happens if I don't acknowledge a subscription purchase within three days?
  - id: cancelPurchaseSubscription
    intent: Cancel a subscription purchase
    question: Does a canceled subscription still renew automatically?
  - id: deferPurchaseSubscription
    intent: Defer a subscription purchase
    question: Can I pause a subscription and resume it later at a set date?
  - id: revokePurchaseSubscription
    intent: Refund and revoke a subscription
    question: Can I immediately revoke a subscription and issue a refund?
  - id: getSubscriptionPurchaseV2
    intent: Get a subscription purchase with v2
    question: Can I get the latest subscription purchase state using the v2 API?
  - id: listSubscriptions
    intent: List an app's subscriptions
    question: Which subscriptions are defined for my app?
  - id: createSubscription
    intent: Create a subscription product
    question: How do I add a new subscription to my app?
  phrasing_ops: 13
  slug: android-subscriptions-api
arazzos:
- description: Find a subscription in the catalog, read its current configuration, patch it with a field mask, and verify the change.
  name: Android Audit and Update a Subscription Product
  slug: android-audit-update-subscription-workflow
- description: Cancel a subscriber's auto-renewal from your own support tooling while leaving their paid access intact until expiry.
  name: Android Cancel a Subscription Purchase
  slug: android-cancel-subscription-purchase-workflow
- description: Read a subscriber's current expiry time and push it forward as a goodwill credit or service-outage make-good.
  name: Android Defer a Subscription Renewal
  slug: android-defer-subscription-renewal-workflow
- description: Verify a consumable in-app purchase, acknowledge it, then consume it so the user can buy the item again.
  name: Android Grant and Consume a Consumable Purchase
  slug: android-grant-consumable-purchase-workflow
- description: Create a subscription product with its base plan and listing, then attach an introductory offer and verify it landed.
  name: Android Launch a Subscription Product with an Introductory Offer
  slug: android-launch-subscription-product-workflow
- description: Poll the voided purchases feed for refunds and chargebacks, then re-verify each token so revoked entitlements can be clawed back.
  name: Android Reconcile Voided Purchases
  slug: android-reconcile-voided-purchases-workflow
- description: Resolve a purchase token to its Google Play order id, refund that order, and optionally revoke the entitlement.
  name: Android Refund a Play Order
  slug: android-refund-order-workflow
- description: Pre-flight a subscription product's base plans and offers, then delete it if it was never published, or archive it if it was.
  name: Android Retire an Unpublished Subscription Product
  slug: android-retire-subscription-product-workflow
- description: Page the Play Store review feed, read a single review in full, and post or update the developer reply.
  name: Android Triage and Reply to App Reviews
  slug: android-review-triage-reply-workflow
- description: Immediately terminate a subscriber's access and issue a refund, with a pre-flight read and a post-revoke state confirmation.
  name: Android Revoke and Refund a Subscription Purchase
  slug: android-revoke-subscription-purchase-workflow
- description: Validate a Google Play in-app product purchase token and acknowledge it before the three-day auto-refund window closes.
  name: Android Verify and Acknowledge an In-App Product Purchase
  slug: android-verify-acknowledge-product-purchase-workflow
- description: Validate a new subscription purchase with the Subscriptions v2 API and acknowledge it before the three-day auto-refund window closes.
  name: Android Verify and Acknowledge a Subscription Purchase
  slug: android-verify-acknowledge-subscription-purchase-workflow
artifact_total: 241
collections:
- collection_type: postman
  name: Google Play Developer Orders API
  slug: postman-android-orders-api
- collection_type: postman
  name: Google Play Developer Orders Purchases API
  slug: postman-android-purchases-api
- collection_type: postman
  name: Google Play Developer Orders Reviews API
  slug: postman-android-reviews-api
- collection_type: postman
  name: Google Play Developer Orders Subscriptions API
  slug: postman-android-subscriptions-api
- collection_type: open
  name: Google Play Developer Orders API
  slug: open-android-orders-api
- collection_type: open
  name: Google Play Developer Orders Purchases API
  slug: open-android-purchases-api
- collection_type: open
  name: Google Play Developer Orders Subscriptions API
  slug: open-android-subscriptions-api
- collection_type: open
  name: Google Play Developer API
  slug: open-google-play-developer-api
common:
- group: design
  href: https://artifacts.apis.io/android/rules/android-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/android-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/android/rules/android-rules.yml
  title: ''
  type: Spectral
  url: rules/android-rules.yml
- group: design
  href: https://artifacts.apis.io/android/rules/android-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/android-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/android/json-ld/google-play-developer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-play-developer-context.jsonld
- group: design
  href: https://artifacts.apis.io/android/vocabulary/android-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/android-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.android.com/google/play/billing/play-developer-apis-release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: other
  href: https://artifacts.apis.io/android/hosts/android-hosts.yml
  title: ''
  type: Hosts
  url: hosts/android-hosts.yml
- group: build
  href: https://artifacts.apis.io/android/integrations/android-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/android-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/android/packages/android-packages.yml
  title: ''
  type: SDKs
  url: packages/android-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.android.com/enterprise/essentials/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.android.com/safety/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.android.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.android.com/enterprise/management/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.android.com/
- group: commercial
  href: https://artifacts.apis.io/android/plans/android-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/android-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/android/rate-limits/android-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/android-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/android/finops/android-finops.yml
  title: ''
  type: FinOps
  url: finops/android-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.android.com/
- group: other
  href: https://artifacts.apis.io/android/capabilities/android-capability-edges.yml
  title: Android Business Capability Map
  type: CapabilityMap
  url: capabilities/android-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/android/overview
- group: agent
  href: https://artifacts.apis.io/android/agentic-access/android-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/android-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/android/security/android-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/android-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/android/authentication/android-authentication.yml
  title: ''
  type: Authentication
  url: authentication/android-authentication.yml
- group: auth
  href: https://artifacts.apis.io/android/scopes/android-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/android-scopes.yml
- group: build
  href: https://artifacts.apis.io/android/packages/android-packages.yml
  title: ''
  type: Packages
  url: packages/android-packages.yml
- group: agent
  href: https://artifacts.apis.io/android/well-known/android-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/android-well-known.yml
- group: auth
  href: https://artifacts.apis.io/android/well-known/android-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/android-security.txt
- group: agent
  href: https://artifacts.apis.io/android/mcp/android-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/android-mcp.yml
- group: other
  href: https://artifacts.apis.io/android/overlays/android-google-play-developer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/android-google-play-developer-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/android/conformance/android-conformance.yml
  title: ''
  type: Conformance
  url: conformance/android-conformance.yml
- group: design
  href: https://artifacts.apis.io/android/errors/android-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/android-problem-types.yml
- group: design
  href: https://artifacts.apis.io/android/lifecycle/android-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/android-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/android/security/android-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/android-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/android/sandbox/android-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/android-sandbox.yml
- group: design
  href: https://artifacts.apis.io/android/conventions/android-conventions.yml
  title: ''
  type: Conventions
  url: conventions/android-conventions.yml
- group: operate
  href: https://artifacts.apis.io/android/changelog/android-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/android-changelog.yml
- group: build
  href: https://artifacts.apis.io/android/cli/android-cli.yml
  title: ''
  type: CLI
  url: cli/android-cli.yml
- group: design
  href: https://artifacts.apis.io/android/data-model/android-data-model.yml
  title: ''
  type: DataModel
  url: data-model/android-data-model.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/android_by_google
- group: start
  title: ''
  type: Portal
  url: https://developer.android.com
- group: company
  title: ''
  type: Blog
  url: https://android-developers.googleblog.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/android
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/android
- group: other
  title: ''
  type: X
  url: https://twitter.com/AndroidDev
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/androiddevelopers
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.android.com/get-started/overview
- group: learn
  title: ''
  type: Training
  url: https://developer.android.com/courses
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.android.com/about/versions
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/android/skills
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-audit-update-subscription-workflow.yml
  title: Android Audit and Update a Subscription Product
  type: Arazzo
  url: arazzo/android-audit-update-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-cancel-subscription-purchase-workflow.yml
  title: Android Cancel a Subscription Purchase
  type: Arazzo
  url: arazzo/android-cancel-subscription-purchase-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-defer-subscription-renewal-workflow.yml
  title: Android Defer a Subscription Renewal
  type: Arazzo
  url: arazzo/android-defer-subscription-renewal-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-grant-consumable-purchase-workflow.yml
  title: Android Grant and Consume a Consumable Purchase
  type: Arazzo
  url: arazzo/android-grant-consumable-purchase-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-launch-subscription-product-workflow.yml
  title: Android Launch a Subscription Product with an Introductory Offer
  type: Arazzo
  url: arazzo/android-launch-subscription-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-reconcile-voided-purchases-workflow.yml
  title: Android Reconcile Voided Purchases
  type: Arazzo
  url: arazzo/android-reconcile-voided-purchases-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-refund-order-workflow.yml
  title: Android Refund a Play Order
  type: Arazzo
  url: arazzo/android-refund-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-retire-subscription-product-workflow.yml
  title: Android Retire an Unpublished Subscription Product
  type: Arazzo
  url: arazzo/android-retire-subscription-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-review-triage-reply-workflow.yml
  title: Android Triage and Reply to App Reviews
  type: Arazzo
  url: arazzo/android-review-triage-reply-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-revoke-subscription-purchase-workflow.yml
  title: Android Revoke and Refund a Subscription Purchase
  type: Arazzo
  url: arazzo/android-revoke-subscription-purchase-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-verify-acknowledge-product-purchase-workflow.yml
  title: Android Verify and Acknowledge an In-App Product Purchase
  type: Arazzo
  url: arazzo/android-verify-acknowledge-product-purchase-workflow.yml
- group: design
  href: https://artifacts.apis.io/android/arazzo/android-verify-acknowledge-subscription-purchase-workflow.yml
  title: Android Verify and Acknowledge a Subscription Purchase
  type: Arazzo
  url: arazzo/android-verify-acknowledge-subscription-purchase-workflow.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/android/android-cli-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/android/ai-samples
created: '2024-01-01'
description: Collection of APIs and services available in the Android ecosystem.
examples:
- key_count: 6
  name: Android Acknowledgepurchaseproduct Example
  slug: android-acknowledgepurchaseproduct-example
- key_count: 6
  name: Android Acknowledgepurchasesubscription Example
  slug: android-acknowledgepurchasesubscription-example
- key_count: 6
  name: Android Createsubscription Example
  slug: android-createsubscription-example
- key_count: 6
  name: Android Createsubscriptionoffer Example
  slug: android-createsubscriptionoffer-example
- key_count: 6
  name: Android Deferpurchasesubscription Example
  slug: android-deferpurchasesubscription-example
- key_count: 6
  name: Android Getpurchaseproduct Example
  slug: android-getpurchaseproduct-example
- key_count: 6
  name: Android Getpurchasesubscription Example
  slug: android-getpurchasesubscription-example
- key_count: 6
  name: Android Getreview Example
  slug: android-getreview-example
- key_count: 6
  name: Android Getsubscription Example
  slug: android-getsubscription-example
- key_count: 6
  name: Android Getsubscriptionpurchasev2 Example
  slug: android-getsubscriptionpurchasev2-example
- key_count: 6
  name: Android Listreviews Example
  slug: android-listreviews-example
- key_count: 6
  name: Android Listsubscriptionoffers Example
  slug: android-listsubscriptionoffers-example
- key_count: 6
  name: Android Listsubscriptions Example
  slug: android-listsubscriptions-example
- key_count: 6
  name: Android Listvoidedpurchases Example
  slug: android-listvoidedpurchases-example
- key_count: 6
  name: Android Replytoreview Example
  slug: android-replytoreview-example
- key_count: 6
  name: Android Updatesubscription Example
  slug: android-updatesubscription-example
- key_count: 6
  name: Google Play Developer Base Plan Example
  slug: google-play-developer-base-plan-example
- key_count: 0
  name: Google Play Developer Comment Example
  slug: google-play-developer-comment-example
- key_count: 1
  name: Google Play Developer Developer Comment Example
  slug: google-play-developer-developer-comment-example
- key_count: 11
  name: Google Play Developer Device Metadata Example
  slug: google-play-developer-device-metadata-example
- key_count: 1
  name: Google Play Developer Error Example
  slug: google-play-developer-error-example
- key_count: 4
  name: Google Play Developer Introductory Price Info Example
  slug: google-play-developer-introductory-price-info-example
- key_count: 2
  name: Google Play Developer List Subscription Offers Response Example
  slug: google-play-developer-list-subscription-offers-response-example
- key_count: 2
  name: Google Play Developer List Subscriptions Response Example
  slug: google-play-developer-list-subscriptions-response-example
- key_count: 3
  name: Google Play Developer Money Example
  slug: google-play-developer-money-example
- key_count: 3
  name: Google Play Developer Page Info Example
  slug: google-play-developer-page-info-example
- key_count: 15
  name: Google Play Developer Product Purchase Example
  slug: google-play-developer-product-purchase-example
- key_count: 1
  name: Google Play Developer Product Purchases Acknowledge Request Example
  slug: google-play-developer-product-purchases-acknowledge-request-example
- key_count: 3
  name: Google Play Developer Review Example
  slug: google-play-developer-review-example
- key_count: 1
  name: Google Play Developer Reviews List Response Example
  slug: google-play-developer-reviews-list-response-example
- key_count: 1
  name: Google Play Developer Reviews Reply Request Example
  slug: google-play-developer-reviews-reply-request-example
- key_count: 1
  name: Google Play Developer Reviews Reply Response Example
  slug: google-play-developer-reviews-reply-response-example
- key_count: 2
  name: Google Play Developer Subscription Deferral Info Example
  slug: google-play-developer-subscription-deferral-info-example
- key_count: 5
  name: Google Play Developer Subscription Example
  slug: google-play-developer-subscription-example
- key_count: 4
  name: Google Play Developer Subscription Listing Example
  slug: google-play-developer-subscription-listing-example
- key_count: 9
  name: Google Play Developer Subscription Offer Example
  slug: google-play-developer-subscription-offer-example
- key_count: 3
  name: Google Play Developer Subscription Offer Phase Example
  slug: google-play-developer-subscription-offer-phase-example
- key_count: 20
  name: Google Play Developer Subscription Purchase Example
  slug: google-play-developer-subscription-purchase-example
- key_count: 5
  name: Google Play Developer Subscription Purchase Line Item Example
  slug: google-play-developer-subscription-purchase-line-item-example
- key_count: 11
  name: Google Play Developer Subscription Purchase V2 Example
  slug: google-play-developer-subscription-purchase-v2-example
- key_count: 1
  name: Google Play Developer Subscription Purchases Acknowledge Request Example
  slug: google-play-developer-subscription-purchases-acknowledge-request-example
- key_count: 0
  name: Google Play Developer Subscription Purchases Defer Request Example
  slug: google-play-developer-subscription-purchases-defer-request-example
- key_count: 1
  name: Google Play Developer Subscription Purchases Defer Response Example
  slug: google-play-developer-subscription-purchases-defer-response-example
- key_count: 3
  name: Google Play Developer Subscription Tax And Compliance Settings Example
  slug: google-play-developer-subscription-tax-and-compliance-settings-example
- key_count: 2
  name: Google Play Developer Timestamp Example
  slug: google-play-developer-timestamp-example
- key_count: 2
  name: Google Play Developer Token Pagination Example
  slug: google-play-developer-token-pagination-example
- key_count: 10
  name: Google Play Developer User Comment Example
  slug: google-play-developer-user-comment-example
- key_count: 8
  name: Google Play Developer Voided Purchase Example
  slug: google-play-developer-voided-purchase-example
- key_count: 1
  name: Google Play Developer Voided Purchases List Response Example
  slug: google-play-developer-voided-purchases-list-response-example
features:
- description: Modern declarative UI toolkit for building native Android interfaces with less code and powerful tools.
  name: Jetpack Compose
- description: Design system providing components, layouts, and guidelines for building consistent Android user experiences.
  name: Material Design
- description: Run machine learning models locally on devices with ML Kit and Gemini Nano for privacy-preserving AI features.
  name: On-Device AI
- description: Unified health data platform allowing apps to share and access user health and fitness data with user consent.
  name: Health Connect
- description: Build apps that work seamlessly across phones, tablets, wearables, TVs, and cars with adaptive layouts.
  name: Multi-Device Experiences
- description: Protect apps with Play Integrity API, Credential Manager for passkeys, and built-in security best practices.
  name: App Security
finops:
- has_sources: true
  method: derived
  name: Android Finops
  primary_unit: monthly calls
  service_category: ''
  slug: android-finops
  template: false
image: https://lh3.googleusercontent.com/LYUDWiiqyTSiwzbPsJnYhfTzA3kUAoYgRy_1mpKTZOuLtpaMTaNdPKm8Xesm5mxA_zUSIGy6RO4PxhUnIDgTgbmroxgVpudnc0XKWW0cByZXppI2WGo=n-w1440-h810-fcrop64=1,000011c8ffffef1c-rw
integrations:
- description: Integrate cloud backend services including authentication, real-time database, cloud messaging, and analytics.
  name: Firebase
- description: Add interactive maps, location services, and geospatial data to Android applications.
  name: Google Maps
- description: Access Google platform capabilities including authentication, location, and Google Drive APIs.
  name: Google Play Services
- description: Deploy custom machine learning models on Android devices for real-time inference with hardware acceleration.
  name: TensorFlow Lite
json_schemas:
- name: Android Application
  property_count: 15
  slug: android-app
- name: BasePlan
  property_count: 6
  slug: android-baseplan
- name: Comment
  property_count: 2
  slug: android-comment
- name: DeveloperComment
  property_count: 2
  slug: android-developercomment
- name: DeviceMetadata
  property_count: 11
  slug: android-devicemetadata
- name: Error
  property_count: 1
  slug: android-error
- name: IntroductoryPriceInfo
  property_count: 4
  slug: android-introductorypriceinfo
- name: ListSubscriptionOffersResponse
  property_count: 2
  slug: android-listsubscriptionoffersresponse
- name: ListSubscriptionsResponse
  property_count: 2
  slug: android-listsubscriptionsresponse
- name: Money
  property_count: 3
  slug: android-money
- name: PageInfo
  property_count: 3
  slug: android-pageinfo
- name: ProductPurchase
  property_count: 15
  slug: android-productpurchase
- name: ProductPurchasesAcknowledgeRequest
  property_count: 1
  slug: android-productpurchasesacknowledgerequest
- name: Review
  property_count: 3
  slug: android-review
- name: ReviewsListResponse
  property_count: 3
  slug: android-reviewslistresponse
- name: ReviewsReplyRequest
  property_count: 1
  slug: android-reviewsreplyrequest
- name: ReviewsReplyResponse
  property_count: 1
  slug: android-reviewsreplyresponse
- name: Subscription
  property_count: 6
  slug: android-subscription
- name: SubscriptionDeferralInfo
  property_count: 2
  slug: android-subscriptiondeferralinfo
- name: SubscriptionListing
  property_count: 4
  slug: android-subscriptionlisting
- name: SubscriptionOffer
  property_count: 9
  slug: android-subscriptionoffer
- name: SubscriptionOfferPhase
  property_count: 3
  slug: android-subscriptionofferphase
- name: SubscriptionPurchase
  property_count: 21
  slug: android-subscriptionpurchase
- name: SubscriptionPurchaseLineItem
  property_count: 5
  slug: android-subscriptionpurchaselineitem
- name: SubscriptionPurchasesAcknowledgeRequest
  property_count: 1
  slug: android-subscriptionpurchasesacknowledgerequest
- name: SubscriptionPurchasesDeferRequest
  property_count: 1
  slug: android-subscriptionpurchasesdeferrequest
- name: SubscriptionPurchasesDeferResponse
  property_count: 1
  slug: android-subscriptionpurchasesdeferresponse
- name: SubscriptionPurchaseV2
  property_count: 11
  slug: android-subscriptionpurchasev2
- name: SubscriptionTaxAndComplianceSettings
  property_count: 3
  slug: android-subscriptiontaxandcompliancesettings
- name: Timestamp
  property_count: 2
  slug: android-timestamp
- name: TokenPagination
  property_count: 2
  slug: android-tokenpagination
- name: UserComment
  property_count: 12
  slug: android-usercomment
- name: VoidedPurchase
  property_count: 8
  slug: android-voidedpurchase
- name: VoidedPurchasesListResponse
  property_count: 3
  slug: android-voidedpurchaseslistresponse
- name: BasePlan
  property_count: 6
  slug: google-play-developer-base-plan
- name: Comment
  property_count: 0
  slug: google-play-developer-comment
- name: DeveloperComment
  property_count: 1
  slug: google-play-developer-developer-comment
- name: DeviceMetadata
  property_count: 11
  slug: google-play-developer-device-metadata
- name: Error
  property_count: 1
  slug: google-play-developer-error
- name: IntroductoryPriceInfo
  property_count: 4
  slug: google-play-developer-introductory-price-info
- name: ListSubscriptionOffersResponse
  property_count: 2
  slug: google-play-developer-list-subscription-offers-response
- name: ListSubscriptionsResponse
  property_count: 2
  slug: google-play-developer-list-subscriptions-response
- name: Money
  property_count: 3
  slug: google-play-developer-money
- name: PageInfo
  property_count: 3
  slug: google-play-developer-page-info
- name: ProductPurchase
  property_count: 15
  slug: google-play-developer-product-purchase
- name: ProductPurchasesAcknowledgeRequest
  property_count: 1
  slug: google-play-developer-product-purchases-acknowledge-request
- name: Review
  property_count: 3
  slug: google-play-developer-review
- name: ReviewsListResponse
  property_count: 1
  slug: google-play-developer-reviews-list-response
- name: ReviewsReplyRequest
  property_count: 1
  slug: google-play-developer-reviews-reply-request
- name: ReviewsReplyResponse
  property_count: 1
  slug: google-play-developer-reviews-reply-response
- name: SubscriptionDeferralInfo
  property_count: 2
  slug: google-play-developer-subscription-deferral-info
- name: SubscriptionListing
  property_count: 4
  slug: google-play-developer-subscription-listing
- name: SubscriptionOfferPhase
  property_count: 3
  slug: google-play-developer-subscription-offer-phase
- name: SubscriptionOffer
  property_count: 9
  slug: google-play-developer-subscription-offer
- name: SubscriptionPurchaseLineItem
  property_count: 5
  slug: google-play-developer-subscription-purchase-line-item
- name: SubscriptionPurchase
  property_count: 20
  slug: google-play-developer-subscription-purchase
- name: SubscriptionPurchaseV2
  property_count: 11
  slug: google-play-developer-subscription-purchase-v2
- name: SubscriptionPurchasesAcknowledgeRequest
  property_count: 1
  slug: google-play-developer-subscription-purchases-acknowledge-request
- name: SubscriptionPurchasesDeferRequest
  property_count: 0
  slug: google-play-developer-subscription-purchases-defer-request
- name: SubscriptionPurchasesDeferResponse
  property_count: 1
  slug: google-play-developer-subscription-purchases-defer-response
- name: Subscription
  property_count: 5
  slug: google-play-developer-subscription
- name: SubscriptionTaxAndComplianceSettings
  property_count: 3
  slug: google-play-developer-subscription-tax-and-compliance-settings
- name: Timestamp
  property_count: 2
  slug: google-play-developer-timestamp
- name: TokenPagination
  property_count: 2
  slug: google-play-developer-token-pagination
- name: UserComment
  property_count: 10
  slug: google-play-developer-user-comment
- name: VoidedPurchase
  property_count: 8
  slug: google-play-developer-voided-purchase
- name: VoidedPurchasesListResponse
  property_count: 1
  slug: google-play-developer-voided-purchases-list-response
json_structures:
- name: Android Structure
  property_count: 0
  slug: android-structure
- name: Google Play Developer Base Plan Structure
  property_count: 6
  slug: google-play-developer-base-plan-structure
- name: Google Play Developer Comment Structure
  property_count: 0
  slug: google-play-developer-comment-structure
- name: Google Play Developer Developer Comment Structure
  property_count: 1
  slug: google-play-developer-developer-comment-structure
- name: Google Play Developer Device Metadata Structure
  property_count: 11
  slug: google-play-developer-device-metadata-structure
- name: Google Play Developer Error Structure
  property_count: 1
  slug: google-play-developer-error-structure
- name: Google Play Developer Introductory Price Info Structure
  property_count: 4
  slug: google-play-developer-introductory-price-info-structure
- name: Google Play Developer List Subscription Offers Response Structure
  property_count: 2
  slug: google-play-developer-list-subscription-offers-response-structure
- name: Google Play Developer List Subscriptions Response Structure
  property_count: 2
  slug: google-play-developer-list-subscriptions-response-structure
- name: Google Play Developer Money Structure
  property_count: 3
  slug: google-play-developer-money-structure
- name: Google Play Developer Page Info Structure
  property_count: 3
  slug: google-play-developer-page-info-structure
- name: Google Play Developer Product Purchase Structure
  property_count: 15
  slug: google-play-developer-product-purchase-structure
- name: Google Play Developer Product Purchases Acknowledge Request Structure
  property_count: 1
  slug: google-play-developer-product-purchases-acknowledge-request-structure
- name: Google Play Developer Review Structure
  property_count: 3
  slug: google-play-developer-review-structure
- name: Google Play Developer Reviews List Response Structure
  property_count: 1
  slug: google-play-developer-reviews-list-response-structure
- name: Google Play Developer Reviews Reply Request Structure
  property_count: 1
  slug: google-play-developer-reviews-reply-request-structure
- name: Google Play Developer Reviews Reply Response Structure
  property_count: 1
  slug: google-play-developer-reviews-reply-response-structure
- name: Google Play Developer Subscription Deferral Info Structure
  property_count: 2
  slug: google-play-developer-subscription-deferral-info-structure
- name: Google Play Developer Subscription Listing Structure
  property_count: 4
  slug: google-play-developer-subscription-listing-structure
- name: Google Play Developer Subscription Offer Phase Structure
  property_count: 3
  slug: google-play-developer-subscription-offer-phase-structure
- name: Google Play Developer Subscription Offer Structure
  property_count: 9
  slug: google-play-developer-subscription-offer-structure
- name: Google Play Developer Subscription Purchase Line Item Structure
  property_count: 5
  slug: google-play-developer-subscription-purchase-line-item-structure
- name: Google Play Developer Subscription Purchase Structure
  property_count: 20
  slug: google-play-developer-subscription-purchase-structure
- name: Google Play Developer Subscription Purchase V2 Structure
  property_count: 11
  slug: google-play-developer-subscription-purchase-v2-structure
- name: Google Play Developer Subscription Purchases Acknowledge Request Structure
  property_count: 1
  slug: google-play-developer-subscription-purchases-acknowledge-request-structure
- name: Google Play Developer Subscription Purchases Defer Request Structure
  property_count: 0
  slug: google-play-developer-subscription-purchases-defer-request-structure
- name: Google Play Developer Subscription Purchases Defer Response Structure
  property_count: 1
  slug: google-play-developer-subscription-purchases-defer-response-structure
- name: Google Play Developer Subscription Structure
  property_count: 5
  slug: google-play-developer-subscription-structure
- name: Google Play Developer Subscription Tax And Compliance Settings Structure
  property_count: 3
  slug: google-play-developer-subscription-tax-and-compliance-settings-structure
- name: Google Play Developer Timestamp Structure
  property_count: 2
  slug: google-play-developer-timestamp-structure
- name: Google Play Developer Token Pagination Structure
  property_count: 2
  slug: google-play-developer-token-pagination-structure
- name: Google Play Developer User Comment Structure
  property_count: 10
  slug: google-play-developer-user-comment-structure
- name: Google Play Developer Voided Purchase Structure
  property_count: 8
  slug: google-play-developer-voided-purchase-structure
- name: Google Play Developer Voided Purchases List Response Structure
  property_count: 1
  slug: google-play-developer-voided-purchases-list-response-structure
jsonld:
- class_count: 0
  name: Android Context
  property_count: 19
  slug: android-context
- class_count: 0
  name: Google Play Developer Context
  property_count: 0
  slug: google-play-developer-context
layout: provider
modified: '2026-06-20'
name: Android
nav: Providers
network: true
overview: 'Android publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Orders API, Purchases API, Reviews API, and 21 more. Tagged areas include Artificial Intelligence, Android, Automotive, Google, and Machine Learning.


  The Android catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Android''s developer surface includes documentation, authentication, sandbox, changelog, CLI, developer portal, engineering blog, and 57 more developer resources.'
plans:
- name: Android Plans Pricing
  plan_count: 4
  slug: android-plans-pricing
- name: Android Price Estimates
  plan_count: 0
  slug: android-price-estimates
random_paper: 17
rate_limits:
- limit_count: 10
  name: Android Rate Limits
  slug: android-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Android — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: android-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Android API Rules
  rule_count: 72
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 4
  slug: android-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Android API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: android-spectral-rules
scopes:
- name: Android Scopes
  scope_count: 1
  slug: android-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 65.2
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
    base: 62.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.15
  coverage:
    artifact_dirs: 45
    catalog_earned: 72.4
    catalog_earned_first_party: 12.0
    catalog_gap: 42.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 75.1
    developer_ergonomics: 74.9
    discoverability: 58.9
    operational_transparency: 57.1
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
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
screenshot: https://apis.io/screenshots/android/android-2026-06-20T171952.png
security:
- kind: authentication
  name: Android Authentication
  slug: android-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Android Domain Security
  slug: android-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Android Vulnerability Disclosure
  slug: android-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 18
skills:
- name: adaptive
  slug: adaptive
- name: agp-9-upgrade
  slug: agp-9-upgrade
- name: android-cli
  slug: android-cli
- name: appfunctions
  slug: appfunctions
- name: camera1-to-camerax
  slug: camera1-to-camerax
- name: display-glasses-with-jetpack-compose-glimmer
  slug: display-glasses-with-jetpack-compose-glimmer
- name: edge-to-edge
  slug: edge-to-edge
- name: engage-sdk-integration
  slug: engage-sdk-integration
- name: jetpack-compose-m3
  slug: jetpack-compose-m3
- name: migrate-xml-views-to-jetpack-compose
  slug: migrate-xml-views-to-jetpack-compose
- name: navigation-3
  slug: navigation-3
- name: perfetto-sql
  slug: perfetto-sql
- name: perfetto-trace-analysis
  slug: perfetto-trace-analysis
- name: play-billing-library-version-upgrade
  slug: play-billing-library-version-upgrade
- name: r8-analyzer
  slug: r8-analyzer
- name: styles
  slug: styles
- name: testing-setup
  slug: testing-setup
- name: verified-email
  slug: verified-email
slug: android
tags:
- Artificial Intelligence
- Android
- Automotive
- Google
- Machine Learning
- Mobile Development
- SDK
- TV
- Wearables
use_cases:
- description: Build native Android applications for phones and tablets using Kotlin, Jetpack, and Material Design.
  name: Mobile App Development
- description: Create watch face designs and health-focused apps for Wear OS smartwatches and fitness devices.
  name: Wearable Apps
- description: Build media, messaging, and navigation apps for Android Auto and Android Automotive OS.
  name: In-Vehicle Experiences
- description: Develop media streaming and entertainment apps optimized for the large-screen TV experience.
  name: TV Entertainment
- description: Implement subscriptions, in-app purchases, and advertising revenue using Google Play Billing and AdMob.
  name: In-App Monetization
website: https://www.android.com/
---
