---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 0
  name: Google Wallet Agentic Access
  operation_count: 99
  slug: google-wallet-agentic-access
  summary_line: 99 operations · 66 acting
api_count: 21
apis:
- description: 'Remote MCP server (Preview) giving AI tools access to Google Pay and Google Wallet developer data - documentation search, merchant and integration management, pass issuers and classes, JWT validation '
  name: Google Pay & Wallet Developer MCP Server
  slug: google-pay-wallet-developer-mcp
- baseURL: https://walletobjects.googleapis.com/walletobjects/v1
  baseurl_source: declared
  description: Create save-to-wallet JWTs
  name: Google Wallet JWT API
  phrasing_intents:
  - id: walletobjects.jwt.validate
    intent: Validate a pass before saving it
    question: Does this JWT I generated for a loyalty card actually represent a valid pass?
  - id: walletobjects.jwt.insert
    intent: Save a pass from a JWT
    question: How do I save a pass to Google Wallet from a JWT?
  phrasing_ops: 2
  slug: google-wallet-jwt-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Eventticketclass API from Google Wallet — 3 operation(s) for wallet eventticketclass.
  name: Google Wallet Wallet Eventticketclass API
  phrasing_intents:
  - id: walletobjects.eventticketclass.get
    intent: Get an event ticket class
    question: What are the details of an event ticket class?
  - id: walletobjects.eventticketclass.patch
    intent: Patch an event ticket class
    question: Can I change the seat labels on an event ticket class?
  - id: walletobjects.eventticketclass.update
    intent: Replace an event ticket class
    question: How do I overwrite an event ticket class with new details?
  - id: walletobjects.eventticketclass.addmessage
    intent: Add a message to an event ticket class
    question: How do I broadcast a message to all holders of an event ticket class?
  - id: walletobjects.eventticketclass.insert
    intent: Create an event ticket class
    question: How do I add a new event ticket class?
  - id: walletobjects.eventticketclass.list
    intent: List event ticket classes
    question: Which event ticket classes exist for my issuer?
  phrasing_ops: 6
  slug: google-wallet-eventticketclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Eventticketobject API from Google Wallet — 4 operation(s) for wallet eventticketobject.
  name: Google Wallet Wallet Eventticketobject API
  phrasing_intents:
  - id: walletobjects.eventticketobject.get
    intent: Get an event ticket object
    question: How do I look up a single event ticket object by ID?
  - id: walletobjects.eventticketobject.patch
    intent: Partially update an event ticket object
    question: Can I change just the holder name on an event ticket object?
  - id: walletobjects.eventticketobject.update
    intent: Replace an event ticket object
    question: How do I overwrite an entire event ticket object's details?
  - id: walletobjects.eventticketobject.list
    intent: List event ticket objects
    question: Which event ticket objects belong to my issuer?
  - id: walletobjects.eventticketobject.insert
    intent: Insert an event ticket object
    question: How do I add a new event ticket object to Google Wallet?
  - id: walletobjects.eventticketobject.addmessage
    intent: Add a message to an event ticket object
    question: How do I add a message that shows on an event ticket object?
  - id: walletobjects.eventticketobject.modifylinkedofferobjects
    intent: Link offers to an event ticket object
    question: How do I link offer objects to an event ticket object?
  phrasing_ops: 7
  slug: google-wallet-eventticketobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Flightclass API from Google Wallet — 3 operation(s) for wallet flightclass.
  name: Google Wallet Wallet Flightclass API
  phrasing_intents:
  - id: walletobjects.flightclass.patch
    intent: Change fields on a flight class
    question: How do I change just the departure time on a boarding pass class?
  - id: walletobjects.flightclass.get
    intent: Get a flight class
    question: How do I look up a boarding pass class by its ID?
  - id: walletobjects.flightclass.update
    intent: Update a flight class
    question: How do I change the scheduled departure time on a flight class?
  - id: walletobjects.flightclass.list
    intent: List flight classes
    question: Which boarding pass classes does my issuer have?
  - id: walletobjects.flightclass.insert
    intent: Insert a flight class
    question: How do I add a new flight class to Google Wallet?
  - id: walletobjects.flightclass.addmessage
    intent: Add a message to a flight class
    question: How do I add a message to a boarding pass class?
  phrasing_ops: 6
  slug: google-wallet-flightclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Flightobject API from Google Wallet — 3 operation(s) for wallet flightobject.
  name: Google Wallet Wallet Flightobject API
  phrasing_intents:
  - id: walletobjects.flightobject.list
    intent: List boarding passes for a class
    question: Which boarding passes belong to a particular flight class?
  - id: walletobjects.flightobject.insert
    intent: Add a boarding pass for a passenger
    question: How do I add a passenger's boarding pass to Google Wallet?
  - id: walletobjects.flightobject.get
    intent: Get a boarding pass
    question: What are the details of one boarding pass?
  - id: walletobjects.flightobject.update
    intent: Replace a boarding pass
    question: How do I overwrite a boarding pass's full record?
  - id: walletobjects.flightobject.patch
    intent: Change fields on a boarding pass
    question: Can I change just the boarding seat on a boarding pass?
  - id: walletobjects.flightobject.addmessage
    intent: Add a message to a boarding pass
    question: How do I add a gate change message to a boarding pass?
  phrasing_ops: 6
  slug: google-wallet-flightobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Genericclass API from Google Wallet — 3 operation(s) for wallet genericclass.
  name: Google Wallet Wallet Genericclass API
  phrasing_intents:
  - id: walletobjects.genericclass.patch
    intent: Update a generic pass class
    question: How do I change the text or image modules on a generic pass class?
  - id: walletobjects.genericclass.get
    intent: Get a generic pass class
    question: How do I look up the details of a generic pass class?
  - id: walletobjects.genericclass.update
    intent: Replace a generic pass class
    question: How do I overwrite a generic class's text and image modules?
  - id: walletobjects.genericclass.insert
    intent: Create a generic pass class
    question: How do I create a generic class for a loyalty card?
  - id: walletobjects.genericclass.list
    intent: List generic pass classes
    question: Which generic pass classes exist for my issuer?
  - id: walletobjects.genericclass.addmessage
    intent: Add a message to a generic class
    question: How do I send a message to all users of a generic class?
  phrasing_ops: 6
  slug: google-wallet-genericclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Genericobject API from Google Wallet — 3 operation(s) for wallet genericobject.
  name: Google Wallet Wallet Genericobject API
  phrasing_intents:
  - id: walletobjects.genericobject.get
    intent: Get a generic pass object
    question: How do I look up a generic pass object by ID?
  - id: walletobjects.genericobject.patch
    intent: Patch a generic pass object by ID
    question: Can I partially update a generic object using patch semantics?
  - id: walletobjects.genericobject.update
    intent: Update a generic pass object by ID
    question: Can I edit an existing generic pass object using its object ID?
  - id: walletobjects.genericobject.addmessage
    intent: Add a message to a generic pass
    question: How do I add a message to a generic pass object?
  - id: walletobjects.genericobject.insert
    intent: Insert a generic pass object
    question: How do I add a new generic pass object to Wallet?
  - id: walletobjects.genericobject.list
    intent: List generic pass objects
    question: Which generic pass objects does my issuer have?
  phrasing_ops: 6
  slug: google-wallet-genericobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Giftcardclass API from Google Wallet — 3 operation(s) for wallet giftcardclass.
  name: Google Wallet Wallet Giftcardclass API
  phrasing_intents:
  - id: walletobjects.giftcardclass.get
    intent: Get a gift card class
    question: How do I look up the design of a gift card class by its ID?
  - id: walletobjects.giftcardclass.update
    intent: Replace a gift card class
    question: How do I overwrite every field of a gift card class at once?
  - id: walletobjects.giftcardclass.patch
    intent: Change fields of a gift card class
    question: Can I change just the background color of a gift card class without resending everything?
  - id: walletobjects.giftcardclass.addmessage
    intent: Add a message to a gift card class
    question: Can I show a announcement to everyone holding cards from a particular gift card class?
  - id: walletobjects.giftcardclass.insert
    intent: Create a gift card class
    question: How do I create a new gift card class?
  - id: walletobjects.giftcardclass.list
    intent: List gift card classes
    question: Which gift card classes exist for my issuer?
  phrasing_ops: 6
  slug: google-wallet-giftcardclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Giftcardobject API from Google Wallet — 3 operation(s) for wallet giftcardobject.
  name: Google Wallet Wallet Giftcardobject API
  phrasing_intents:
  - id: walletobjects.giftcardobject.patch
    intent: Update a gift card object
    question: Can I change the balance on a gift card object?
  - id: walletobjects.giftcardobject.update
    intent: Replace a gift card object
    question: How do I overwrite a gift card object's entire record?
  - id: walletobjects.giftcardobject.get
    intent: Get a gift card object
    question: How do I look up a gift card object by its ID?
  - id: walletobjects.giftcardobject.insert
    intent: Create a gift card object
    question: How do I add a new gift card object to Google Wallet?
  - id: walletobjects.giftcardobject.list
    intent: List gift card objects
    question: Which gift card objects has my issuer created?
  - id: walletobjects.giftcardobject.addmessage
    intent: Add a message to a gift card object
    question: How do I send a message to users who have a gift card object?
  phrasing_ops: 6
  slug: google-wallet-giftcardobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Issuer API from Google Wallet — 2 operation(s) for wallet issuer.
  name: Google Wallet Wallet Issuer API
  phrasing_intents:
  - id: walletobjects.issuer.insert
    intent: Add a new issuer account
    question: How do I register a new issuer account?
  - id: walletobjects.issuer.list
    intent: List issuers shared with me
    question: Which issuer accounts have I been shared with?
  - id: walletobjects.issuer.update
    intent: Replace an issuer account
    question: How do I overwrite all fields of an issuer account at once?
  - id: walletobjects.issuer.get
    intent: Get an issuer account
    question: What are the details of a specific issuer?
  - id: walletobjects.issuer.patch
    intent: Change fields of an issuer account
    question: Can I change just the homepage of an issuer without resending everything?
  phrasing_ops: 5
  slug: google-wallet-issuer-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Loyaltyclass API from Google Wallet — 3 operation(s) for wallet loyaltyclass.
  name: Google Wallet Wallet Loyaltyclass API
  phrasing_intents:
  - id: walletobjects.loyaltyclass.insert
    intent: Create a loyalty program class
    question: How do I add a new loyalty program class?
  - id: walletobjects.loyaltyclass.list
    intent: List loyalty program classes
    question: Which loyalty program classes have I created?
  - id: walletobjects.loyaltyclass.update
    intent: Replace a loyalty program class
    question: How do I overwrite a loyalty class with new values?
  - id: walletobjects.loyaltyclass.get
    intent: Get a loyalty program class
    question: What are the details of one loyalty class?
  - id: walletobjects.loyaltyclass.patch
    intent: Update fields of a loyalty class
    question: Can I change just the rewards tier label on a loyalty class?
  - id: walletobjects.loyaltyclass.addmessage
    intent: Add a message to a loyalty class
    question: How do I send a message to all users of a loyalty class?
  phrasing_ops: 6
  slug: google-wallet-loyaltyclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Loyaltyobject API from Google Wallet — 4 operation(s) for wallet loyaltyobject.
  name: Google Wallet Wallet Loyaltyobject API
  phrasing_intents:
  - id: walletobjects.loyaltyobject.insert
    intent: Add a loyalty card to a customer
    question: How do I add a new loyalty card to a customer's Google Wallet?
  - id: walletobjects.loyaltyobject.list
    intent: List loyalty objects
    question: Which loyalty cards have I issued to customers?
  - id: walletobjects.loyaltyobject.update
    intent: Replace a loyalty object
    question: How do I overwrite a loyalty card's full record?
  - id: walletobjects.loyaltyobject.get
    intent: Get a loyalty object
    question: What are the details of one loyalty card?
  - id: walletobjects.loyaltyobject.patch
    intent: Change fields on a loyalty object
    question: Can I change just the loyalty points on a card without resending the whole object?
  - id: walletobjects.loyaltyobject.modifylinkedofferobjects
    intent: Link offers to a loyalty card
    question: How do I link offers to a loyalty card?
  - id: walletobjects.loyaltyobject.addmessage
    intent: Send a message to a loyalty card
    question: How do I send a message to a customer's loyalty card?
  phrasing_ops: 7
  slug: google-wallet-loyaltyobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Media API from Google Wallet — 2 operation(s) for wallet media.
  name: Google Wallet Wallet Media API
  phrasing_intents:
  - id: walletobjects.media.upload
    intent: Upload rotating barcode values for a transit object
    question: How do I upload rotating barcode values for a transit pass?
  - id: walletobjects.media.download
    intent: Download rotating barcode values for a transit object
    question: Can I download the rotating barcode values for a transit pass?
  phrasing_ops: 2
  slug: google-wallet-media-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Offerclass API from Google Wallet — 3 operation(s) for wallet offerclass.
  name: Google Wallet Wallet Offerclass API
  phrasing_intents:
  - id: walletobjects.offerclass.get
    intent: Get an offer class
    question: What details are stored on a particular offer class?
  - id: walletobjects.offerclass.patch
    intent: Change fields on an offer class
    question: Can I change just the fine print on an offer class without resending everything?
  - id: walletobjects.offerclass.update
    intent: Replace an offer class
    question: How do I overwrite every field of an offer class at once?
  - id: walletobjects.offerclass.insert
    intent: Create an offer class
    question: How do I create a new offer class for loyalty cards?
  - id: walletobjects.offerclass.list
    intent: List offer classes
    question: Which offer classes have I created as an issuer?
  - id: walletobjects.offerclass.addmessage
    intent: Add a message to an offer class
    question: Can I add a message that shows on all objects of an offer class?
  phrasing_ops: 6
  slug: google-wallet-offerclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Offerobject API from Google Wallet — 3 operation(s) for wallet offerobject.
  name: Google Wallet Wallet Offerobject API
  phrasing_intents:
  - id: walletobjects.offerobject.addmessage
    intent: Add a message to an offer object
    question: How do I add a message to a customer's offer in Google Wallet?
  - id: walletobjects.offerobject.patch
    intent: Change fields on an offer object
    question: How do I change just the barcode on an offer object?
  - id: walletobjects.offerobject.get
    intent: Get an offer object
    question: What are the details of a particular offer object?
  - id: walletobjects.offerobject.update
    intent: Replace an offer object
    question: How do I overwrite an entire offer object with new values?
  - id: walletobjects.offerobject.list
    intent: List offer objects
    question: Which offer objects does my issuer ID have?
  - id: walletobjects.offerobject.insert
    intent: Insert an offer object
    question: How do I add a new offer object to Google Wallet?
  phrasing_ops: 6
  slug: google-wallet-offerobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Permissions API from Google Wallet — 1 operation(s) for wallet permissions.
  name: Google Wallet Wallet Permissions API
  phrasing_intents:
  - id: walletobjects.permissions.get
    intent: Get an issuer's Wallet permissions
    question: Which permissions does a particular issuer have in Google Wallet?
  - id: walletobjects.permissions.update
    intent: Update an issuer's Wallet permissions
    question: How do I change the permissions granted to an issuer?
  phrasing_ops: 2
  slug: google-wallet-permissions-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Smarttap API from Google Wallet — 1 operation(s) for wallet smarttap.
  name: Google Wallet Wallet Smarttap API
  phrasing_intents:
  - id: walletobjects.smarttap.insert
    intent: Insert a smart tap
    question: How do I add a smart tap to a Google Pay pass?
  phrasing_ops: 1
  slug: google-wallet-smarttap-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Transitclass API from Google Wallet — 3 operation(s) for wallet transitclass.
  name: Google Wallet Wallet Transitclass API
  phrasing_intents:
  - id: walletobjects.transitclass.insert
    intent: Create a transit class
    question: How do I add a new bus or train ticket class to Google Wallet?
  - id: walletobjects.transitclass.list
    intent: List transit classes
    question: Which transit ticket classes have I defined for Google Wallet?
  - id: walletobjects.transitclass.update
    intent: Replace a transit class
    question: How do I overwrite a transit class with new settings?
  - id: walletobjects.transitclass.get
    intent: Get a transit class
    question: What are the settings of one transit class?
  - id: walletobjects.transitclass.patch
    intent: Update a transit class
    question: Can I change just the background color of a transit class?
  - id: walletobjects.transitclass.addmessage
    intent: Add a message to a transit class
    question: How do I add a message that shows on all tickets of a class?
  phrasing_ops: 6
  slug: google-wallet-transitclass-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Transitobject API from Google Wallet — 3 operation(s) for wallet transitobject.
  name: Google Wallet Wallet Transitobject API
  phrasing_intents:
  - id: walletobjects.transitobject.insert
    intent: Issue a transit pass
    question: How do I issue a transit pass for a passenger?
  - id: walletobjects.transitobject.list
    intent: List transit passes
    question: Which transit passes has my transit operator issued?
  - id: walletobjects.transitobject.update
    intent: Replace a transit pass
    question: How do I replace a transit pass with a new version?
  - id: walletobjects.transitobject.get
    intent: Get a transit pass
    question: What are the details of a specific transit pass?
  - id: walletobjects.transitobject.patch
    intent: Update fields on an existing transit pass
    question: How do I change just a few fields on a transit pass I already issued?
  - id: walletobjects.transitobject.addmessage
    intent: Send a message on a transit pass
    question: How do I notify users of a change on their transit pass?
  phrasing_ops: 6
  slug: google-wallet-transitobject-api
- baseURL: https://walletobjects.googleapis.com
  baseurl_source: declared
  description: The Wallet Walletobjects API from Google Wallet — 1 operation(s) for wallet walletobjects.
  name: Google Wallet Wallet Walletobjects API
  phrasing_intents:
  - id: walletobjects.walletobjects.v1.privateContent.setPassUpdateNotice
    intent: Notify pass holders of an update
    question: How do I tell Google to notify pass holders of an update?
  phrasing_ops: 1
  slug: google-wallet-walletobjects-api
artifact_total: 47
asyncapis:
- description: ''
  name: Google Wallet Callbacks Webhooks
  slug: google-wallet-callbacks-webhooks
collections:
- collection_type: postman
  name: Google Wallet Event Tickets API
  slug: postman-google-wallet-event-tickets-api
- collection_type: postman
  name: Google Wallet Event Tickets Generic Passes API
  slug: postman-google-wallet-generic-passes-api
- collection_type: postman
  name: Google Wallet Event Tickets Issuers API
  slug: postman-google-wallet-issuers-api
- collection_type: postman
  name: Google Wallet Event Tickets JWT API
  slug: postman-google-wallet-jwt-api
- collection_type: postman
  name: Google Wallet Event Tickets Loyalty Cards API
  slug: postman-google-wallet-loyalty-cards-api
- collection_type: open
  name: Google Wallet Event Tickets API
  slug: open-google-wallet-event-tickets-api
- collection_type: open
  name: Google Wallet Event Tickets Generic Passes API
  slug: open-google-wallet-generic-passes-api
- collection_type: open
  name: Google Wallet Event Tickets Issuers API
  slug: open-google-wallet-issuers-api
- collection_type: open
  name: Google Wallet Event Tickets JWT API
  slug: open-google-wallet-jwt-api
- collection_type: open
  name: Google Wallet Event Tickets Loyalty Cards API
  slug: open-google-wallet-loyalty-cards-api
- collection_type: open
  name: Google Wallet API
  slug: open-openapi
common:
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/wallet/generic/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/wallet/docs/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/wallet/reference/rest
- group: design
  href: https://artifacts.apis.io/google-wallet/rules/google-wallet-rules.yml
  title: ''
  type: Spectral
  url: rules/google-wallet-rules.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/rules/google-wallet-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-wallet-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/json-ld/google-wallet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-wallet-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-wallet/vocabulary/google-wallet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-wallet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/asyncapi/google-wallet-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/google-wallet-callbacks-webhooks.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/data-model/google-wallet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-wallet-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-wallet/changelog/google-wallet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-wallet-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/conventions/google-wallet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-wallet-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/lifecycle/google-wallet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-wallet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/errors/google-wallet-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-wallet-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/errors/google-wallet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-wallet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-wallet/conformance/google-wallet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-wallet-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-wallet/overlays/google-wallet-issuers-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-wallet-issuers-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-wallet/llms/google-wallet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-wallet-llms.txt
- group: build
  href: https://artifacts.apis.io/google-wallet/mcp/google-wallet-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-wallet-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-wallet/mcp/google-wallet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-wallet-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-wallet/well-known/google-wallet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-wallet-security.txt
- group: agent
  href: https://artifacts.apis.io/google-wallet/well-known/google-wallet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-wallet-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-wallet/hosts/google-wallet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-wallet-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-wallet/packages/google-wallet-packages.yml
  title: ''
  type: SDKs
  url: packages/google-wallet-packages.yml
- group: build
  href: https://artifacts.apis.io/google-wallet/packages/google-wallet-packages.yml
  title: ''
  type: Packages
  url: packages/google-wallet-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1708942444:1794453679338808
- group: auth
  href: https://artifacts.apis.io/google-wallet/authentication/google-wallet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-wallet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-wallet/scopes/google-wallet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-wallet-scopes.yml
- group: other
  href: https://artifacts.apis.io/google-wallet/capabilities/google-wallet-capability-edges.yml
  title: Google Wallet Business Capability Map
  type: CapabilityMap
  url: capabilities/google-wallet-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-wallet/plans/google-wallet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-wallet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-wallet/rate-limits/google-wallet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-wallet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-wallet/finops/google-wallet-finops.yml
  title: ''
  type: FinOps
  url: finops/google-wallet-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-wallet/overview
- group: agent
  href: https://artifacts.apis.io/google-wallet/agentic-access/google-wallet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-wallet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-wallet/security/google-wallet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-wallet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-wallet/security/google-wallet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-wallet-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google-wallet
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/wallet
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/wallet/generic/getting-started/onboarding-guide
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/wallet
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/wallet/generic/getting-started/onboarding-guide
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-wallet/terms/google-wallet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-wallet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-wallet/privacy/google-wallet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-wallet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-wallet/eligibility/google-wallet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-wallet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-wallet/ai-preferences/google-wallet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-wallet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-wallet/data-license/google-wallet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-wallet-data-license.yml
created: '2026-03-13'
description: The Google Wallet API enables developers to create and manage digital passes including event tickets, boarding passes, loyalty cards, gift cards, offers, transit passes, and generic passes. It provides REST endpoints for creating pass classes (templates) and pass objects (instances), managing issuers, handling media uploads, and generating JWT tokens for save-to-wallet functionality on Android devices and the web.
finops:
- has_sources: false
  method: generated
  name: Google Wallet Finops
  primary_unit: request
  service_category: API
  slug: google-wallet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-wallet.png
json_schemas:
- name: Google Wallet API Schema
  property_count: 0
  slug: google-wallet
jsonld:
- class_count: 120
  name: Google Wallet Context
  property_count: 380
  slug: google-wallet-context
- class_count: 0
  name: Google Wallet Context
  property_count: 11
  slug: google-wallet
layout: provider
mcp_servers:
- description: Remote MCP server at paydeveloper.googleapis.com requiring OAuth; 17 tools listed.
  name: Google Pay & Wallet Developer MCP server
  slug: google-pay-wallet-developer-mcp-server
modified: '2026-05-19'
name: Google Wallet
nav: Providers
network: true
overview: 'Google Wallet is listed with 21 APIs on the [APIs.io](https://apis.io/) network, including JWT API, Wallet Eventticketclass API, Wallet Eventticketobject API, and 18 more. Tagged areas include Digital Wallet, Google Wallet, Loyalty Cards, Mobile Payments, and Passes.


  The Google Wallet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Google Wallet''s developer surface includes support, changelog, API reference, sandbox, authentication, developer portal, getting-started guide, and 44 more developer resources.'
plans:
- name: Google Wallet Plans Pricing
  plan_count: 3
  slug: google-wallet-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Google Wallet Rate Limits
  slug: google-wallet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Wallet — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-wallet-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Wallet API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: google-wallet-rules
scopes:
- name: Google Wallet Scopes
  scope_count: 1
  slug: google-wallet-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 64.7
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
    base: 62.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.73
  coverage:
    artifact_dirs: 46
    catalog_earned: 68.2
    catalog_earned_first_party: 0.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 80.5
    developer_ergonomics: 68.6
    discoverability: 90.0
    operational_transparency: 57.1
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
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
screenshot: https://apis.io/screenshots/google-wallet/google-wallet-2026-06-20T182248.png
security:
- kind: authentication
  name: Google Wallet Authentication
  slug: google-wallet-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Wallet Domain Security
  slug: google-wallet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Wallet Vulnerability Disclosure
  slug: google-wallet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-wallet
tags:
- Digital Wallet
- Google Wallet
- Loyalty Cards
- Mobile Payments
- Passes
- Ticketing
website: https://www.google.com/
---
