---
access_model:
  confidence: high
  label: Paid · Contract required for organisational access; free self-serve for your own meter data via Bright
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://data.glowforindustry.com/
  - https://docs.glowmarkt.com/GlowmarktAPIDataRetrievalDocumentationIndividualUserForBright.pdf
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
    operation_distinctiveness: mostly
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 4
  name: Hildebrand Agentic Access
  operation_count: 106
  slug: hildebrand-agentic-access
  summary_line: 106 operations · 45 acting · 4 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The Account API from Hildebrand — 8 operation(s) for account.
  name: Hildebrand Account API
  phrasing_intents:
  - id: getAccounts
    intent: List all accounts in an application
    question: Which accounts belong to my Glow application?
  - id: addAccount
    intent: Add a directory account to a user
    question: How do I register a user who signed up through the Glow ecosystem?
  - id: getAccountbyId
    intent: Get one application account
    question: What are the details of a specific user account?
  - id: updateAccount
    intent: Update an account's metadata
    question: Can I change a user's name through the API?
  - id: deleteAccount
    intent: Delete a user account
    question: How do I remove a user account from the application?
  - id: getAccountStatusbyId
    intent: Get a user account's status
    question: Is a particular user account active?
  - id: getAccountStatusbyUserToken
    intent: Check my own account status
    question: How can I verify my account status with my JWT token?
  - id: userChangeEmail
    intent: Change my email
    question: How do I update the email on my Glow account?
  phrasing_ops: 12
  slug: hildebrand-account-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The Account Profile API from Hildebrand — 2 operation(s) for account profile.
  name: Hildebrand Account Profile API
  phrasing_intents:
  - id: getAccountProfile
    intent: List an account's saved profiles
    question: Which profile names has my account saved?
  - id: addAccountProfile
    intent: Create an account profile
    question: How do I save a new profile on my account?
  - id: getAccountProfilebyProfileName
    intent: Get one account profile
    question: What dashboard information is saved under a particular profile name?
  phrasing_ops: 3
  slug: hildebrand-account-profile-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The Account Session API from Hildebrand — 1 operation(s) for account session.
  name: Hildebrand Account Session API
  phrasing_intents:
  - id: getAccountSession
    intent: Get the current account session
    question: What session is my account currently in?
  - id: updateAccountSession
    intent: Update an account session
    question: How do I update the session values of my account?
  phrasing_ops: 2
  slug: hildebrand-account-session-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: An application can send an alert to a customer across multiple channels (email, push, inbox) which will convey some type of specific message (defined by the alert type).
  name: Hildebrand Alert API
  phrasing_intents:
  - id: sendAlert
    intent: Send an alert to a user
    question: How do I send an alert to a user through the notification system?
  - id: findAlertById
    intent: Get an alert by ID
    question: How do I look up one alert by its ID?
  - id: findAlertsOfUser
    intent: List alerts sent to a user
    question: Which alerts has the notification system sent to a particular user?
  phrasing_ops: 3
  slug: hildebrand-alert-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The definition of an alert, what functionality the alert represents. It is an identifier which amongst other elements will point us to the correct template. An alert type belongs to an application.
  name: Hildebrand Alerttype API
  phrasing_intents:
  - id: getAlertTypes
    intent: List alert types
    question: What alert types has my application created?
  - id: addAlertType
    intent: Create an alert type
    question: How do I add a new alert type to my application?
  - id: getAlertTypebyId
    intent: Get an alert type
    question: How do I look up one alert type by its ID?
  - id: updateAlertType
    intent: Rename an alert type
    question: Can I rename an alert type that already exists?
  phrasing_ops: 4
  slug: hildebrand-alerttype-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The Auth API from Hildebrand — 5 operation(s) for auth.
  name: Hildebrand Auth API
  phrasing_intents:
  - id: tokencheck
    intent: Check whether a user token is valid
    question: Is my current user token still valid?
  - id: usernamelogin
    intent: Log in with a username and password
    question: How do I authenticate a user with a username and password?
  - id: getTokenOfUser
    intent: List a user's active tokens
    question: Which JWT and OAuth tokens are still valid for my account?
  - id: deleteTokenById
    intent: Revoke a token by its ID
    question: How do I revoke a single token I no longer trust?
  - id: newToken
    intent: Generate a new token for an account
    question: How do I get a fresh token for my account?
  - id: deleteToken
    intent: Revoke the token I'm calling with
    question: How do I revoke the token I'm currently using?
  phrasing_ops: 6
  slug: hildebrand-auth-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The Device API from Hildebrand — 5 operation(s) for device.
  name: Hildebrand Device API
  phrasing_intents:
  - id: device.findAll
    intent: List my devices
    question: Which devices are registered to my account?
  - id: device.addDevice
    intent: Add a new device
    question: How do I register a new device with my account?
  - id: device.findById
    intent: Find a device by ID
    question: What are the details of a specific device?
  - id: device.findByResourceId
    intent: Find the device that sources a resource
    question: Which device is providing a particular resource?
  - id: device.getStatusbyDeviceId
    intent: Check a device's status
    question: Is a specific device sending packets to the cloud?
  - id: device.getStatusbyHardwareId
    intent: Check a device's status
    question: Is my gateway device still sending packets?
  phrasing_ops: 6
  slug: hildebrand-device-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The Device Meter Point DCC inventory API from Hildebrand — 3 operation(s) for device meter point dcc inventory.
  name: Hildebrand Device Meter Point DCC inventory API
  phrasing_intents:
  - id: device.getMeterPointInventory
    intent: Get the DCC inventory of a meter point
    question: What DCC devices are installed at a meter point?
  - id: device.getMeterPointInventoryByEUI
    intent: Get the meter point from a smart meter's EUI
    question: Which meter point is a given smart meter EUI attached to?
  - id: device.getMeterPointResources
    intent: List resources attached to a meter point
    question: What resources are associated with a meter point?
  phrasing_ops: 3
  slug: hildebrand-device-meter-point-dcc-inventory-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The DeviceType API from Hildebrand — 2 operation(s) for devicetype.
  name: Hildebrand Device Type API
  phrasing_intents:
  - id: deviceType.addDeviceType
    intent: Add a device type
    question: How do I register a new device type for my devices?
  - id: deviceType.findAll
    intent: List device types
    question: What device types are available to register devices against?
  - id: deviceType.findById
    intent: Get a device type
    question: What protocol does a specific device type use?
  phrasing_ops: 3
  slug: hildebrand-devicetype-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The discover API from Hildebrand — 1 operation(s) for discover.
  name: Hildebrand Discover API
  phrasing_intents:
  - id: discoverDevicesAssets
    intent: Find a device by hardware ID
    question: How do I look up a device by its MAC address?
  phrasing_ops: 1
  slug: hildebrand-discover-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The Meter Point Consent & Verification API from Hildebrand — 5 operation(s) for meter point consent & verification.
  name: Hildebrand Meter Point Consent & Verification API
  phrasing_intents:
  - id: getUserMeterPointVerificationConsentStatus
    intent: Check consent and verification status
    question: Which of my meter points have consented and been verified?
  - id: renewMeterPointConsentBulk
    intent: Renew consent for several meter points
    question: Can I extend consent for many meter points at once?
  - id: renewMeterPointConsentRevokeBulk
    intent: Revoke consent for several meter points
    question: Can I withdraw consent for several meter points together?
  - id: getMeterPointConsentRenewal
    intent: Check a meter point's consent renewal
    question: When does a specific meter point's consent expire?
  - id: renewMeterPointConsent
    intent: Renew consent for one meter point
    question: How do I extend consent for a single meter point?
  - id: getMeterPointConsentRevocation
    intent: Check a meter point's consent revocation
    question: Has consent been withdrawn for a specific meter point?
  - id: revokeMeterPointConsent
    intent: Revoke consent for one meter point
    question: How do I stop data access for one meter point?
  phrasing_ops: 7
  slug: hildebrand-meter-point-consent-verification-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: When an application triggeers an alert, for each channel of communication a notification is created. This enables the system to monitor seperately whant happens in each channel.
  name: Hildebrand Notification API
  phrasing_intents:
  - id: findNotificationById
    intent: Get a notification
    question: How do I look up a single notification by its ID?
  - id: getNotificationLogs
    intent: Get a notification's log
    question: Where can I see the log of a notification?
  phrasing_ops: 2
  slug: hildebrand-notification-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: A Resource is a representation of data collected from a physical device, like sensor readings, or changes in an actuating device state etc.
  name: Hildebrand Resource API
  phrasing_intents:
  - id: resource.addResource
    intent: Add a new resource
    question: How do I register a new resource type with a name and description?
  - id: resource.findAll
    intent: List all resources
    question: Which resources do I have access to?
  - id: resource.findById
    intent: Get a resource by ID
    question: What are the details of one resource?
  - id: resource.getReading
    intent: Get aggregated readings for a resource
    question: How do I get daily or hourly readings for a device?
  - id: resource.getCurrentReading
    intent: Get the latest reading of a resource
    question: What is the most recent reading of a device?
  - id: resource.getFirstTime
    intent: Get the first reading time of a resource
    question: When was the first reading recorded for a device?
  - id: resource.getLastTime
    intent: Get the latest reading time of a resource
    question: When was the most recent reading taken?
  - id: resource.getMeterRead
    intent: Get a meter's cumulative value
    question: How do I read the total energy a smart meter has reported?
  phrasing_ops: 15
  slug: hildebrand-resource-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: A Resource Type defines the storage structure of the resources supported by the Glow Platform.
  name: Hildebrand Resource Type API
  phrasing_intents:
  - id: resourcetype.addResourceType
    intent: Create a resource type
    question: How do I define a new resource type for sensor readings?
  - id: resourcetype.findAll
    intent: List resource types
    question: What resource types are defined in the Glow Platform?
  - id: resourcetype.findById
    intent: Get a resource type
    question: What classifier and storage does a given resource type use?
  - id: resourcetype.findResourceByType
    intent: List a user's resources of a type
    question: Which resources of a given type does the signed-in user own?
  - id: resourcetype.findAppResourceByType
    intent: List app-accessible resources of a type
    question: Which resources of a given type can my app access?
  phrasing_ops: 5
  slug: hildebrand-resource-type-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The template of the message that is being sent; it can be passed through as HTML or JSON. Each template has an alert type, is specific to a single channel of communication and a culrture code.
  name: Hildebrand Template API
  phrasing_intents:
  - id: getTemplates
    intent: List notification templates
    question: What email and push templates does my application have?
  - id: addTemplate
    intent: Create a notification template
    question: How do I add a new email or push template for an alert type?
  - id: getTemplatebyId
    intent: Get a notification template
    question: What are the details of one template?
  - id: updateTemplate
    intent: Rename a notification template
    question: How do I rename an existing template?
  - id: getTemplatebyCharacteristics
    intent: Find a template by alert type, channel and culture
    question: Which template is used for a given alert type, channel and language?
  - id: addTemplatebyCode
    intent: Create a notification template for a channel and language
    question: How do I create a new notification template for a specific alert type, channel and language?
  phrasing_ops: 6
  slug: hildebrand-template-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The User API from Hildebrand — 6 operation(s) for user.
  name: Hildebrand User API
  phrasing_intents:
  - id: addUser
    intent: Register a user with a username and password
    question: How do I register a new user with a username and password?
  - id: getUserbyUsername
    intent: Find a user by username
    question: How do I look up a user's account from their username?
  - id: createUser
    intent: Create a user in a directory
    question: How do I create a user account in a directory without verifying them?
  - id: getUserbyId
    intent: Get a user by ID
    question: How do I fetch a user's account from their user ID?
  - id: deleteUserbyId
    intent: Delete a user
    question: How do I delete a user account?
  - id: generateUserVerificationToken
    intent: Send a user a registration verification token
    question: How do I send a user a 4-digit registration verification token by email?
  - id: verifyUser
    intent: Verify a user's registration token
    question: How do I verify a user's registration token?
  - id: generateUserPasswordResetToken
    intent: Send a user a password reset token
    question: How do I send a user a 4-digit password reset token by email?
  phrasing_ops: 10
  slug: hildebrand-user-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: A Virtual Entity is an instance of the Virtual Entity Type and is tied to an owner as well as an applicationId. In order to create a Virtual Entity a user must have all the required resources.
  name: Hildebrand Virtual Entity API
  phrasing_intents:
  - id: virtualentity.addVirtualEntity
    intent: Create a virtual entity
    question: How do I create a virtual entity for a smart meter?
  - id: virtualentity.findAll
    intent: List virtual entities
    question: Which virtual entities exist in my Glow application?
  - id: virtualentity.findById
    intent: Get a virtual entity
    question: What are the details of one virtual entity?
  - id: virtualentity.updateVirtualEntity
    intent: Update a virtual entity
    question: Can I rename a virtual entity?
  - id: virtualentity.deactivateVirtualEntity
    intent: Delete a virtual entity
    question: How do I delete a virtual entity?
  - id: virtualentity.findResourcesbyVeId
    intent: List a virtual entity's resources
    question: What resources belong to a virtual entity?
  phrasing_ops: 6
  slug: hildebrand-virtual-entity-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: A Virtual Entity's metadata can be used to save information that will facilitate the virtual representation of the entity. This is typically attribute data that does not change in time.
  name: Hildebrand Virtual Entity's Metadata API
  phrasing_intents:
  - id: virtualentity.getAttributes
    intent: Get a virtual entity's metadata
    question: What metadata is stored on a virtual entity?
  - id: virtualentity.add-updateAttributes
    intent: Add or update a virtual entity's metadata
    question: How do I update the metadata of a virtual entity?
  - id: virtualentity.deleteAttributes
    intent: Delete metadata from a virtual entity
    question: How do I remove specific metadata from a virtual entity?
  phrasing_ops: 3
  slug: hildebrand-virtual-entity-s-metadata-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: APIs that return an overview of the Virtual Entities an application has (administrative API).
  name: Hildebrand Virtual Entity Statistics API
  phrasing_intents:
  - id: stats.getApplicationVeStats
    intent: Get virtual entity statistics per application
    question: How many virtual entities exist across my applications?
  phrasing_ops: 1
  slug: hildebrand-virtual-entity-statistics-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: Entity that belongs and is managed by an application and contains the definition and combination of the Resource Types that are required to create a Virtual Entity.
  name: Hildebrand Virtual Entity Type API
  phrasing_intents:
  - id: veType.addVeType
    intent: Create a virtual entity type
    question: How do I define a new type of virtual entity?
  - id: veType.findAll
    intent: List virtual entity types
    question: What virtual entity types exist in the Glow Platform?
  - id: veType.findById
    intent: Get a virtual entity type
    question: What are the details of one virtual entity type?
  - id: veType.updateVeType
    intent: Update a virtual entity type
    question: Can I rename an existing virtual entity type?
  - id: veType.findResourcesOfVeType
    intent: List resources usable by an entity type
    question: Which resources can be used to create a virtual entity of a given type?
  phrasing_ops: 5
  slug: hildebrand-virtual-entity-type-api
- baseURL: https://api.glowmarkt.com/api/v0-1
  baseurl_source: declared
  description: The OAuth API from Hildebrand — 2 operation(s) for oauth.
  name: Hildebrand O Auth API
  phrasing_intents:
  - id: validateOAuthAccessToken
    intent: Check an OAuth access token
    question: Is my OAuth access token still valid?
  - id: generateOAuthorizationCode
    intent: Authenticate a user and get an authorization code
    question: How do I sign a user in and get an authorization code?
  - id: exchangeAuthorizationCodeWithAccess
    intent: Exchange an authorization code for an access token
    question: How do I exchange an OAuth authorization code for an access token?
  phrasing_ops: 3
  slug: hildebrand-oauth-api
artifact_total: 38
asyncapis:
- description: ''
  name: Hildebrand Event Surface
  slug: hildebrand-event-surface
collections:
- collection_type: open
  name: Device Management System
  slug: open-hildebrand-glowmarkt-device-management-system-swagger
- collection_type: open
  name: Notification System
  slug: open-hildebrand-glowmarkt-notification-system-swagger
- collection_type: open
  name: Resource System
  slug: open-hildebrand-glowmarkt-resource-system-swagger
- collection_type: open
  name: Glowmarkt User System
  slug: open-hildebrand-glowmarkt-user-system-swagger
- collection_type: open
  name: Virtual Entity System
  slug: open-hildebrand-glowmarkt-virtual-entity-system-swagger
common:
- group: other
  href: https://artifacts.apis.io/hildebrand/capabilities/hildebrand-capability-edges.yml
  title: Hildebrand Business Capability Map
  type: CapabilityMap
  url: capabilities/hildebrand-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hildebrand/overlays/hildebrand-glowmarkt-user-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hildebrand-glowmarkt-user-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hildebrand/overlays/hildebrand-glowmarkt-resource-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hildebrand-glowmarkt-resource-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hildebrand/overlays/hildebrand-glowmarkt-virtual-entity-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hildebrand-glowmarkt-virtual-entity-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hildebrand/overlays/hildebrand-glowmarkt-device-management-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hildebrand-glowmarkt-device-management-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hildebrand/overlays/hildebrand-glowmarkt-notification-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hildebrand-glowmarkt-notification-system-overlay.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.glowmarkt.com/GlowmarktAPIDataRetrievalDocumentationIndividualUserForBright.pdf
- group: company
  title: ''
  type: Blog
  url: https://data.glowforindustry.com/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HildebrandTechnology
- group: auth
  title: ''
  type: Compliance
  url: https://www.hildebrand.co.uk/about
- group: design
  href: https://artifacts.apis.io/hildebrand/conformance/hildebrand-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hildebrand-conformance.yml
- group: design
  href: https://artifacts.apis.io/hildebrand/conventions/hildebrand-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hildebrand-conventions.yml
- group: design
  href: https://artifacts.apis.io/hildebrand/errors/hildebrand-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hildebrand-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hildebrand/lifecycle/hildebrand-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hildebrand-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hildebrand/data-model/hildebrand-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hildebrand-data-model.yml
- group: build
  href: https://artifacts.apis.io/hildebrand/packages/hildebrand-packages.yml
  title: ''
  type: Packages
  url: packages/hildebrand-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hildebrand/plans/hildebrand-plans.yml
  title: ''
  type: Plans
  url: plans/hildebrand-plans.yml
- group: agent
  href: https://artifacts.apis.io/hildebrand/mcp/hildebrand-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hildebrand-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hildebrand/llms/hildebrand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hildebrand-llms.txt
- group: agent
  href: https://artifacts.apis.io/hildebrand/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hildebrand/asyncapi/hildebrand-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/hildebrand-event-surface.yml
- group: agent
  href: https://artifacts.apis.io/hildebrand/agentic-access/hildebrand-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hildebrand-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hildebrand/security/hildebrand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hildebrand-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hildebrand/authentication/hildebrand-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hildebrand-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hildebrand.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://api.glowmarkt.com/api-docs/v0-1/resourcesys/
- group: docs
  title: ''
  type: APIReference
  url: https://api.glowmarkt.com/api-docs/v0-1/usersys/usertypes/
- group: start
  title: ''
  type: SignUp
  url: https://data.glowforindustry.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://data.glowforindustry.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://www.hildebrand.co.uk/contact-us
- group: operate
  title: ''
  type: Forum
  url: https://forum.glowmarkt.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hildebrand/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hildebrand.co.uk/privacy-policy
- group: other
  href: https://artifacts.apis.io/hildebrand/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/hildebrand/privacy/hildebrand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hildebrand-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hildebrand/compliance/hildebrand-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hildebrand-compliance.yml
created: '2026-07-27'
description: 'Hildebrand Technology Limited is a London-based energy data company and, since 2019, the United Kingdom''s first independent DCC Other User with a direct connection to the Smart Data Communications Company network. It sits between Britain''s mandated smart-metering infrastructure and the applications built on top of it: it makes Glow hardware (CADs, in-home displays, sub-meters, temperature sensors), ingests and stores smart-meter reads at scale, and republishes them through the Glowmarkt Platform APIs, the consumer Bright app, and the commercial Glow Data Service. Its API posture is an honest reflection of the British market seam — Britain mandated the metering INFRASTRUCTURE, not a consumer data right, so there is no Consumer Data Right or Green Button obligation on Hildebrand and no standards-conformant data-sharing surface to point at. What exists instead is a proprietary but genuinely well-documented platform: five public Swagger 2.0 definitions are served anonymously
  from api.glowmarkt.com/api-docs, and any individual who installs Bright, creates an account and passes meter-point verification can call the same production API for their own household data with a published applicationId. Third-party organisational access to other people''s data is the closed half — it runs through Glow Data Service on a signed contract from GBP 595/month per MPxN, with consumer verification and consent captured per meter point. Hildebrand publishes no open grid or market data of any kind: every documented endpoint returns HTTP 400 without an applicationId header, so this is a closed-market-data, consent-gated-consumer-data provider.'
finops:
- has_sources: true
  method: derived
  name: Hildebrand Finops
  primary_unit: mpxn
  service_category: ''
  slug: hildebrand-finops
  template: false
image: https://www.hildebrand.co.uk/images/favicon.ico
layout: provider
modified: '2026-07-27'
name: Hildebrand
nav: Providers
network: true
overview: 'Hildebrand publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Account API, Account Profile API, Account Session API, and 18 more. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  The Hildebrand catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hildebrand''s developer surface includes getting-started guide, engineering blog, authentication, documentation, API reference, signup flow, pricing, and 29 more developer resources.'
plans:
- name: Hildebrand Plans
  plan_count: 3
  slug: hildebrand-plans
- name: Hildebrand Price Estimates
  plan_count: 0
  slug: hildebrand-price-estimates
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Hildebrand API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 15
  slug: hildebrand-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 13.2
      score: 16.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.28
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 48.3
    discoverability: 71.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hildebrand/hildebrand-2026-08-07T170207.png
security:
- kind: authentication
  name: Hildebrand Authentication
  slug: hildebrand-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Hildebrand Domain Security
  slug: hildebrand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Inspect a meter point, its DCC inventory and Glow hardware
  slug: hildebrand-inspect-meter-point-and-devices
  url: https://artifacts.apis.io/hildebrand/skills/hildebrand-inspect-meter-point-and-devices.md
- name: Manage per-MPxN consent and verification
  slug: hildebrand-manage-meter-point-consent
  url: https://artifacts.apis.io/hildebrand/skills/hildebrand-manage-meter-point-consent.md
- name: Read tariffs and calculate energy cost
  slug: hildebrand-read-tariffs-and-energy-cost
  url: https://artifacts.apis.io/hildebrand/skills/hildebrand-read-tariffs-and-energy-cost.md
- name: Retrieve GB smart-meter consumption data
  slug: hildebrand-retrieve-smart-meter-consumption
  url: https://artifacts.apis.io/hildebrand/skills/hildebrand-retrieve-smart-meter-consumption.md
slug: hildebrand
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Smart Metering
- Energy Data
- Demand Response
- IoT
- Metering
website: https://www.hildebrand.co.uk/
---
