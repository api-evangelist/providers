---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 123
  human_in_the_loop: 1
  name: Google Firebase Agentic Access
  operation_count: 202
  slug: google-firebase-agentic-access
  summary_line: 202 operations · 123 acting · 1 human-in-the-loop
api_count: 17
apis:
- description: The Firebase Authentication REST API enables developers to manage user authentication using email/password, phone, and federated identity providers such as Google, Facebook, and Apple. The API support
  name: Firebase Authentication REST API
  slug: firebase-authentication-rest-api
- description: 'The Firebase Hosting REST API allows developers to programmatically manage web hosting deployments on Firebase. It supports creating new releases, managing site versions, uploading files, configuring '
  name: Firebase Hosting REST API
  slug: firebase-hosting-rest-api
- description: The Firebase Remote Config API enables developers to change the behavior and appearance of their apps without requiring users to download an update. The API allows publishing new Remote Config templat
  name: Firebase Remote Config API
  slug: firebase-remote-config-api
- baseURL: https://firebase.googleapis.com
  baseurl_source: declared
  description: The AvailableProjects API from Google Firebase — 1 operation(s) for availableprojects.
  name: Google Firebase Available Projects API
  phrasing_intents:
  - id: firebase.availableProjects.list
    intent: List projects eligible for Firebase
    question: Which Google Cloud projects can I add Firebase resources to?
  phrasing_ops: 1
  slug: google-firebase-availableprojects-api
- baseURL: https://firebaseappcheck.googleapis.com
  baseurl_source: declared
  description: The Jwks API from Google Firebase — 1 operation(s) for jwks.
  name: Google Firebase Jwks API
  phrasing_intents:
  - id: firebaseappcheck.jwks.get
    intent: Get the public keys for App Check tokens
    question: Where do I get the public keys to verify App Check tokens?
  phrasing_ops: 1
  slug: google-firebase-jwks-api
- baseURL: https://firebaseappdistribution.googleapis.com
  baseurl_source: declared
  description: The Media API from Google Firebase — 1 operation(s) for media.
  name: Google Firebase Media API
  phrasing_intents:
  - id: firebaseappdistribution.media.upload
    intent: Upload an app binary for distribution
    question: How do I upload a new app binary to Firebase App Distribution?
  phrasing_ops: 1
  slug: google-firebase-media-api
- baseURL: https://firebaseappcheck.googleapis.com
  baseurl_source: declared
  description: The OauthClients API from Google Firebase — 4 operation(s) for oauthclients.
  name: Google Firebase OAUTH Clients API
  phrasing_intents:
  - id: firebaseappcheck.oauthClients.generateAppAttestChallenge
    intent: Generate an App Attest challenge
    question: How do I get a one-time challenge for an App Attest attestation?
  - id: firebaseappcheck.oauthClients.exchangeAppAttestAssertion
    intent: Exchange an App Attest assertion for a token
    question: How does a client exchange an App Attest assertion for an AppCheckToken?
  - id: firebaseappcheck.oauthClients.exchangeDebugToken
    intent: Exchange a debug token for a token
    question: How do I validate a debug token secret to get an AppCheckToken?
  - id: firebaseappcheck.oauthClients.exchangeAppAttestAttestation
    intent: Exchange an App Attest attestation for a token
    question: How does a client exchange an App Attest attestation for an AppCheckToken?
  phrasing_ops: 4
  slug: google-firebase-oauthclients-api
- baseURL: https://firebase.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Firebase — 4 operation(s) for operations.
  name: Google Firebase Operations API
  phrasing_intents:
  - id: firebase.operations.get
    intent: Get a long-running operation
    question: How do I check the result of a long-running Firebase operation?
  - id: firebasehosting.operations.cancel
    intent: Cancel a long-running Hosting operation
    question: Can I cancel a long-running Firebase Hosting operation?
  - id: firebasehosting.operations.list
    intent: List long-running operations
    question: Which long-running operations have I started?
  - id: firebasehosting.operations.delete
    intent: Delete a long-running operation
    question: Can I delete a long-running operation I'm no longer interested in?
  phrasing_ops: 4
  slug: google-firebase-operations-api
- baseURL: https://fcm.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Firebase — 128 operation(s) for projects.
  name: Google Firebase Projects API
  slug: google-firebase-projects-api
artifact_total: 97
collections:
- collection_type: postman
  name: Google Firebase Firebase Cloud Messaging API (FCM) Data API
  slug: postman-google-firebase-data-api
- collection_type: postman
  name: Google Firebase Firebase Cloud Messaging API (FCM) Data Messages API
  slug: postman-google-firebase-messages-api
- collection_type: open
  name: Google Firebase Firebase Cloud Messaging API (FCM)
  slug: open-firebase-cloud-messaging
- collection_type: open
  name: Google Firebase Firebase Realtime Database API
  slug: open-firebase-realtime-database
- collection_type: open
  name: Google Firebase Firebase Cloud Messaging API (FCM) Data API
  slug: open-google-firebase-data-api
- collection_type: open
  name: Google Firebase Firebase Cloud Messaging API (FCM) Data Messages API
  slug: open-google-firebase-messages-api
common:
- group: design
  href: https://artifacts.apis.io/google-firebase/rules/google-firebase-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-firebase-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/rules/google-firebase-rules.yml
  title: ''
  type: Spectral
  url: rules/google-firebase-rules.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/rules/google-firebase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-firebase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/vocabulary/google-firebase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-firebase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/data-model/google-firebase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-firebase-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-firebase/cli/google-firebase-cli.yml
  title: ''
  type: CLI
  url: cli/google-firebase-cli.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/conventions/google-firebase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-firebase-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/conventions/google-firebase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-firebase-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://firebase.google.com/support/releases
- group: design
  href: https://artifacts.apis.io/google-firebase/lifecycle/google-firebase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-firebase-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/errors/google-firebase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-firebase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-firebase/conformance/google-firebase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-firebase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-firebase/llms/google-firebase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-firebase-llms.txt
- group: build
  href: https://artifacts.apis.io/google-firebase/mcp/google-firebase-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-firebase-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-firebase/mcp/google-firebase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-firebase-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-firebase/well-known/google-firebase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-firebase-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-firebase/hosts/google-firebase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-firebase-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-firebase/packages/google-firebase-packages.yml
  title: ''
  type: Packages
  url: packages/google-firebase-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S524009570:1794455796247261
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: other
  href: https://artifacts.apis.io/google-firebase/capabilities/google-firebase-capability-edges.yml
  title: Google Firebase Business Capability Map
  type: CapabilityMap
  url: capabilities/google-firebase-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-firebase/plans/google-firebase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-firebase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-firebase/rate-limits/google-firebase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-firebase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-firebase/finops/google-firebase-finops.yml
  title: ''
  type: FinOps
  url: finops/google-firebase-finops.yml
- group: company
  title: ''
  type: Website
  url: https://firebase.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-firebase/overview
- group: agent
  href: https://artifacts.apis.io/google-firebase/agentic-access/google-firebase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-firebase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-firebase/security/google-firebase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-firebase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-firebase/security/google-firebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-firebase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-firebase/authentication/google-firebase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-firebase-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-firebase/scopes/google-firebase-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-firebase-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firebase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/firebase
- group: start
  title: ''
  type: GettingStarted
  url: https://firebase.google.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://firebase.google.com/pricing
- group: auth
  title: ''
  type: Authentication
  url: https://firebase.google.com/docs/admin/setup
- group: start
  title: ''
  type: Console
  url: https://console.firebase.google.com
- group: build
  title: ''
  type: SDKs
  url: https://firebase.google.com/docs/libraries
- group: operate
  title: ''
  type: Support
  url: https://firebase.google.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firebase.google.com
- group: design
  href: https://artifacts.apis.io/google-firebase/json-ld/google-firebase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-firebase-context.jsonld
- group: docs
  title: ''
  type: APIReference
  url: https://firebase.google.com/docs/reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firebase.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firebase.google.com/support/privacy
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://firebase.google.com/support/releases
- group: build
  title: ''
  type: Integrations
  url: https://firebase.google.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://firebase.blog/rss.xml
created: '2026-03-13'
description: Google Firebase is a comprehensive app development platform that provides backend services, SDKs, and APIs for building and scaling mobile and web applications, including authentication, real-time databases, cloud messaging, hosting, and analytics.
finops:
- has_sources: true
  method: derived
  name: Google Firebase Finops
  primary_unit: ''
  service_category: ''
  slug: google-firebase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-firebase.png
json_schemas:
- name: AdminSdkConfig
  property_count: 4
  slug: google-firebase-admin-sdk-config
- name: AndroidApp
  property_count: 11
  slug: google-firebase-android-app
- name: AndroidConfig
  property_count: 4
  slug: google-firebase-androidconfig
- name: ApnsConfig
  property_count: 2
  slug: google-firebase-apnsconfig
- name: Backend
  property_count: 19
  slug: google-firebase-backend
- name: Bucket
  property_count: 1
  slug: google-firebase-bucket
- name: Build
  property_count: 17
  slug: google-firebase-build
- name: CancelOperationRequest
  property_count: 0
  slug: google-firebase-cancel-operation-request
- name: Connector
  property_count: 11
  slug: google-firebase-connector
- name: DatabaseInstance
  property_count: 5
  slug: google-firebase-database-instance
- name: Firebase Realtime Database Node
  property_count: 4
  slug: google-firebase-database-node
- name: DatabaseNode
  property_count: 0
  slug: google-firebase-databasenode
- name: DefaultBucket
  property_count: 4
  slug: google-firebase-default-bucket
- name: DisableDatabaseInstanceRequest
  property_count: 0
  slug: google-firebase-disable-database-instance-request
- name: Domain
  property_count: 14
  slug: google-firebase-domain
- name: Empty
  property_count: 0
  slug: google-firebase-empty
- name: Firebase Cloud Messaging Message
  property_count: 2
  slug: google-firebase-fcm-message
- name: FirebaseProject
  property_count: 8
  slug: google-firebase-firebase-project
- name: GetReleaseExecutableResponse
  property_count: 6
  slug: google-firebase-get-release-executable-response
- name: GoogleFirebaseAppcheckV1AppCheckToken
  property_count: 2
  slug: google-firebase-google-firebase-appcheck-v1-app-check-token
- name: GoogleFirebaseAppcheckV1DeviceCheckConfig
  property_count: 5
  slug: google-firebase-google-firebase-appcheck-v1-device-check-config
- name: GoogleFirebaseAppcheckV1ExchangeAppAttestAssertionRequest
  property_count: 4
  slug: google-firebase-google-firebase-appcheck-v1-exchange-app-attest-assertion-request
- name: GoogleFirebaseAppcheckV1ExchangeAppAttestAttestationRequest
  property_count: 4
  slug: google-firebase-google-firebase-appcheck-v1-exchange-app-attest-attestation-request
- name: GoogleFirebaseAppcheckV1ExchangeAppAttestAttestationResponse
  property_count: 2
  slug: google-firebase-google-firebase-appcheck-v1-exchange-app-attest-attestation-response
- name: GoogleFirebaseAppcheckV1ExchangeCustomTokenRequest
  property_count: 3
  slug: google-firebase-google-firebase-appcheck-v1-exchange-custom-token-request
- name: GoogleFirebaseAppcheckV1ExchangeDebugTokenRequest
  property_count: 2
  slug: google-firebase-google-firebase-appcheck-v1-exchange-debug-token-request
- name: GoogleFirebaseAppcheckV1GenerateAppAttestChallengeResponse
  property_count: 2
  slug: google-firebase-google-firebase-appcheck-v1-generate-app-attest-challenge-response
- name: GoogleFirebaseAppcheckV1PlayIntegrityConfig
  property_count: 5
  slug: google-firebase-google-firebase-appcheck-v1-play-integrity-config
- name: GoogleFirebaseAppcheckV1PublicJwkSet
  property_count: 1
  slug: google-firebase-google-firebase-appcheck-v1-public-jwk-set
- name: GoogleFirebaseAppcheckV1RecaptchaEnterpriseConfig
  property_count: 4
  slug: google-firebase-google-firebase-appcheck-v1-recaptcha-enterprise-config
- name: GoogleFirebaseAppcheckV1ResourcePolicy
  property_count: 5
  slug: google-firebase-google-firebase-appcheck-v1-resource-policy
- name: GoogleFirebaseAppcheckV1Service
  property_count: 5
  slug: google-firebase-google-firebase-appcheck-v1-service
- name: GoogleFirebaseAppdistroV1AabInfo
  property_count: 3
  slug: google-firebase-google-firebase-appdistro-v1-aab-info
- name: GoogleFirebaseAppdistroV1FeedbackReport
  property_count: 6
  slug: google-firebase-google-firebase-appdistro-v1-feedback-report
- name: GoogleFirebaseAppdistroV1Group
  property_count: 5
  slug: google-firebase-google-firebase-appdistro-v1-group
- name: GoogleFirebaseAppdistroV1Release
  property_count: 17
  slug: google-firebase-google-firebase-appdistro-v1-release
- name: GoogleFirebaseAppdistroV1Tester
  property_count: 4
  slug: google-firebase-google-firebase-appdistro-v1-tester
- name: GoogleFirebaseAppdistroV1UploadReleaseRequest
  property_count: 1
  slug: google-firebase-google-firebase-appdistro-v1-upload-release-request
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-firebase-google-longrunning-operation
- name: HttpBody
  property_count: 3
  slug: google-firebase-http-body
- name: IosApp
  property_count: 11
  slug: google-firebase-ios-app
- name: ListAvailableProjectsResponse
  property_count: 2
  slug: google-firebase-list-available-projects-response
- name: ListBucketsResponse
  property_count: 2
  slug: google-firebase-list-buckets-response
- name: ListDatabaseInstancesResponse
  property_count: 2
  slug: google-firebase-list-database-instances-response
- name: ListOperationsResponse
  property_count: 3
  slug: google-firebase-list-operations-response
- name: ListReleasesResponse
  property_count: 2
  slug: google-firebase-list-releases-response
- name: ListTopicSubscriptionsResponse
  property_count: 2
  slug: google-firebase-list-topic-subscriptions-response
- name: Message
  property_count: 9
  slug: google-firebase-message
- name: MigrateSchemaRequest
  property_count: 3
  slug: google-firebase-migrate-schema-request
- name: Notification
  property_count: 3
  slug: google-firebase-notification
- name: Operation
  property_count: 5
  slug: google-firebase-operation
- name: ReenableDatabaseInstanceRequest
  property_count: 0
  slug: google-firebase-reenable-database-instance-request
- name: Release
  property_count: 4
  slug: google-firebase-release
- name: RemoveFirebaseRequest
  property_count: 0
  slug: google-firebase-remove-firebase-request
- name: Rollout
  property_count: 13
  slug: google-firebase-rollout
- name: Ruleset
  property_count: 5
  slug: google-firebase-ruleset
- name: Schema
  property_count: 11
  slug: google-firebase-schema
- name: SendMessageRequest
  property_count: 2
  slug: google-firebase-send-message-request
- name: SendMessageRequest
  property_count: 2
  slug: google-firebase-sendmessagerequest
- name: Service
  property_count: 14
  slug: google-firebase-service
- name: TestRulesetRequest
  property_count: 2
  slug: google-firebase-test-ruleset-request
- name: TestRulesetResponse
  property_count: 2
  slug: google-firebase-test-ruleset-response
- name: TopicSubscription
  property_count: 3
  slug: google-firebase-topic-subscription
- name: Traffic
  property_count: 11
  slug: google-firebase-traffic
- name: UndeleteDatabaseInstanceRequest
  property_count: 0
  slug: google-firebase-undelete-database-instance-request
- name: WebAppConfig
  property_count: 13
  slug: google-firebase-web-app-config
- name: WebApp
  property_count: 10
  slug: google-firebase-web-app
- name: WebpushConfig
  property_count: 2
  slug: google-firebase-webpushconfig
json_structures:
- name: Google Firebase Structure
  property_count: 0
  slug: google-firebase-structure
jsonld:
- class_count: 0
  name: Google Firebase Context
  property_count: 5
  slug: google-firebase-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 77 tools listed.
  name: Firebase MCP server
  slug: firebase-mcp-server
modified: '2026-11-11'
name: Google Firebase
nav: Providers
network: true
overview: 'Google Firebase publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Available Projects API, Jwks API, Media API, and 6 more. Tagged areas include Analytics, Authentication, Backend-as-a-Service, Cloud Messaging, and Google Cloud.


  The Google Firebase catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Google Firebase''s developer surface includes CLI, documentation, authentication, getting-started guide, pricing, developer console, support, and 41 more developer resources.'
plans:
- name: Google Firebase Plans Pricing
  plan_count: 2
  slug: google-firebase-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 11
  name: Google Firebase Rate Limits
  slug: google-firebase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Firebase — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: google-firebase-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Firebase API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 7
  slug: google-firebase-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Google Firebase API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 7
  slug: google-firebase-spectral-rules
scopes:
- name: Google Firebase Scopes
  scope_count: 1
  slug: google-firebase-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.85
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 67.0
    discoverability: 76.7
    operational_transparency: 57.1
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/google-firebase/google-firebase-2026-06-20T182200.png
security:
- kind: authentication
  name: Google Firebase Authentication
  slug: google-firebase-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Firebase Domain Security
  slug: google-firebase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Firebase Vulnerability Disclosure
  slug: google-firebase-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-firebase
tags:
- Analytics
- Authentication
- Backend-as-a-Service
- Cloud Messaging
- Google Cloud
- Hosting
- Mobile
- Real-Time Database
- Identity Federation
website: https://firebase.google.com/
---
