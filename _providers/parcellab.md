---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: parcelLab Agentic Access
  operation_count: 78
  slug: parcellab-agentic-access
  summary_line: 78 operations · 38 acting
api_count: 2
apis:
- description: Hosted Model Context Protocol servers for parcelLab. The shopper endpoint covers order status, return registration, and shipment claims; a separate admin endpoint covers account configuration. Sign-in
  name: parcelLab MCP Server
  slug: parcellab-mcp
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Send shop or warehouse events, such as picking and packing milestones, into the tracking timeline of an order or shipment.
  name: parcelLab Events API
  phrasing_intents:
  - id: track_events_create
    intent: Track a custom event
    question: Can I send my own custom events to parcelLab for tracking?
  phrasing_ops: 1
  slug: parcellab-events-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Look up nearby pickup and drop-off (PUDO) locations, and add, update, read, or remove the place records of an account.
  name: parcelLab Place Info API
  phrasing_intents:
  - id: track_place_info_list
    intent: List drop-off locations and stores
    question: Which drop-off locations and stores does my account have?
  - id: track_place_info_retrieve
    intent: Get a place's details
    question: What are the details of one drop-off location?
  - id: track_place_info_destroy
    intent: Remove a place
    question: How do I delete a drop-off location?
  - id: track_place_info_insert_create
    intent: Add or update a place
    question: How do I add a new drop-off location?
  - id: track_place_info_lookup_create
    intent: Find places matching criteria
    question: Where can a customer drop off a package for a given courier and service level?
  phrasing_ops: 5
  slug: parcellab-place-info-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Predict delivery dates before checkout from the destination country, postal code, or IP address, for display on product and checkout pages.
  name: parcelLab Promise API
  phrasing_intents:
  - id: promise_prediction_predict_retrieve
    intent: Predict delivery promise dates
    question: What delivery promise dates can I predict for a shopper's IP address?
  phrasing_ops: 1
  slug: parcellab-promise-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Start a configured parcelLab agent asynchronously, poll its thread for status and messages, and add messages to continue the conversation. Accepts a parcelLab API token or an OAuth bearer token.
  name: parcelLab Agents API
  phrasing_intents:
  - id: agents_execute_create
    intent: Start an agent thread with a query
    question: How do I kick off an agent thread and get a thread reference right away?
  - id: agents_threads_retrieve
    intent: Get an agent thread's status and messages
    question: Has my agent thread finished, and what did it reply?
  - id: agents_threads_messages_create
    intent: Add a message to an existing agent thread
    question: Can I add a follow-up question to an agent thread that already exists?
  phrasing_ops: 3
  slug: parcellab-agents-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Render Order Status Page plugins for a verified tracking and invoke the ingress webhook of an app deployed on parcelLab.
  name: parcelLab Apps API
  phrasing_intents:
  - id: apps_deployments_render_create
    intent: Render an order status page plugin
    question: How do I render an order status page plugin for a tracking number?
  - id: apps_deployments_webhook_create
    intent: Invoke an ingress app deployment's Lambda
    question: How do I trigger an ingress app's Lambda and get its response?
  phrasing_ops: 2
  slug: parcellab-apps-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Evaluate which marketing campaigns match a shopper or placement, and record campaign analytics through the redirect service.
  name: parcelLab Campaign API
  phrasing_intents:
  - id: campaign_evaluate_retrieve
    intent: Evaluate which campaign matches a customer
    question: Which active campaign would a customer see for a given order and language?
  - id: campaign_redirect_retrieve
    intent: Record an email open or click
    question: How do I record that a customer opened an email?
  phrasing_ops: 2
  slug: parcellab-campaign-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Retrieve the customer portal details of a parcelLab account.
  name: parcelLab Customer Portals API
  phrasing_intents:
  - id: customer_portals_retrieve
    intent: Get a customer portal
    question: What is the status of a customer portal?
  phrasing_ops: 1
  slug: parcellab-customer-portals-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Create, update, list, and look up orders and their trackings, read shipment status and checkpoints, render the order status widget, and apply shopper tracking updates. Accepts a parcelLab API token or
  name: parcelLab Order API
  phrasing_intents:
  - id: track_orders_list
    intent: List tracking orders
    question: Which orders are set up for tracking?
  - id: track_orders_update
    intent: Create or update a tracking order
    question: How do I update a tracking order that already exists?
  - id: track_orders_create
    intent: Create a tracking order
    question: How do I create a tracking order for a new order?
  - id: track_orders_retrieve
    intent: Look up a tracking order by identifier
    question: How do I look up a tracking order by its order number?
  - id: track_orders_info_retrieve
    intent: Get tracking status for an order
    question: How do I show a customer the tracking status of their order?
  - id: track_orders_info_widget_retrieve
    intent: Get an order status widget image
    question: Can I get an image of the order status widget for a customer?
  - id: track_orders_tracking_updates_create
    intent: Apply a shopper tracking update
    question: Can a shopper tell FedEx where to leave a parcel?
  phrasing_ops: 7
  slug: parcellab-order-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Create, edit, and publish themes for the Order Status Page, including their assets and custom assets.
  name: parcelLab Order Status Page Theme API
  phrasing_intents:
  - id: track_order_status_page_themes_list
    intent: List order status page themes
    question: What order status page themes are available for my account?
  - id: track_order_status_page_themes_create
    intent: Create an order status page theme
    question: How do I create a custom order status page theme?
  - id: track_order_status_page_themes_retrieve
    intent: Get an order status page theme
    question: What styles and settings are in a custom order status page?
  - id: track_order_status_page_themes_update
    intent: Replace an order status page theme
    question: How do I overwrite an order status page theme's name and description?
  - id: track_order_status_page_themes_partial_update
    intent: Change fields of an order status page theme
    question: Can I make a partial change to an order status page theme?
  - id: track_order_status_page_themes_assets_list
    intent: List an order status page theme's assets
    question: What CSS and JavaScript assets make up an order status page theme?
  - id: track_order_status_page_themes_assets_retrieve
    intent: Get an order status page theme asset
    question: How do I read the CSS or JavaScript inside an order status page theme?
  - id: track_order_status_page_themes_assets_update
    intent: Create or replace an order status page theme asset
    question: How do I add a custom CSS file to an order status page theme?
  phrasing_ops: 11
  slug: parcellab-order-status-page-theme-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Read return configurations and document templates, and read or edit Returns Portal translations.
  name: parcelLab Return Configuration Set API
  phrasing_intents:
  - id: returns_document_templates_list
    intent: List return document templates
    question: Which document templates are available for generating return labels and packing slips?
  - id: returns_returns_configurations_list
    intent: List return configuration sets
    question: What return configuration sets are available for my account?
  - id: returns_returns_configurations_retrieve
    intent: Get a return configuration set
    question: How do I view one return configuration set by its ID?
  - id: returns_translations_retrieve
    intent: Get a return portal translation
    question: How do I read the custom text strings of a returns portal translation?
  - id: returns_translations_strings_partial_update
    intent: Update individual return portal strings
    question: How do I change just one text string on a returns portal without replacing the whole translation?
  phrasing_ops: 5
  slug: parcellab-return-configuration-set-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Register customer returns from an order or directly, choose return options, submit, add labels, record receipt, and cancel or close returns through mutations.
  name: parcelLab Return Registration API
  phrasing_intents:
  - id: returns_return_registrations_list
    intent: List return registrations
    question: Which return requests have customers filed in my account?
  - id: returns_return_registrations_create
    intent: Register a customer return
    question: How do I register a customer return so they can send a parcel back?
  - id: returns_return_registrations_retrieve
    intent: Get a return registration
    question: What are the details of one return registration?
  - id: returns_return_registrations_update
    intent: Replace a return registration
    question: How do I overwrite a return registration's customer address and refund method?
  - id: returns_return_registrations_partial_update
    intent: Update a return registration
    question: How do I change the status of a return registration I already created?
  - id: returns_return_registrations_add_label_create
    intent: Add another label to a return
    question: How do I add a second label to a return registration?
  - id: returns_return_registrations_article_info_retrieve
    intent: Get the article rules for a return
    question: What article rules apply to a return registration?
  - id: returns_return_registrations_article_info_partial_update
    intent: Set return items on a return
    question: How do I list the items a customer wants to return?
  phrasing_ops: 19
  slug: parcellab-return-registration-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Get size recommendations and fit information for articles, for display on product detail pages.
  name: parcelLab Size Recommender API
  phrasing_intents:
  - id: size_recommender_articles_retrieve
    intent: List articles with fit information
    question: Which products have size fit information available?
  - id: size_recommender_recommendation_retrieve
    intent: Get a size recommendation for a product
    question: What size should a customer order for a specific product?
  - id: size_recommender_recommendation_by_article_retrieve
    intent: Get a size recommendation for one article
    question: What size does the AI recommend for a single article?
  phrasing_ops: 3
  slug: parcellab-size-recommender-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Retrieve survey definitions and themes, and read or submit survey answers.
  name: parcelLab Survey API
  phrasing_intents:
  - id: survey_survey_retrieve
    intent: Get a survey
    question: How do I fetch the questions and settings of a survey?
  - id: survey_survey_answer_retrieve
    intent: Get a survey response
    question: How do I read the answers a customer gave to a survey?
  - id: survey_survey_answer_create
    intent: Submit a survey response
    question: How do I submit a customer's answers to a survey?
  - id: survey_survey_themes_retrieve
    intent: List survey themes
    question: What common themes are available for surveys?
  phrasing_ops: 4
  slug: parcellab-survey-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Create, edit, and publish Returns Portal themes, including their assets and custom assets.
  name: parcelLab Theme API
  phrasing_intents:
  - id: returns_themes_list
    intent: List return themes
    question: Which return themes are available for my account?
  - id: returns_themes_create
    intent: Create a return theme
    question: How do I create a new return theme?
  - id: returns_themes_retrieve
    intent: Get a return theme
    question: What does a specific return theme contain?
  - id: returns_themes_update
    intent: Replace a return theme
    question: How do I overwrite a return theme's name and description?
  - id: returns_themes_partial_update
    intent: Change fields of a return theme
    question: Can I rename a return theme without resending everything?
  - id: returns_themes_assets_list
    intent: List a return theme's assets
    question: What files make up a return theme?
  - id: returns_themes_assets_retrieve
    intent: Get a return theme asset
    question: How do I read one file inside a return theme?
  - id: returns_themes_assets_update
    intent: Create or replace a return theme asset
    question: How do I upload a new file into a return theme?
  phrasing_ops: 11
  slug: parcellab-theme-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Read a Returns Portal translation and set individual translation strings by key.
  name: parcelLab Translation API
  phrasing_intents:
  - id: returns_translations_retrieve
    intent: Read a return portal translation
    question: How do I read the custom strings of a Returns Portal v2 translation?
  - id: returns_translations_strings_partial_update
    intent: Set individual return portal strings
    question: How do I change just one custom string on a Returns Portal translation?
  phrasing_ops: 2
  slug: parcellab-translation-api
- baseURL: https://api.parcellab.com
  baseurl_source: declared
  description: Check whether an unused voucher is available, without returning or reserving a code.
  name: parcelLab Voucher API
  phrasing_intents:
  - id: vouchers_availability_retrieve
    intent: Check whether a voucher is available
    question: Is a particular voucher still unused and available?
  phrasing_ops: 1
  slug: parcellab-voucher-api
- description: Evaluate campaign targeting and redirect analytics events.
  name: parcelLab Campaigns API
  slug: parcellab-campaigns-api
- description: Create, update, and inspect orders and their trackings.
  name: parcelLab Orders API
  slug: parcellab-orders-api
- description: Return registrations, configurations, and document templates.
  name: parcelLab Returns API
  slug: parcellab-returns-api
- description: Retrieve survey definitions and submit responses.
  name: parcelLab Surveys API
  slug: parcellab-surveys-api
arazzos:
- description: Create a return registration and immediately read it back by external id.
  name: parcelLab Create and Fetch Return
  slug: parcellab-create-and-fetch-return-workflow
- description: Evaluate campaign targeting for a tracking, then record a redirect analytics event.
  name: parcelLab Evaluate Campaign and Log Redirect
  slug: parcellab-evaluate-campaign-and-redirect-workflow
- description: List return registrations for an account, then fetch the first one in detail.
  name: parcelLab List and Get Return
  slug: parcellab-list-and-get-return-workflow
- description: Get a pre-checkout delivery prediction, then create the order it describes.
  name: parcelLab Predict Delivery and Create Order
  slug: parcellab-predict-then-create-order-workflow
- description: Find a nearby drop-off point, then open a return registration for the order.
  name: parcelLab PUDO Lookup and Register Return
  slug: parcellab-pudo-lookup-and-register-return-workflow
- description: Create a return registration, then submit a survey response tied to it.
  name: parcelLab Register Return and Collect Survey
  slug: parcellab-register-return-and-survey-workflow
- description: Resolve a return configuration for an account, then register a return with it.
  name: parcelLab Resolve Config and Register Return
  slug: parcellab-resolve-config-and-register-return-workflow
- description: Push a warehouse or shop event into the timeline, then refresh the order status.
  name: parcelLab Send Event and Refresh Status
  slug: parcellab-send-event-and-refresh-workflow
- description: Load a survey, fetch its prefilled answers for a reference, then submit a response.
  name: parcelLab Survey Fetch and Submit
  slug: parcellab-survey-fetch-and-submit-workflow
- description: Read an order's tracking status, then evaluate a campaign for that tracking.
  name: parcelLab Track and Target Campaign
  slug: parcellab-track-and-target-campaign-workflow
- description: Create or update an order, then retrieve its latest tracking and checkpoints.
  name: parcelLab Create Order and Track
  slug: parcellab-upsert-order-and-track-workflow
artifact_total: 161
asyncapis:
- description: ''
  name: Parcellab Webhooks
  slug: parcellab-webhooks
collections:
- collection_type: postman
  name: parcelLab API
  slug: postman-parcellab
- collection_type: open
  name: parcelLab Campaigns API
  slug: open-parcellab-campaigns-api
- collection_type: open
  name: parcelLab Campaigns Events API
  slug: open-parcellab-events-api
- collection_type: open
  name: parcelLab Campaigns Orders API
  slug: open-parcellab-orders-api
- collection_type: open
  name: parcelLab Campaigns Place Info API
  slug: open-parcellab-place-info-api
- collection_type: open
  name: parcelLab Campaigns Promise API
  slug: open-parcellab-promise-api
- collection_type: open
  name: parcelLab Campaigns Returns API
  slug: open-parcellab-returns-api
- collection_type: open
  name: parcelLab Campaigns Surveys API
  slug: open-parcellab-surveys-api
- collection_type: open
  name: parcelLab API
  slug: open-parcellab
common:
- group: design
  href: https://artifacts.apis.io/parcellab/json-ld/parcellab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parcellab-context.jsonld
- group: design
  href: https://artifacts.apis.io/parcellab/conventions/parcellab-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/parcellab-conventions.yml
- group: design
  href: https://artifacts.apis.io/parcellab/conventions/parcellab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parcellab-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.parcellab.com/docs/platform/security-compliance/certifications
- group: auth
  href: https://artifacts.apis.io/parcellab/security/parcellab-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parcellab-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parcellab/scopes/parcellab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parcellab-scopes.yml
- group: design
  href: https://artifacts.apis.io/parcellab/lifecycle/parcellab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parcellab-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/parcellab/mcp/parcellab-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parcellab-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/parcellab/asyncapi/parcellab-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parcellab-webhooks.yml
- group: other
  href: https://artifacts.apis.io/parcellab/overlays/parcellab-agents-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/parcellab-agents-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/parcellab/well-known/parcellab-go-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parcellab-go-security.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parcellab.com/legal-notice/
- group: design
  href: https://artifacts.apis.io/parcellab/rules/parcellab-rules.yml
  title: ''
  type: Spectral
  url: rules/parcellab-rules.yml
- group: design
  href: https://artifacts.apis.io/parcellab/rules/parcellab-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/parcellab-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/parcellab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parcellab/data-model/parcellab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parcellab-data-model.yml
- group: operate
  href: https://artifacts.apis.io/parcellab/changelog/parcellab-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parcellab-changelog.yml
- group: auth
  href: https://artifacts.apis.io/parcellab/security/parcellab-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/parcellab-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/parcellab/errors/parcellab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parcellab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parcellab/conformance/parcellab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parcellab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parcellab/llms/parcellab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcellab-llms.txt
- group: auth
  href: https://artifacts.apis.io/parcellab/well-known/parcellab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parcellab-security.txt
- group: agent
  href: https://artifacts.apis.io/parcellab/well-known/parcellab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parcellab-well-known.yml
- group: other
  href: https://artifacts.apis.io/parcellab/hosts/parcellab-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parcellab-hosts.yml
- group: build
  href: https://artifacts.apis.io/parcellab/integrations/parcellab-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parcellab-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parcellab/vendors/parcellab-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parcellab-vendors.yml
- group: build
  href: https://artifacts.apis.io/parcellab/packages/parcellab-packages.yml
  title: ''
  type: Packages
  url: packages/parcellab-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parcellab.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://parcellab.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://parcellab.com/whats-new/
- group: other
  href: https://artifacts.apis.io/parcellab/capabilities/parcellab-capability-edges.yml
  title: parcelLab Business Capability Map
  type: X-CapabilityMap
  url: capabilities/parcellab-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/parcelLab/parcellab-mcp-server/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/parcelLab/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/parcelLab/.github/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/parcellab/agentic-access/parcellab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parcellab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parcellab/security/parcellab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parcellab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parcellab/security/parcellab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcellab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parcellab/authentication/parcellab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parcellab-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/parcellab/overview
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-create-and-fetch-return-workflow.yml
  title: parcelLab Create and Fetch Return
  type: Arazzo
  url: arazzo/parcellab-create-and-fetch-return-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-evaluate-campaign-and-redirect-workflow.yml
  title: parcelLab Evaluate Campaign and Log Redirect
  type: Arazzo
  url: arazzo/parcellab-evaluate-campaign-and-redirect-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-list-and-get-return-workflow.yml
  title: parcelLab List and Get Return
  type: Arazzo
  url: arazzo/parcellab-list-and-get-return-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-predict-then-create-order-workflow.yml
  title: parcelLab Predict Delivery and Create Order
  type: Arazzo
  url: arazzo/parcellab-predict-then-create-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-pudo-lookup-and-register-return-workflow.yml
  title: parcelLab PUDO Lookup and Register Return
  type: Arazzo
  url: arazzo/parcellab-pudo-lookup-and-register-return-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-register-return-and-survey-workflow.yml
  title: parcelLab Register Return and Collect Survey
  type: Arazzo
  url: arazzo/parcellab-register-return-and-survey-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-resolve-config-and-register-return-workflow.yml
  title: parcelLab Resolve Config and Register Return
  type: Arazzo
  url: arazzo/parcellab-resolve-config-and-register-return-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-send-event-and-refresh-workflow.yml
  title: parcelLab Send Event and Refresh Status
  type: Arazzo
  url: arazzo/parcellab-send-event-and-refresh-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-survey-fetch-and-submit-workflow.yml
  title: parcelLab Survey Fetch and Submit
  type: Arazzo
  url: arazzo/parcellab-survey-fetch-and-submit-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-track-and-target-campaign-workflow.yml
  title: parcelLab Track and Target Campaign
  type: Arazzo
  url: arazzo/parcellab-track-and-target-campaign-workflow.yml
- group: design
  href: https://artifacts.apis.io/parcellab/arazzo/parcellab-upsert-order-and-track-workflow.yml
  title: parcelLab Create Order and Track
  type: Arazzo
  url: arazzo/parcellab-upsert-order-and-track-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://parcellab.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parcellab.com/docs/developers/readme
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parcellab.com/docs/readme
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parcellab.com/docs/onboarding
- group: auth
  title: ''
  type: Authentication
  url: https://docs.parcellab.com/docs/developers/getting-started/authentication
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parcellab.com/docs/developers/getting-started/api-reference
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.parcellab.com/docs/developers/getting-started/error-codes
- group: start
  title: ''
  type: Signup
  url: https://app.parcellab.com/signin
- group: start
  title: ''
  type: Console
  url: https://app.parcellab.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parcellab.com
- group: commercial
  title: ''
  type: Pricing
  url: https://parcellab.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://parcellab.com/blog/
- group: company
  title: ''
  type: Careers
  url: https://parcellab.com/careers
- group: operate
  title: ''
  type: Support
  url: https://parcellab.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parcelLab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parcellab
- group: auth
  title: ''
  type: SecurityCompliance
  url: https://docs.parcellab.com/docs/platform/security-compliance
- group: other
  title: ''
  type: SingleSignOn
  url: https://docs.parcellab.com/docs/platform/security-compliance/single-sign-on
- group: other
  title: ''
  type: DataRetentionPolicy
  url: https://docs.parcellab.com/docs/platform/security-compliance/data-retention-policy
- group: build
  title: ''
  type: SDKs
  url: https://github.com/parcelLab/parcelLab-js-plugin
- group: build
  title: ''
  type: SDKs
  url: https://github.com/parcelLab/js-plugin-utils
- group: build
  title: ''
  type: SDKs
  url: https://github.com/parcelLab/regionIdentifier
- group: build
  title: ''
  type: SDKs
  url: https://github.com/parcelLab/parcellab-embedded-ui-snippets
- group: build
  title: ''
  type: AgentSDK
  url: https://github.com/parcelLab/parcellab-mcp-server
- group: commercial
  href: https://artifacts.apis.io/parcellab/plans/parcellab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parcellab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parcellab/rate-limits/parcellab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parcellab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parcellab/finops/parcellab-finops.yml
  title: ''
  type: FinOps
  url: finops/parcellab-finops.yml
- group: design
  href: https://artifacts.apis.io/parcellab/rules/parcellab-rules.yml
  title: ''
  type: SpectralRules
  url: rules/parcellab-rules.yml
- group: design
  href: https://artifacts.apis.io/parcellab/vocabulary/parcellab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parcellab-vocabulary.yml
- group: other
  title: ''
  type: Offices
  url: ''
- group: agent
  title: ''
  type: MCPServer
  url: https://agents.parcellab.com/mcp/
- group: agent
  title: ''
  type: MCPServer
  url: https://agents.parcellab.com/admin/mcp/
- group: agent
  href: https://artifacts.apis.io/parcellab/mcp/parcellab-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/parcellab-hosted-mcp.yml
- group: auth
  title: ''
  type: OAuthProtectedResource
  url: https://agents.parcellab.com/.well-known/oauth-protected-resource
- group: auth
  title: ''
  type: OAuthAuthorizationServer
  url: https://agents.parcellab.com/.well-known/oauth-authorization-server
- group: docs
  title: ''
  type: Documentation
  url: https://product-api.parcellab.com/v4/docs/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/parcellab/retailer-integration-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://product-api.parcellab.com/.well-known/agent-skills/index.json
- group: design
  title: Webhook reference
  type: Webhooks
  url: https://docs.parcellab.com/docs/developers/v2/data-elements/get-status-updates/webhooks
- group: other
  title: ''
  type: Subprocessors
  url: https://parcellab.com/sub-processors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://parcellab.com/privacy-policy/
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://parcellab.com/dpa/
- group: agent
  title: Documentation index
  type: LLMsTxt
  url: https://docs.parcellab.com/docs/llms.txt
- group: agent
  title: parcelLab v4 integration skill
  type: AgentSkills
  url: https://docs.parcellab.com/docs/developers/getting-started/integration-skill
created: '2026-05-25'
description: parcelLab is a Munich-headquartered post-purchase experience platform (parcelLab GmbH) used by retailers including IKEA, Hugo Boss, Dyson, Puma, and John Lewis to turn delivery and returns into a branded, revenue-generating part of the customer journey. The platform spans four modules — Convert (pre-checkout delivery promise), Engage (multichannel post-purchase communications), Retain (Returns Portal and returns experience), and Insights (analytics, benchmarking, control tower) — layered with AI agents (WISMO/R, Insights, Fraud & Abuse) and exposed through the v4 REST API at https://api.parcellab.com, with EU and US regional hosts. The API accepts parcelLab API tokens or OAuth bearer tokens, and its Agents API runs agents asynchronously in threads that can be continued. Two hosted MCP servers, one for shopper workflows and one for account configuration, use OAuth 2.1. Tracking events are delivered by webhook, with a CloudEvents option.
examples:
- key_count: 2
  name: parcelLab Create Return Registration Example
  slug: parcellab-create-return-registration-example
- key_count: 2
  name: parcelLab Get Order Info Example
  slug: parcellab-get-order-info-example
- key_count: 2
  name: parcelLab Order Mutation Response Example
  slug: parcellab-order-mutation-response-example
- key_count: 2
  name: parcelLab Predict Delivery Example
  slug: parcellab-predict-delivery-example
- key_count: 2
  name: parcelLab Pudo Lookup Example
  slug: parcellab-pudo-lookup-example
- key_count: 1
  name: parcelLab Upsert Order Example
  slug: parcellab-upsert-order-example
- key_count: 7
  name: parcelLab Webhook Cloudevent Example
  slug: parcellab-webhook-cloudevent-example
- key_count: 6
  name: parcelLab Webhook Event Example
  slug: parcellab-webhook-event-example
features:
- description: Pre-checkout delivery date prediction (Promise API) to drive cart conversion.
  name: Delivery Promise
- description: Idempotent v4 Orders API with mutations to add/cancel trackings or amend line items.
  name: Order & Tracking Ingestion
- description: Integrations with 450+ carriers worldwide via direct carrier interfaces.
  name: Carrier Network
- description: Branded self-service returns portal with refund options, exchanges, retention offers, split returns, and claims.
  name: Returns Portal
- description: Email, SMS, Push, Webhook, and Order Status Page delivery of branded post-purchase messages.
  name: Multichannel Communications
- description: Native Apple Wallet passes for order tracking.
  name: Apple Wallet Tracking
- description: WISMO/R Agent, Insights Agent, and Fraud & Abuse Insights powered by ML over post-purchase data.
  name: AI Agents
- description: Trackings Insights, Communication Insights, Control Tower, Logistics Analysis, and Benchmarking dashboards.
  name: Insights & Benchmarking
- description: Embedded surveys and NPS feedback tied to deliveries or return registrations.
  name: Surveys & NPS
- description: Hosted Model Context Protocol server (agents.parcellab.com/mcp/) for agentic order tracking and return registration workflows.
  name: MCP Server
finops:
- has_sources: true
  method: generated
  name: parcelLab Finops
  primary_unit: ''
  service_category: Post-Purchase Experience SaaS
  slug: parcellab-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parcellab.png
integrations:
- description: Native Shopify integration for tracking, communications, and returns.
  name: Shopify
- description: Webhook extension for Magento 2 storefronts.
  name: Magento 2
- description: Embedded Order Status Page for Shopware shops.
  name: Shopware
- description: Route post-purchase email through Klaviyo journeys.
  name: Klaviyo
- description: Route post-purchase SMS through Postscript.
  name: Postscript
- description: Customer service ticket sidebar with parcelLab tracking data.
  name: Zendesk
- description: Helpdesk widget displaying order and tracking data.
  name: Gorgias
- description: Helpdesk app for parcelLab delivery context.
  name: Kustomer
- description: Customer Service Integration surfacing parcelLab data in SFSC.
  name: Salesforce Service Cloud
- description: Unified cross-border returns experience.
  name: Global-e
- description: Native order tracking passes in Apple Wallet.
  name: Apple Wallet
- description: List non-returnable items directly from the Returns Portal onto Poshmark.
  name: Poshmark
json_schemas:
- name: parcelLab Address
  property_count: 9
  slug: parcellab-address
- name: ContentBlocksResponse
  property_count: 10
  slug: parcellab-content-blocks-response
- name: CustomerPortalRead
  property_count: 6
  slug: parcellab-customer-portal-read
- name: EventSchemaRootModel
  property_count: 0
  slug: parcellab-event-schema-root-model-request
- name: IngressInput
  property_count: 3
  slug: parcellab-ingress-input-request
- name: IngressOutput
  property_count: 0
  slug: parcellab-ingress-output
- name: parcelLab Line Item
  property_count: 7
  slug: parcellab-line-item
- name: OrderDetails
  property_count: 37
  slug: parcellab-order-details
- name: OrderInfo
  property_count: 8
  slug: parcellab-order-info
- name: OrderRequest
  property_count: 35
  slug: parcellab-order-request
- name: Order
  property_count: 36
  slug: parcellab-order
- name: OrderStatusPageThemePublicRequest
  property_count: 5
  slug: parcellab-order-status-page-theme-public-request
- name: OrderStatusPageThemePublic
  property_count: 10
  slug: parcellab-order-status-page-theme-public
- name: OSPPluginOutput
  property_count: 2
  slug: parcellab-ospplugin-output
- name: PaginatedOrderList
  property_count: 3
  slug: parcellab-paginated-order-list
- name: PaginatedOrderStatusPageThemePublicList
  property_count: 4
  slug: parcellab-paginated-order-status-page-theme-public-list
- name: PaginatedPlaceInfoList
  property_count: 3
  slug: parcellab-paginated-place-info-list
- name: PaginatedReturnConfigurationList
  property_count: 4
  slug: parcellab-paginated-return-configuration-list
- name: PaginatedReturnDocumentTemplateList
  property_count: 4
  slug: parcellab-paginated-return-document-template-list
- name: PaginatedReturnThemeList
  property_count: 4
  slug: parcellab-paginated-return-theme-list
- name: PatchedOrderRequest
  property_count: 35
  slug: parcellab-patched-order-request
- name: PatchedOrderStatusPageThemePublicRequest
  property_count: 5
  slug: parcellab-patched-order-status-page-theme-public-request
- name: PatchedReturnRegistrationRequest
  property_count: 36
  slug: parcellab-patched-return-registration-request
- name: PatchedReturnThemeRequest
  property_count: 6
  slug: parcellab-patched-return-theme-request
- name: PatchedTranslationStringsUpdateRequest
  property_count: 1
  slug: parcellab-patched-translation-strings-update-request
- name: PlaceInfoLookupRequest
  property_count: 6
  slug: parcellab-place-info-lookup-request-request
- name: PlaceInfoLookupResponseItem
  property_count: 19
  slug: parcellab-place-info-lookup-response-item
- name: PlaceInfo
  property_count: 19
  slug: parcellab-place-info
- name: PredictionResponse
  property_count: 4
  slug: parcellab-prediction-response
- name: parcelLab Promise Prediction
  property_count: 3
  slug: parcellab-promise-prediction
- name: PublicAgentExecuteRequest
  property_count: 3
  slug: parcellab-public-agent-execute-request
- name: PublicAgentThreadResponse
  property_count: 3
  slug: parcellab-public-agent-thread-response
- name: Place Info Insert
  property_count: 14
  slug: parcellab-public-place-info-insert-request-request
- name: PublicSimpleAgentThreadDetail
  property_count: 19
  slug: parcellab-public-simple-agent-thread-detail
- name: PublicSurvey
  property_count: 9
  slug: parcellab-public-survey
- name: ReceiveStatus
  property_count: 7
  slug: parcellab-receive-status
- name: ReturnConfiguration
  property_count: 8
  slug: parcellab-return-configuration
- name: ReturnRegistrationRequest
  property_count: 36
  slug: parcellab-return-registration-request
- name: ReturnRegistrationReturnability
  property_count: 7
  slug: parcellab-return-registration-returnability
- name: ReturnRegistration
  property_count: 49
  slug: parcellab-return-registration
- name: ReturnStatusSummary
  property_count: 6
  slug: parcellab-return-status-summary
- name: ReturnThemeRequest
  property_count: 6
  slug: parcellab-return-theme-request
- name: ReturnTheme
  property_count: 11
  slug: parcellab-return-theme
- name: ReturnThemeWriteResponse
  property_count: 12
  slug: parcellab-return-theme-write-response
- name: ReturnTranslation
  property_count: 6
  slug: parcellab-return-translation
- name: SizeRecommenderArticleSummaryList
  property_count: 0
  slug: parcellab-size-recommender-article-summary-list
- name: SizeRecommenderRecommendation
  property_count: 14
  slug: parcellab-size-recommender-recommendation
- name: SurveyResponseRequest
  property_count: 4
  slug: parcellab-survey-response-request
- name: SurveyResponseResponse
  property_count: 2
  slug: parcellab-survey-response-response
- name: SurveyThemeResponse
  property_count: 1
  slug: parcellab-survey-theme-response
- name: ThemeAssetContent
  property_count: 2
  slug: parcellab-theme-asset-content
- name: ThemeAssetListItem
  property_count: 4
  slug: parcellab-theme-asset-list-item
- name: parcelLab Tracking
  property_count: 6
  slug: parcellab-tracking
- name: TranslationStringsUpdate
  property_count: 1
  slug: parcellab-translation-strings-update
- name: VoucherAvailability
  property_count: 1
  slug: parcellab-voucher-availability
- name: parcelLab webhook JSON schema
  property_count: 6
  slug: parcellab-webhook-payload
json_structures:
- name: parcelLab Order Structure
  property_count: 10
  slug: parcellab-order-structure
- name: parcelLab Return Registration Structure
  property_count: 12
  slug: parcellab-return-registration-structure
jsonld:
- class_count: 120
  name: Parcellab Context
  property_count: 379
  slug: parcellab-context
layout: provider
mcp_servers:
- description: Hosted shopper MCP server (OAuth 2.1 with PKCE and dynamic client registration)
  name: parcelLab MCP Server
  slug: https-agents-parcellab-com-mcp
- description: Hosted account-configuration MCP server (OAuth)
  name: parcelLab MCP Server
  slug: https-agents-parcellab-com-admin-mcp
modified: '2026-12-24'
name: parcelLab
nav: Providers
network: true
overview: 'parcelLab publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Events API, Place Info API, Promise API, and 18 more. Tagged areas include Post-Purchase, E-Commerce, Tracking, Returns, and Shipping.


  The parcelLab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  parcelLab''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, signup flow, developer console, and 86 more developer resources.'
plans:
- name: parcelLab Plans Pricing
  plan_count: 4
  slug: parcellab-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: parcelLab Rate Limits
  slug: parcellab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: parcelLab — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: parcellab-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: parcelLab API Rules
  rule_count: 59
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 11
  slug: parcellab-rules
scopes:
- name: parcelLab Scopes
  scope_count: 16
  slug: parcellab-scopes
  summary_line: 16 scopes
score:
  band: exemplar
  composite: 79.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 15.1
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 67.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.99
  coverage:
    artifact_dirs: 47
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.3
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 80.2
    discoverability: 86.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/parcellab/parcellab-2026-06-20T191411.png
security:
- kind: authentication
  name: parcelLab Authentication
  slug: parcellab-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: parcelLab Domain Security
  slug: parcellab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: parcelLab Vulnerability Disclosure
  slug: parcellab-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: parcelLab Trust Center
  slug: parcellab-trust-center
  summary_line: SOC 2 Type II, HIPAA, ePrivacy Seal
skill_count: 6
skills:
- name: parcellab-order-create-and-track
  slug: parcellab-order-create-and-track
  url: https://artifacts.apis.io/parcellab/skills/parcellab-order-create-and-track.md
- name: parcellab-return-registration-submit
  slug: parcellab-return-registration-submit
  url: https://artifacts.apis.io/parcellab/skills/parcellab-return-registration-submit.md
- name: parcellab-start-agent-execution
  slug: parcellab-start-agent-execution
  url: https://artifacts.apis.io/parcellab/skills/parcellab-start-agent-execution.md
- name: parcellab-v4-integration
  slug: parcellab-v4-integration
  url: https://artifacts.apis.io/parcellab/skills/parcellab-v4-integration.md
- name: returns-theme-customization
  slug: returns-theme-customization
  url: https://artifacts.apis.io/parcellab/skills/returns-theme-customization.md
- name: track-order-status-page-theme-customization
  slug: track-order-status-page-theme-customization
  url: https://artifacts.apis.io/parcellab/skills/track-order-status-page-theme-customization.md
slug: parcellab
solutions:
- description: Pre-checkout delivery promise module.
  name: Convert
- description: Multichannel post-purchase communication module.
  name: Engage
- description: Returns Portal and returns experience module.
  name: Retain
- description: Analytics, benchmarking, and control tower module.
  name: Insights
- description: Add-on autonomous agents for WISMO/R, insights, and fraud.
  name: AI Agents
tags:
- Post-Purchase
- E-Commerce
- Tracking
- Returns
- Shipping
- Delivery
- Customer Experience
- Logistics
- Communications
- Germany
use_cases:
- description: Cut "Where Is My Order" support contacts by proactively communicating tracking updates.
  name: WISMO Reduction
- description: Convert returns into exchanges, store credit, or retention offers to keep revenue.
  name: Returns as Retention
- description: Display a delivery promise at checkout to reduce abandonment.
  name: Cart Conversion
- description: Provide customs handling and Global-e integration for unified cross-border returns.
  name: Cross-Border Returns
- description: Compare lead-times, exceptions, and on-time rates across the carrier portfolio.
  name: Carrier Performance Benchmarking
- description: Embed branded campaigns and product recommendations in delivery communications.
  name: Marketing in the Delivery Window
website: https://parcellab.com
---
