---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: Google Pay Agentic Access
  operation_count: 99
  slug: google-pay-agentic-access
  summary_line: 99 operations · 67 acting
api_count: 1
apis:
- description: Enables integration of the Google Pay payment method into web applications, allowing merchants to accept payments from cards saved to Google Accounts. The API provides JavaScript client methods for im
  name: Google Pay API
  slug: google-pay-api
- description: Enables integration of Google Pay into Android applications, allowing users to pay with cards saved to their Google Account. The API provides methods to check payment readiness and load payment data f
  name: Google Pay API for Android
  slug: google-pay-api-for-android
- description: Provides services hosted by Google for processing facilitated payment events as part of Google Standard Payments. Payment integrators use this API to report and manage transaction events within the Go
  name: Google Pay Facilitated Transaction Event API
  slug: google-pay-facilitated-transaction-event-api
- description: Enables payment integrators to enroll cards, retrieve virtual card numbers, manage transactions, and handle authentication challenges for virtual card payments. Used by issuers and payment service pro
  name: Google Pay Virtual Cards API
  slug: google-pay-virtual-cards-api
- description: Allows card issuers to provision payment cards directly into Google Pay and Google Wallet from their own applications. Issuers can set default payment tokens, manage token lifecycle, and enable push p
  name: Google Pay Push Provisioning API
  slug: google-pay-push-provisioning-api
- description: Enables Android applications to scan credit and debit cards using the device camera to extract card number and expiration date through on-device optical character recognition. Processing occurs entire
  name: Google Pay Payment Card Recognition API
  slug: google-pay-payment-card-recognition-api
- description: A toolkit for developers in India to integrate their Android, iOS, and web applications with Google Pay for accepting UPI and card-based payments. Supports merchant onboarding, payment initiation, and
  name: Google Pay India Merchant SDK
  slug: google-pay-india-merchant-sdk
- description: A standard for securely and efficiently exchanging commerce data between merchant and platform systems to enable checkout experiences directly on Google surfaces including Search and Gemini. Merchants
  name: Google Universal Commerce Protocol
  slug: google-universal-commerce-protocol
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The eventticketclass API from Google Pay — 3 operation(s) for eventticketclass.
  name: Google Pay Eventticketclass API
  phrasing_intents:
  - id: walletobjects.eventticketclass.list
    intent: List event ticket classes
    question: Which event ticket classes do I have set up in Google Pay Wallet?
  - id: walletobjects.eventticketclass.insert
    intent: Create an event ticket class
    question: How do I add a new event ticket class to Google Pay?
  - id: walletobjects.eventticketclass.update
    intent: Replace an event ticket class
    question: How do I overwrite an entire event ticket class with new values?
  - id: walletobjects.eventticketclass.patch
    intent: Update an event ticket class
    question: How do I change the background color of an event ticket class?
  - id: walletobjects.eventticketclass.get
    intent: Get an event ticket class
    question: What are the details of one event ticket class?
  - id: walletobjects.eventticketclass.addmessage
    intent: Send a message to an event ticket class
    question: How do I broadcast a message to everyone who has a ticket from a class?
  phrasing_ops: 6
  slug: google-pay-eventticketclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The eventticketobject API from Google Pay — 4 operation(s) for eventticketobject.
  name: Google Pay Eventticketobject API
  phrasing_intents:
  - id: walletobjects.eventticketobject.update
    intent: Replace an event ticket object
    question: How do I overwrite an entire event ticket object with new values?
  - id: walletobjects.eventticketobject.get
    intent: Get an event ticket object
    question: How do I look up a single event ticket object by ID?
  - id: walletobjects.eventticketobject.patch
    intent: Partially update an event ticket object
    question: Can I change just the ticket holder name on an event ticket object without resending everything?
  - id: walletobjects.eventticketobject.addmessage
    intent: Add a message to an event ticket object
    question: How do I send a message to everyone who has an event ticket object?
  - id: walletobjects.eventticketobject.modifylinkedofferobjects
    intent: Link offers to an event ticket object (deprecated)
    question: Can I still link offer objects to an event ticket object with the old deprecated call?
  - id: walletobjects.eventticketobject.list
    intent: List event ticket objects
    question: Which event ticket objects does my issuer ID have?
  - id: walletobjects.eventticketobject.insert
    intent: Insert an event ticket object
    question: How do I add a new event ticket object to Google Pay?
  phrasing_ops: 7
  slug: google-pay-eventticketobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The flightclass API from Google Pay — 3 operation(s) for flightclass.
  name: Google Pay Flightclass API
  phrasing_intents:
  - id: walletobjects.flightclass.list
    intent: List flight classes
    question: Which flight classes do I have in Google Pay Wallet?
  - id: walletobjects.flightclass.insert
    intent: Add a flight class
    question: How do I add a flight class to a passenger's Google Pay Wallet?
  - id: walletobjects.flightclass.get
    intent: Get a flight class
    question: What are the details of one flight class?
  - id: walletobjects.flightclass.update
    intent: Replace a flight class
    question: How do I overwrite a flight class with new values?
  - id: walletobjects.flightclass.patch
    intent: Change fields on a flight class
    question: Can I change just the boarding time on a flight class without resending everything?
  - id: walletobjects.flightclass.addmessage
    intent: Add a message to a flight class
    question: How do I send a message to all holders of a flight class?
  phrasing_ops: 6
  slug: google-pay-flightclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The flightobject API from Google Pay — 3 operation(s) for flightobject.
  name: Google Pay Flightobject API
  phrasing_intents:
  - id: walletobjects.flightobject.patch
    intent: Change fields on a flight object
    question: Can I change just the boarding seat on a flight object without resending everything?
  - id: walletobjects.flightobject.get
    intent: Get a flight boarding pass object
    question: How do I look up a passenger's boarding pass by its ID?
  - id: walletobjects.flightobject.update
    intent: Replace a flight object's data
    question: How do I overwrite a boarding pass object's full data?
  - id: walletobjects.flightobject.list
    intent: List flight objects for an issuer
    question: Which boarding passes have I issued to passengers?
  - id: walletobjects.flightobject.insert
    intent: Issue a flight boarding pass
    question: How do I issue a boarding pass for a passenger?
  - id: walletobjects.flightobject.addmessage
    intent: Add a message to a flight object
    question: How do I add a message to a passenger's boarding pass?
  phrasing_ops: 6
  slug: google-pay-flightobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The genericclass API from Google Pay — 3 operation(s) for genericclass.
  name: Google Pay Genericclass API
  phrasing_intents:
  - id: walletobjects.genericclass.list
    intent: List generic pass classes
    question: What generic pass classes have I defined?
  - id: walletobjects.genericclass.insert
    intent: Create a generic pass class
    question: How do I create a generic class for a digital pass?
  - id: walletobjects.genericclass.patch
    intent: Patch a generic pass class
    question: Can I change only the view unlock requirement on a generic pass class?
  - id: walletobjects.genericclass.get
    intent: Get a generic pass class
    question: What are the details of one generic class?
  - id: walletobjects.genericclass.update
    intent: Update a generic pass class
    question: Can I overwrite a generic pass class with new text and image modules?
  - id: walletobjects.genericclass.addmessage
    intent: Add a message to a generic class
    question: How do I broadcast a message to all users of a generic class?
  phrasing_ops: 6
  slug: google-pay-genericclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The genericobject API from Google Pay — 3 operation(s) for genericobject.
  name: Google Pay Genericobject API
  phrasing_intents:
  - id: walletobjects.genericobject.insert
    intent: Insert a generic pass object
    question: How do I add a new generic object to the Google Pay wallet?
  - id: walletobjects.genericobject.list
    intent: List generic pass objects
    question: Which generic objects have I issued to users?
  - id: walletobjects.genericobject.patch
    intent: Partially update a generic object
    question: How do I change just a few fields on a generic object without resending the whole thing?
  - id: walletobjects.genericobject.get
    intent: Get a generic pass object
    question: What details are stored on a generic object?
  - id: walletobjects.genericobject.update
    intent: Replace a generic pass object
    question: How do I overwrite a generic object's full set of fields?
  - id: walletobjects.genericobject.addmessage
    intent: Add a message to a generic object
    question: How do I send a message to users of a generic object?
  phrasing_ops: 6
  slug: google-pay-genericobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The giftcardclass API from Google Pay — 3 operation(s) for giftcardclass.
  name: Google Pay Giftcardclass API
  phrasing_intents:
  - id: walletobjects.giftcardclass.get
    intent: Get a gift card class
    question: How do I look up a gift card class by its ID?
  - id: walletobjects.giftcardclass.update
    intent: Replace a gift card class
    question: How do I overwrite a gift card class with new details?
  - id: walletobjects.giftcardclass.patch
    intent: Change some fields of a gift card class
    question: Can I change just the issuer name on a gift card class without resending the whole class?
  - id: walletobjects.giftcardclass.list
    intent: List gift card classes for an issuer
    question: Which gift card classes have I defined for my issuer ID?
  - id: walletobjects.giftcardclass.insert
    intent: Create a gift card class
    question: How do I add a new gift card class to Google Pay?
  - id: walletobjects.giftcardclass.addmessage
    intent: Add a message to a gift card class
    question: How do I send a message to all users of a gift card class?
  phrasing_ops: 6
  slug: google-pay-giftcardclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The giftcardobject API from Google Pay — 3 operation(s) for giftcardobject.
  name: Google Pay Giftcardobject API
  phrasing_intents:
  - id: walletobjects.giftcardobject.patch
    intent: Update a gift card object
    question: Can I change the card number or balance on a gift card object?
  - id: walletobjects.giftcardobject.get
    intent: Get a gift card object
    question: How do I look up a gift card object by its ID?
  - id: walletobjects.giftcardobject.update
    intent: Replace a gift card object
    question: How do I overwrite a gift card object's full record with new values?
  - id: walletobjects.giftcardobject.addmessage
    intent: Add a message to a gift card object
    question: How do I send a notification message to users of a gift card object?
  - id: walletobjects.giftcardobject.insert
    intent: Insert a gift card object
    question: How do I add a new gift card object to the Google Pay wallet?
  - id: walletobjects.giftcardobject.list
    intent: List gift card objects
    question: Which gift card objects does a particular class have?
  phrasing_ops: 6
  slug: google-pay-giftcardobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The issuer API from Google Pay — 2 operation(s) for issuer.
  name: Google Pay Issuer API
  phrasing_intents:
  - id: walletobjects.issuer.get
    intent: Get a Google Pay issuer
    question: How do I look up the details of a Google Pay issuer by its ID?
  - id: walletobjects.issuer.patch
    intent: Change some fields of a Google Pay issuer
    question: Can I change just an issuer's name without resending everything?
  - id: walletobjects.issuer.update
    intent: Replace a Google Pay issuer's details
    question: How do I change an issuer's homepage URL or contact info?
  - id: walletobjects.issuer.insert
    intent: Create a Google Pay issuer
    question: How do I register a new issuer with Google Pay?
  - id: walletobjects.issuer.list
    intent: List Google Pay issuers shared to me
    question: Which Google Pay issuers have shared objects with my account?
  phrasing_ops: 5
  slug: google-pay-issuer-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The jwt API from Google Pay — 2 operation(s) for jwt.
  name: Google Pay JWT API
  phrasing_intents:
  - id: walletobjects.jwt.validate
    intent: Validate a pass JWT before saving
    question: Is this JWT a valid pass I can save to Google Wallet?
  - id: walletobjects.jwt.insert
    intent: Insert a pass from its JWT
    question: How do I save a pass to Google Wallet using its JWT?
  phrasing_ops: 2
  slug: google-pay-jwt-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The loyaltyclass API from Google Pay — 3 operation(s) for loyaltyclass.
  name: Google Pay Loyaltyclass API
  phrasing_intents:
  - id: walletobjects.loyaltyclass.list
    intent: List loyalty program classes
    question: Which loyalty program classes have I created for Google Wallet?
  - id: walletobjects.loyaltyclass.insert
    intent: Create a loyalty program class
    question: How do I add a new loyalty program to Google Wallet?
  - id: walletobjects.loyaltyclass.update
    intent: Replace a loyalty program class
    question: How do I overwrite a loyalty class with new values?
  - id: walletobjects.loyaltyclass.patch
    intent: Update fields of a loyalty class
    question: Can I change just the rewards tier label on a loyalty class?
  - id: walletobjects.loyaltyclass.get
    intent: Get a loyalty program class
    question: What are the details of one loyalty class?
  - id: walletobjects.loyaltyclass.addmessage
    intent: Add a message to a loyalty class
    question: How do I broadcast a message to all users of a loyalty class?
  phrasing_ops: 6
  slug: google-pay-loyaltyclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The loyaltyobject API from Google Pay — 4 operation(s) for loyaltyobject.
  name: Google Pay Loyaltyobject API
  phrasing_intents:
  - id: walletobjects.loyaltyobject.get
    intent: Get a loyalty object
    question: What are the loyalty points and status of a loyalty card?
  - id: walletobjects.loyaltyobject.update
    intent: Replace a loyalty object
    question: How do I change the loyalty points on a loyalty card?
  - id: walletobjects.loyaltyobject.patch
    intent: Update a loyalty card object
    question: How do I change the state of a loyalty card on a user's phone?
  - id: walletobjects.loyaltyobject.modifylinkedofferobjects
    intent: Link offers to a loyalty card (deprecated)
    question: Can I still link offers to a loyalty card with the old modify-linked-offers call?
  - id: walletobjects.loyaltyobject.list
    intent: List loyalty objects
    question: Which loyalty cards does a given issuer ID have?
  - id: walletobjects.loyaltyobject.insert
    intent: Create a loyalty object
    question: How do I create a new loyalty card for a customer?
  - id: walletobjects.loyaltyobject.addmessage
    intent: Add a message to a loyalty object
    question: How do I send a message to users of a loyalty card?
  phrasing_ops: 7
  slug: google-pay-loyaltyobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The media API from Google Pay — 2 operation(s) for media.
  name: Google Pay Media API
  phrasing_intents:
  - id: walletobjects.media.download
    intent: Download rotating barcode values for a transit object
    question: How do I get the rotating barcode values for a transit pass object?
  - id: walletobjects.media.upload
    intent: Upload rotating barcode values for a transit object
    question: How do I upload new rotating barcode values for a transit pass object?
  phrasing_ops: 2
  slug: google-pay-media-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The offerclass API from Google Pay — 3 operation(s) for offerclass.
  name: Google Pay Offerclass API
  phrasing_intents:
  - id: walletobjects.offerclass.insert
    intent: Create an offer class
    question: How do I create a new offer class for loyalty cards?
  - id: walletobjects.offerclass.list
    intent: List offer classes
    question: Which offer classes have I created for my issuer ID?
  - id: walletobjects.offerclass.patch
    intent: Update fields on an offer class
    question: Can I change just the fine print on an offer class?
  - id: walletobjects.offerclass.get
    intent: Get an offer class
    question: What details are stored on a specific offer class?
  - id: walletobjects.offerclass.update
    intent: Replace an offer class
    question: How do I overwrite an entire offer class definition?
  - id: walletobjects.offerclass.addmessage
    intent: Add a message to an offer class
    question: How do I add a new message to an existing offer class?
  phrasing_ops: 6
  slug: google-pay-offerclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The offerobject API from Google Pay — 3 operation(s) for offerobject.
  name: Google Pay Offerobject API
  phrasing_intents:
  - id: walletobjects.offerobject.addmessage
    intent: Add a message to an offer object
    question: How do I show a message on a loyalty card or offer in Google Pay?
  - id: walletobjects.offerobject.update
    intent: Replace an offer object's details
    question: How do I overwrite every field of an offer object at once?
  - id: walletobjects.offerobject.patch
    intent: Change fields of an offer object
    question: Can I change just the expiration date of an offer object without resending everything?
  - id: walletobjects.offerobject.get
    intent: Get an offer object
    question: What are the details of a specific offer object?
  - id: walletobjects.offerobject.list
    intent: List offer objects
    question: Which offers have I issued to users?
  - id: walletobjects.offerobject.insert
    intent: Insert an offer object
    question: How do I add a new loyalty card to Google Pay?
  phrasing_ops: 6
  slug: google-pay-offerobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The permissions API from Google Pay — 1 operation(s) for permissions.
  name: Google Pay Permissions API
  phrasing_intents:
  - id: walletobjects.permissions.update
    intent: Update an issuer's Wallet Objects permissions
    question: How do I change the permissions granted to an issuer?
  - id: walletobjects.permissions.get
    intent: Get an issuer's Wallet Objects permissions
    question: Which permissions does a particular issuer have for Wallet Objects?
  phrasing_ops: 2
  slug: google-pay-permissions-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The smarttap API from Google Pay — 1 operation(s) for smarttap.
  name: Google Pay Smarttap API
  phrasing_intents:
  - id: walletobjects.smarttap.insert
    intent: Insert a smart tap
    question: How do I send a smart tap to a user's Google Pay wallet?
  phrasing_ops: 1
  slug: google-pay-smarttap-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The transitclass API from Google Pay — 3 operation(s) for transitclass.
  name: Google Pay Transitclass API
  phrasing_intents:
  - id: walletobjects.transitclass.insert
    intent: Create a transit pass class
    question: How do I add a new transit pass class to Google Wallet?
  - id: walletobjects.transitclass.list
    intent: List transit pass classes
    question: Which transit pass classes does my issuer ID have?
  - id: walletobjects.transitclass.patch
    intent: Update part of a transit pass class
    question: How do I change the transit operator name on an existing pass class?
  - id: walletobjects.transitclass.get
    intent: Get a transit pass class
    question: What are the details of one transit pass class?
  - id: walletobjects.transitclass.update
    intent: Replace a transit pass class
    question: How do I overwrite a transit pass class with new details?
  - id: walletobjects.transitclass.addmessage
    intent: Add a message to a transit pass class
    question: How do I broadcast a message to all users of a transit pass class?
  phrasing_ops: 6
  slug: google-pay-transitclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The transitobject API from Google Pay — 3 operation(s) for transitobject.
  name: Google Pay Transitobject API
  phrasing_intents:
  - id: walletobjects.transitobject.patch
    intent: Change fields on a transit object
    question: How do I change just the barcode on a transit pass?
  - id: walletobjects.transitobject.get
    intent: Get a transit object
    question: How do I look up a transit pass by its ID?
  - id: walletobjects.transitobject.update
    intent: Replace a transit object
    question: How do I overwrite a transit object's full record?
  - id: walletobjects.transitobject.addmessage
    intent: Add a message to a transit object
    question: How do I add a message to a transit pass?
  - id: walletobjects.transitobject.list
    intent: List transit objects
    question: Which transit passes does my issuer ID have?
  - id: walletobjects.transitobject.insert
    intent: Insert a transit object
    question: How do I add a new transit pass to Google Wallet?
  phrasing_ops: 6
  slug: google-pay-transitobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The walletobjects API from Google Pay — 1 operation(s) for walletobjects.
  name: Google Pay Walletobjects API
  phrasing_intents:
  - id: walletobjects.walletobjects.v1.privateContent.setPassUpdateNotice
    intent: Notify the device of a pending private pass update
    question: How do I tell Google the device holding a private pass has an update waiting?
  phrasing_ops: 1
  slug: google-pay-walletobjects-api
artifact_total: 71
common:
- group: other
  href: https://artifacts.apis.io/google-pay/capabilities/google-pay-capability-edges.yml
  title: Google Pay Business Capability Map
  type: CapabilityMap
  url: capabilities/google-pay-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-pay/errors/google-pay-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-pay-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/google-pay/agentic-access/google-pay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-pay-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/google-pay/rules/google-pay-rules.yml
  title: ''
  type: Spectral
  url: rules/google-pay-rules.yml
- group: design
  href: https://artifacts.apis.io/google-pay/json-ld/google-pay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-pay-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-pay/vocabulary/google-pay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-pay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-pay/data-model/google-pay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-pay-data-model.yml
- group: other
  href: https://artifacts.apis.io/google-pay/hosts/google-pay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-pay-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-pay/integrations/google-pay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-pay-integration-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/pay/api/faq
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: auth
  href: https://artifacts.apis.io/google-pay/security/google-pay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-pay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-pay/security/google-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-pay-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-pay
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/pay
- group: docs
  title: ''
  type: Brand Guidelines
  url: https://developers.google.com/pay/api/web/guides/brand-guidelines
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payments.developers.google.com/terms/sellertos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/pay/api/web/guides/tutorial
- group: build
  href: https://artifacts.apis.io/google-pay/packages/google-pay-packages.yml
  title: ''
  type: SDKs
  url: packages/google-pay-packages.yml
- group: start
  title: ''
  type: Console
  url: https://pay.google.com/business/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.google.com/pay/api/status
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/pay/api/web/support/troubleshooting
- group: company
  title: ''
  type: Blog
  url: https://developers.googleblog.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/pay/api/web/support/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google-pay
- group: operate
  title: ''
  type: FAQ
  url: https://developers.google.com/pay/api/web/support/faq
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/pay/api/web
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/pay/api/web/reference/client
- group: start
  title: ''
  type: SignUp
  url: https://pay.google.com/business/console/
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: auth
  href: https://artifacts.apis.io/google-pay/well-known/google-pay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-pay-security.txt
- group: agent
  href: https://artifacts.apis.io/google-pay/well-known/google-pay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-pay-well-known.yml
- group: agent
  href: https://artifacts.apis.io/google-pay/mcp/google-pay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-pay-mcp.yml
- group: build
  href: https://artifacts.apis.io/google-pay/mcp/google-pay-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-pay-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-pay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/google-pay/llms/google-pay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-pay-llms.txt
- group: build
  href: https://artifacts.apis.io/google-pay/packages/google-pay-packages.yml
  title: ''
  type: Packages
  url: packages/google-pay-packages.yml
- group: auth
  href: https://artifacts.apis.io/google-pay/authentication/google-pay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-pay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-pay/scopes/google-pay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-pay-scopes.yml
- group: design
  href: https://artifacts.apis.io/google-pay/errors/google-pay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-pay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-pay/lifecycle/google-pay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-pay-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/google-pay/changelog/google-pay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-pay-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-pay/conventions/google-pay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-pay-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-pay/conformance/google-pay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-pay-conformance.yml
- group: start
  href: https://artifacts.apis.io/google-pay/sandbox/google-pay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-pay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/google-pay/components/google-pay-components.yml
  title: ''
  type: Components
  url: components/google-pay-components.yml
- group: docs
  href: https://artifacts.apis.io/google-pay/json-schema/google-pay-ucp-payment-handler-config.json
  title: ''
  type: JSONSchema
  url: json-schema/google-pay-ucp-payment-handler-config.json
- group: operate
  href: https://artifacts.apis.io/google-pay/rate-limits/google-pay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-pay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-pay/plans/google-pay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-pay-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-pay/finops/google-pay-finops.yml
  title: ''
  type: FinOps
  url: finops/google-pay-finops.yml
- group: commercial
  href: https://artifacts.apis.io/google-pay/terms/google-pay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-pay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-pay/privacy/google-pay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-pay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-pay/eligibility/google-pay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-pay-eligibility.yml
created: '2024-01-01'
description: Google Pay is Google's digital wallet and payment surface, exposed to developers as a family of distinct APIs rather than one endpoint. The Google Pay API for Web and Android is a client-side payment sheet that returns a signed, ECIES-encrypted payment token for a merchant's gateway to decrypt; the Google Wallet API is a REST service on walletobjects.googleapis.com for issuing loyalty cards, event tickets, boarding passes, transit tickets, gift cards and offers; Google Standard Payments carries the integrator APIs for issuers and PSPs; and the Google Pay & Wallet Developer MCP server gives AI coding agents live access to merchant profiles, integration status and the official documentation.
finops:
- has_sources: true
  method: derived
  name: Google Pay Finops
  primary_unit: ''
  service_category: ''
  slug: google-pay-finops
  template: true
image: https://developers.google.com/pay/api/images/brand-guidelines/google-pay-mark.png
json_schemas:
- name: AddMessageRequest
  property_count: 1
  slug: google-pay-add-message-request
- name: EventTicketClass
  property_count: 47
  slug: google-pay-event-ticket-class
- name: FlightClass
  property_count: 42
  slug: google-pay-flight-class
- name: GenericClassAddMessageResponse
  property_count: 1
  slug: google-pay-generic-class-add-message-response
- name: GenericClassListResponse
  property_count: 2
  slug: google-pay-generic-class-list-response
- name: GenericClass
  property_count: 15
  slug: google-pay-generic-class
- name: GenericObjectAddMessageResponse
  property_count: 1
  slug: google-pay-generic-object-add-message-response
- name: GenericObjectListResponse
  property_count: 2
  slug: google-pay-generic-object-list-response
- name: GenericObject
  property_count: 28
  slug: google-pay-generic-object
- name: GiftCardClassAddMessageResponse
  property_count: 1
  slug: google-pay-gift-card-class-add-message-response
- name: GiftCardClassListResponse
  property_count: 2
  slug: google-pay-gift-card-class-list-response
- name: GiftCardClass
  property_count: 41
  slug: google-pay-gift-card-class
- name: GiftCardObjectAddMessageResponse
  property_count: 1
  slug: google-pay-gift-card-object-add-message-response
- name: GiftCardObjectListResponse
  property_count: 2
  slug: google-pay-gift-card-object-list-response
- name: GiftCardObject
  property_count: 33
  slug: google-pay-gift-card-object
- name: IssuerListResponse
  property_count: 1
  slug: google-pay-issuer-list-response
- name: Issuer
  property_count: 6
  slug: google-pay-issuer
- name: LoyaltyClass
  property_count: 47
  slug: google-pay-loyalty-class
- name: Media
  property_count: 31
  slug: google-pay-media
- name: OfferClass
  property_count: 44
  slug: google-pay-offer-class
- name: Permissions
  property_count: 2
  slug: google-pay-permissions
- name: SetPassUpdateNoticeRequest
  property_count: 3
  slug: google-pay-set-pass-update-notice-request
- name: SetPassUpdateNoticeResponse
  property_count: 0
  slug: google-pay-set-pass-update-notice-response
- name: SmartTap
  property_count: 4
  slug: google-pay-smart-tap
- name: TransitClass
  property_count: 56
  slug: google-pay-transit-class
- name: TransitObject
  property_count: 43
  slug: google-pay-transit-object
- name: TransitObjectUploadRotatingBarcodeValuesRequest
  property_count: 2
  slug: google-pay-transit-object-upload-rotating-barcode-values-request
- name: TransitObjectUploadRotatingBarcodeValuesResponse
  property_count: 0
  slug: google-pay-transit-object-upload-rotating-barcode-values-response
- name: Google Pay Payment Handler Configuration
  property_count: 5
  slug: google-pay-ucp-payment-handler-config
jsonld:
- class_count: 120
  name: Google Pay Context
  property_count: 324
  slug: google-pay-context
layout: provider
mcp_servers:
- description: 'Google''s first-party remote MCP server for Google Pay and Google Wallet developers. It exposes documentation search over the official Google Pay and Google Wallet docs plus live read and write access '
  name: Google Pay & Wallet Developer MCP server
  slug: google-pay-wallet-developer-mcp-server
modified: '2026-09-12'
name: Google Pay
nav: Providers
network: true
overview: 'Google Pay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Eventticketclass API, Eventticketobject API, Flightclass API, and 25 more. Tagged areas include Agentic Commerce, Checkout, Contactless Payments, Digital Wallet, and Merchants.


  The Google Pay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Pay''s developer surface includes pricing, developer portal, getting-started guide, developer console, support, engineering blog, changelog, and 47 more developer resources.'
plans:
- name: Google Pay Plans Pricing
  plan_count: 1
  slug: google-pay-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Google Pay Rate Limits
  slug: google-pay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Google Pay API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 4
  slug: google-pay-rules
scopes:
- name: Google Pay Scopes
  scope_count: 3
  slug: google-pay-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 19.5
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.22
  coverage:
    artifact_dirs: 45
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 69.2
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-pay/google-pay-2026-06-20T182221.png
security:
- kind: authentication
  name: Google Pay Authentication
  slug: google-pay-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Google Pay Domain Security
  slug: google-pay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Pay Vulnerability Disclosure
  slug: google-pay-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: google-pay-integration-health
  slug: google-pay-integration-health
  url: https://artifacts.apis.io/google-pay/skills/google-pay-integration-health.md
- name: google-pay-merchant-onboarding
  slug: google-pay-merchant-onboarding
  url: https://artifacts.apis.io/google-pay/skills/google-pay-merchant-onboarding.md
- name: google-pay-wallet-pass-inventory
  slug: google-pay-wallet-pass-inventory
  url: https://artifacts.apis.io/google-pay/skills/google-pay-wallet-pass-inventory.md
slug: google-pay
tags:
- Agentic Commerce
- Checkout
- Contactless Payments
- Digital Wallet
- Merchants
- Mobile Payments
- Payments
- Tokenization
website: https://www.google.com/
---
