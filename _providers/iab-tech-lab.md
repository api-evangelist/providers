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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: OpenRTB is the real-time bidding protocol between ad exchanges and bidders. IAB Tech Lab publishes the 2.x specification (current release 2.6-202606) with a Protocol Buffers definition (package com.ia
  name: OpenRTB 2.x Protocol
  slug: openrtb
- description: Advertising Common Object Model (AdCOM) 1.0 is the shared object layer beneath OpenRTB 3.0, OpenDirect and the Ad Management API — media (ads, assets), placement, context (site, app, user, device, geo
  name: AdCOM Protobuf
  slug: adcom
- description: The Agentic Real-Time Framework (ARTF) 1.0 defines gRPC extension points an exchange calls during an auction so that agents can mutate the bidstream. The RTBExtensionPoint service (package com.iabtech
  name: Agentic RTB Framework gRPC
  slug: agentic-rtb-framework
- description: Video Ad Serving Template (VAST) is the XML contract between video players and ad servers; VMAP (Video Multiple Ad Playlist) schedules ad breaks around content. IAB Tech Lab publishes XML Schema defin
  name: VAST and VMAP Schemas
  slug: vast
- description: 'IAB Tech Lab''s hosted, subscription API for aggregated supply-chain data: crawled and validated ads.txt, app-ads.txt and sellers.json files, plus the Transparency Center''s compliance and identifier re'
  name: Supply Chain API
  slug: supply-chain-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The A2a API from IAB Tech Lab — 1 operation(s) for a2a.
  name: IAB Tech Lab A2a API
  phrasing_intents:
  - id: a2aMessageSend
    intent: Send an agent-to-agent JSON-RPC message
    question: How do I send a JSON-RPC message between buyer and seller agents?
  phrasing_ops: 1
  slug: iab-tech-lab-a2a-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Accounts API from IAB Tech Lab — 2 operation(s) for accounts.
  name: IAB Tech Lab Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts
    question: Which accounts does my organization own?
  - id: postAccounts
    intent: Create an account
    question: How do I add a new account to my organization?
  - id: getAccountsByAccountId
    intent: Get an account
    question: How do I look up one account by its ID?
  phrasing_ops: 3
  slug: iab-tech-lab-accounts-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: A2A agent discovery and trust management
  name: IAB Tech Lab Agent Registry API
  phrasing_intents:
  - id: agent_card__well_known_agent_json_get
    intent: Get the seller agent card
    question: What capabilities does this seller agent advertise for A2A discovery?
  - id: list_registered_agents_registry_agents_get
    intent: List agents in the local registry
    question: Which buyer and seller agents are registered locally?
  - id: get_registered_agent_registry_agents__agent_id__get
    intent: Get a registered agent's details
    question: What are the details of a specific registered agent?
  - id: remove_registered_agent_registry_agents__agent_id__delete
    intent: Remove an agent from the registry
    question: How do I unregister an agent from the local registry?
  - id: discover_agent_registry_agents_discover_post
    intent: Discover and register an agent by URL
    question: How do I find an agent by its URL and verify it?
  - id: update_agent_trust_registry_agents__agent_id__trust_put
    intent: Update an agent's trust status
    question: How do I approve or block an agent in the registry?
  phrasing_ops: 6
  slug: iab-tech-lab-agent-registry-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Human-in-the-loop approval workflow
  name: IAB Tech Lab Approvals API
  phrasing_intents:
  - id: list_pending_approvals_approvals_get
    intent: List pending approvals
    question: Which approval requests are still waiting for a decision?
  - id: get_approval_approvals__approval_id__get
    intent: Get an approval request
    question: What is the status of a specific approval request?
  - id: decide_approval_approvals__approval_id__decide_post
    intent: Approve or decline an approval request
    question: How do I approve an advertiser's deal request?
  - id: resume_flow_approvals__approval_id__resume_post
    intent: Resume an approval flow after a decision
    question: What happens to a deal after I decide on an approval request?
  phrasing_ops: 4
  slug: iab-tech-lab-approvals-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Assignments API from IAB Tech Lab — 3 operation(s) for assignments.
  name: IAB Tech Lab Assignments API
  phrasing_intents:
  - id: getAccountsByAccountIdAssignments
    intent: List line assignments for an account
    question: Which line items are running on my account?
  - id: postAccountsByAccountIdAssignments
    intent: Add a line item assignment
    question: How do I add a creative to a line item on my account?
  - id: getAccountsByAccountIdAssignmentsByAssignmentId
    intent: Get one line assignment
    question: What status is a specific assignment on my account?
  - id: putAccountsByAccountIdAssignmentsByAssignmentId
    intent: Update an OpenDirect assignment
    question: How do I change the start date of a programmatic deal assignment?
  - id: deleteAccountsByAccountIdAssignmentsByAssignmentId
    intent: Delete a line assignment
    question: Can I remove an assignment that hasn't served any impressions?
  - id: putAccountsByAccountIdAssignments{assignmentId}?disable
    intent: Deactivate an assignment
    question: How do I pause a line item without deleting it?
  phrasing_ops: 6
  slug: iab-tech-lab-assignments-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Audience API from IAB Tech Lab — 1 operation(s) for audience.
  name: IAB Tech Lab Audience API
  phrasing_intents:
  - id: agentic_audience_match_agentic_audience_match_post
    intent: Match an agentic audience reference
    question: How do I score a buyer's agentic audience reference against my seller?
  phrasing_ops: 1
  slug: iab-tech-lab-audience-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Order audit logs and operational reports
  name: IAB Tech Lab Audit API
  phrasing_intents:
  - id: get_orders_report_api_v1_orders_report_get
    intent: Summarize all order activity
    question: How many orders have been created, revised and executed across my account?
  - id: get_order_audit_api_v1_orders__order_id__audit_get
    intent: Audit an order's transitions
    question: Who changed an order and when, and how many times?
  phrasing_ops: 2
  slug: iab-tech-lab-audit-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: API key lifecycle management
  name: IAB Tech Lab Authentication API
  phrasing_intents:
  - id: list_api_keys_auth_api_keys_get
    intent: List API keys
    question: Which API keys have been issued to my buyers?
  - id: create_api_key_auth_api_keys_post
    intent: Create an API key for a buyer
    question: How do I issue a new API key to a buyer?
  - id: get_api_key_details_auth_api_keys__key_id__get
    intent: Get an API key's details
    question: What are the details of a specific API key?
  - id: revoke_api_key_auth_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I invalidate an API key a buyer no longer needs?
  phrasing_ops: 4
  slug: iab-tech-lab-authentication-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Campaign booking workflow lifecycle
  name: IAB Tech Lab Bookings API
  phrasing_intents:
  - id: create_booking_bookings_post
    intent: Start a booking workflow
    question: How do I kick off a new booking workflow for a campaign brief?
  - id: list_bookings_bookings_get
    intent: List booking jobs
    question: Which booking jobs have I started?
  - id: get_booking_status_bookings__job_id__get
    intent: Check a booking workflow's status
    question: Has my booking job finished yet?
  - id: approve_recommendations_bookings__job_id__approve_post
    intent: Approve selected recommendations
    question: How do I approve only the products I want to book?
  - id: approve_all_recommendations_bookings__job_id__approve_all_post
    intent: Approve all recommendations
    question: Can I approve every recommendation in a booking at once?
  phrasing_ops: 5
  slug: iab-tech-lab-bookings-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Batch deal create/update/cancel
  name: IAB Tech Lab Bulk Operations API
  phrasing_intents:
  - id: bulk_deal_operations_api_v1_deals_bulk_post
    intent: Create, update or cancel several deals at once
    question: How do I create several deals in one request?
  phrasing_ops: 1
  slug: iab-tech-lab-bulk-operations-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Buyer Orders API from IAB Tech Lab — 2 operation(s) for buyer orders.
  name: IAB Tech Lab Buyer Orders API
  phrasing_intents:
  - id: list_buyer_orders_api_v1_buyer_orders_get
    intent: List my buyer orders
    question: Which orders have I placed as a buyer?
  - id: get_order_audit_api_v1_buyer_orders__order_id__audit_get
    intent: Get the audit trail of an order
    question: What status changes has one of my orders gone through?
  phrasing_ops: 2
  slug: iab-tech-lab-buyer-orders-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Change Requests API from IAB Tech Lab — 8 operation(s) for change requests.
  name: IAB Tech Lab Change Requests API
  phrasing_intents:
  - id: createChangeRequest
    intent: File a post-booking change request
    question: How do I submit a post-booking modification that changes the money on an existing booking?
  - id: list_change_requests_api_v1_change_requests_get
    intent: List change requests
    question: Which change requests have been made on an order?
  - id: getAccountsByAccountIdChangerequest
    intent: List an account's change requests
    question: What change requests belong to my account?
  - id: postAccountsByAccountIdChangerequest
    intent: Add a change request to an account
    question: Can I add a change request to an advertiser's account for one of its orders?
  - id: getAccountsByAccountIdChangerequestByChangerequestId
    intent: Get an account change request
    question: What are the details of one change request on my account?
  - id: putAccountsByAccountIdChangerequestByChangerequestId
    intent: Update an account change request
    question: Can I update a change request I already filed on an account?
  - id: deleteAccountsByAccountIdChangerequestByChangerequestId
    intent: Delete an account change request
    question: Can I delete a change request on my account?
  - id: putAccountsByAccountIdChangerequest{changerequestId}?approve
    intent: Approve an account change request
    question: How do I approve a change request on my account?
  phrasing_ops: 12
  slug: iab-tech-lab-change-requests-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Change Requests Lines API from IAB Tech Lab — 2 operation(s) for change requests lines.
  name: IAB Tech Lab Change Requests Lines API
  phrasing_intents:
  - id: getAccountsByAccountIdChangerequestByChangerequestIdLines
    intent: List lines in a change request
    question: What lines are in a publisher's change request?
  - id: postAccountsByAccountIdChangerequestByChangerequestIdLines
    intent: Add a line to a change request
    question: How do I add a line to a publisher's change request?
  - id: getAccountsByAccountIdChangerequestByChangerequestIdLinesByLineId
    intent: Get a line in a change request
    question: What are the details of one line in a change request?
  - id: putAccountsByAccountIdChangerequestByChangerequestIdLinesByLineId
    intent: Update a line in a change request
    question: Can I edit a line that's still pending in a change request?
  - id: deleteAccountsByAccountIdChangerequestByChangerequestIdLinesByLineId
    intent: Delete a line from a change request
    question: How do I remove a line from a change request?
  phrasing_ops: 5
  slug: iab-tech-lab-change-requests-lines-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Health check and API root
  name: IAB Tech Lab Core API
  phrasing_intents:
  - id: root__get
    intent: Get the API root
    question: What is the root of the Ad Seller System API?
  - id: health_health_get
    intent: Check the Ad Seller System health
    question: Is the Ad Seller System up and running?
  - id: get_inventory_sync_status_api_v1_inventory_sync_status_get
    intent: Check the inventory sync scheduler
    question: Is the periodic inventory sync running?
  - id: trigger_inventory_sync_api_v1_inventory_sync_trigger_post
    intent: Trigger an inventory sync
    question: How do I force a sync of my inventory now?
  - id: get_sync_watermark_api_v1_inventory_sync_watermark_get
    intent: Get the last sync watermark
    question: What watermark did the last inventory sync use?
  phrasing_ops: 5
  slug: iab-tech-lab-core-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Creatives API from IAB Tech Lab — 2 operation(s) for creatives.
  name: IAB Tech Lab Creatives API
  phrasing_intents:
  - id: getAccountsByAccountIdCreatives
    intent: List creatives in an account
    question: Which creatives belong to my account?
  - id: postAccountsByAccountIdCreatives
    intent: Add a creative to an account
    question: How do I assign a creative to an account?
  - id: getAccountsByAccountIdCreativesByCreativeId
    intent: Get an account creative
    question: What are the details of one creative in my account?
  - id: putAccountsByAccountIdCreativesByCreativeId
    intent: Update an account creative
    question: Can I edit a creative already assigned to an account?
  - id: deleteAccountsByAccountIdCreativesByCreativeId
    intent: Delete an account creative
    question: Can I remove a creative from an account?
  phrasing_ops: 5
  slug: iab-tech-lab-creatives-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Curators API from IAB Tech Lab — 3 operation(s) for curators.
  name: IAB Tech Lab Curators API
  phrasing_intents:
  - id: list_curators_api_v1_curators_get
    intent: List curators who can create deals
    question: Which curators are registered to create deals against my inventory?
  - id: register_curator_api_v1_curators_post
    intent: Register a new curator
    question: How do I register a new curator so it can create deals?
  - id: get_curator_api_v1_curators__curator_id__get
    intent: Get a curator's details
    question: What are the details of a specific curator?
  - id: create_curated_deal_api_v1_deals_curated_post
    intent: Create a deal with a curator overlay
    question: How do I create a deal where a curator's fee is added on top of the publisher price?
  phrasing_ops: 4
  slug: iab-tech-lab-curators-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Quote-to-deal booking (IAB Deals API v1.0)
  name: IAB Tech Lab Deal Booking API
  phrasing_intents:
  - id: book_deal_api_v1_deals_post
    intent: Book a deal from a quote
    question: How do I turn a quote into a confirmed deal?
  - id: export_deals_api_v1_deals_export_get
    intent: Export deals for a DSP
    question: Can I pull my deals into a DSP in its native format?
  - id: get_deal_by_id_api_v1_deals__deal_id__get
    intent: Get a deal's status
    question: Has a proposed deal expired yet?
  - id: create_deal_from_template_api_v1_deals_from_template_post
    intent: Create a deal from template parameters
    question: Can I create a deal directly from a product and price instead of a quote?
  - id: push_deal_to_buyers_api_v1_deals_push_post
    intent: Push a deal to buyer endpoints
    question: How do I send deal terms to buyer DSPs over the IAB Deals API?
  - id: get_deal_buyer_status_api_v1_deals__deal_id__buyer_status_get
    intent: Check a buyer's acceptance of a deal
    question: Has the buyer accepted or rejected a deal I pushed?
  - id: distribute_deal_via_ssp_api_v1_deals_distribute_post
    intent: Distribute a deal through an SSP
    question: How do I route a deal to an SSP for DSP distribution?
  - id: troubleshoot_deal_via_ssp_api_v1_deals__deal_id__ssp_troubleshoot_get
    intent: Troubleshoot a deal via an SSP
    question: Why is a deal not serving, and can an SSP diagnose it?
  phrasing_ops: 11
  slug: iab-tech-lab-deal-booking-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Deal delivery and performance metrics
  name: IAB Tech Lab Deal Performance API
  phrasing_intents:
  - id: get_deal_performance_api_v1_deals__deal_id__performance_get
    intent: Get delivery stats for a deal
    question: How is a deal performing against its targets?
  phrasing_ops: 1
  slug: iab-tech-lab-deal-performance-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Deals API from IAB Tech Lab — 3 operation(s) for deals.
  name: IAB Tech Lab Deals API
  phrasing_intents:
  - id: bookDeal
    intent: Book a deal from a quote
    question: How do I book a deal from a quote I received?
  - id: getDeal
    intent: Retrieve a deal
    question: What are the details of a deal I booked?
  - id: generate_deal_deals_post
    intent: Generate a deal from a proposal
    question: How do I turn an accepted proposal into a deal?
  phrasing_ops: 3
  slug: iab-tech-lab-deals-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Natural language inventory discovery
  name: IAB Tech Lab Discovery API
  phrasing_intents:
  - id: discovery_query_discovery_post
    intent: Query inventory discovery
    question: How do I ask an ad seller for available inventory?
  phrasing_ops: 1
  slug: iab-tech-lab-discovery-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Event bus query endpoints
  name: IAB Tech Lab Events API
  phrasing_intents:
  - id: list_events_events_get
    intent: List events from the event bus
    question: What events have been published to the event bus recently?
  - id: get_event_events__event_id__get
    intent: Get an event by ID
    question: How do I look up one event from the event bus?
  phrasing_ops: 2
  slug: iab-tech-lab-events-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Service health and readiness
  name: IAB Tech Lab Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the agent health
    question: Is the agent up and running?
  phrasing_ops: 1
  slug: iab-tech-lab-health-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Lines API from IAB Tech Lab — 6 operation(s) for lines.
  name: IAB Tech Lab Lines API
  phrasing_intents:
  - id: getAccountsByAccountIdOrdersByOrderIdLines
    intent: List lines in an order
    question: Which line items are in a particular order?
  - id: postAccountsByAccountIdOrdersByOrderIdLines
    intent: Add a line to an order
    question: How do I add a new line item to an order?
  - id: getAccountsByAccountIdOrdersByOrderIdLinesByLineId
    intent: Get one line from an order
    question: What are the details of a single line in an order?
  - id: putAccountsByAccountIdOrdersByOrderIdLinesByLineId
    intent: Update an OpenDirect line
    question: Can I edit a line after an order is created?
  - id: deleteAccountsByAccountIdOrdersByOrderIdLinesByLineId
    intent: Delete an order line
    question: How do I remove a line from an order?
  - id: putAccountsByAccountIdOrdersByOrderIdLines{lineId}?book
    intent: Book an order line
    question: How do I book a line so it starts running?
  - id: putAccountsByAccountIdOrdersByOrderIdLines{lineId}?reserve
    intent: Reserve an order line
    question: How do I reserve inventory for a line before it runs?
  - id: putAccountsByAccountIdOrdersByOrderIdLines{lineId}?cancel
    intent: Cancel an order line
    question: How do I cancel a line that is already booked or in flight?
  phrasing_ops: 9
  slug: iab-tech-lab-lines-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Public media kit and package catalog
  name: IAB Tech Lab Media Kit API
  phrasing_intents:
  - id: media_kit_overview_media_kit_get
    intent: Browse the public media kit catalog
    question: What media kits are available to buyers without logging in?
  - id: list_media_kit_packages_media_kit_packages_get
    intent: Browse public media kit packages
    question: Which media kit packages are available to authenticated buyers?
  - id: get_media_kit_package_media_kit_packages__package_id__get
    intent: Get one media kit package
    question: What does a single media kit package include?
  - id: search_media_kit_media_kit_search_post
    intent: Search media kit packages
    question: How do I find media kit packages by keyword?
  phrasing_ops: 4
  slug: iab-tech-lab-media-kit-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Multi-round price negotiation
  name: IAB Tech Lab Negotiation API
  phrasing_intents:
  - id: counter_proposal_proposals__proposal_id__counter_post
    intent: Counter a buyer's offer in a negotiation
    question: How do I counter a buyer's price on a proposal?
  - id: get_negotiation_status_proposals__proposal_id__negotiation_get
    intent: Get a proposal's negotiation history
    question: What has been negotiated so far on a proposal?
  - id: post_negotiation_message_api_v1_negotiations_messages_post
    intent: Send a negotiation message
    question: How do I accept, counter or reject a buyer's offer?
  phrasing_ops: 3
  slug: iab-tech-lab-negotiation-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Negotiations API from IAB Tech Lab — 2 operation(s) for negotiations.
  name: IAB Tech Lab Negotiations API
  phrasing_intents:
  - id: sendNegotiationMessage
    intent: Send a negotiation move
    question: How does the buyer agent send an offer or counter in a deal negotiation?
  - id: getNegotiation
    intent: Get a negotiation's full history
    question: What offers and counters have been exchanged in a negotiation?
  phrasing_ops: 2
  slug: iab-tech-lab-negotiations-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Orders API from IAB Tech Lab — 7 operation(s) for orders.
  name: IAB Tech Lab Orders API
  phrasing_intents:
  - id: getAccountsByAccountIdOrders
    intent: List an account's orders
    question: Which orders belong to a particular advertiser account?
  - id: postAccountsByAccountIdOrders
    intent: Create an order on an account
    question: How do I place a new order on an advertiser account I own?
  - id: getAccountsByAccountIdOrdersByOrderId
    intent: Get an order
    question: What is the current status of a specific order?
  - id: putAccountsByAccountIdOrdersByOrderId
    intent: Update an existing order
    question: Can I change the status of an order I own?
  - id: deleteAccountsByAccountIdOrdersByOrderId
    intent: Delete an order
    question: Can I delete an order that still has lines in it?
  - id: create_order_api_v1_orders_post
    intent: Create an order
    question: How do I create a new order through the v1 API?
  - id: list_orders_api_v1_orders_get
    intent: List all orders
    question: What is the overall status breakdown of every order in the system?
  - id: get_orders_report_api_v1_orders_report_get
    intent: Get an order status summary report
    question: How many orders are in each status across the system?
  phrasing_ops: 11
  slug: iab-tech-lab-orders-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Organizations API from IAB Tech Lab — 2 operation(s) for organizations.
  name: IAB Tech Lab Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations I can access
    question: Which advertiser and agency organizations can I see?
  - id: postOrganizations
    intent: Create an organization
    question: How do I add a new organization?
  - id: getOrganizationsByOrganizationId
    intent: Get an organization
    question: What are the details of one organization?
  - id: putOrganizationsByOrganizationId
    intent: Update an organization
    question: How do I update an organization's details?
  - id: deleteOrganizationsByOrganizationId
    intent: Delete an organization
    question: Can I delete an organization through the API?
  phrasing_ops: 5
  slug: iab-tech-lab-organizations-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Package management (authenticated/admin)
  name: IAB Tech Lab Packages API
  phrasing_intents:
  - id: list_packages_packages_get
    intent: List curated packages
    question: Which curated packages are available to my buyer tier?
  - id: create_package_packages_post
    intent: Create a curated package
    question: How do I bundle several products into a curated package?
  - id: get_package_packages__package_id__get
    intent: Get a curated package
    question: What products and price does a specific package include?
  - id: update_package_packages__package_id__put
    intent: Update a curated package
    question: Can I change the products or price of an existing package?
  - id: delete_package_packages__package_id__delete
    intent: Archive a curated package
    question: How do I archive a package instead of deleting it?
  - id: assemble_package_packages_assemble_post
    intent: Assemble a dynamic package
    question: Can I build a package on the fly from product IDs?
  - id: sync_packages_packages_sync_post
    intent: Sync ad server inventory
    question: How do I trigger an ad server inventory sync?
  phrasing_ops: 7
  slug: iab-tech-lab-packages-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Tiered pricing with buyer context
  name: IAB Tech Lab Pricing API
  phrasing_intents:
  - id: get_rate_card_api_v1_rate_card_get
    intent: Get the base CPM rate card
    question: What are the base CPMs for each inventory type?
  - id: update_rate_card_api_v1_rate_card_put
    intent: Update the base CPM rate card
    question: How do I sync my ad server's base CPMs into the rate card?
  - id: get_pricing_pricing_post
    intent: Get pricing for a product
    question: What price should I quote for a product to a specific buyer tier?
  phrasing_ops: 3
  slug: iab-tech-lab-pricing-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Products API from IAB Tech Lab — 6 operation(s) for products.
  name: IAB Tech Lab Products API
  phrasing_intents:
  - id: listProducts
    intent: List the product catalog
    question: What advertising products are available in the OpenDirect catalog?
  - id: getProduct
    intent: Get a product's details
    question: What are the details of a specific product?
  - id: checkAvails
    intent: Check availability and pricing for products
    question: Is an ad product available for a given channel and format?
  - id: search_products_products_search_post
    intent: Search products by channel, format and price
    question: Which ad products are available on a given channel and format?
  - id: getProductsByProductId
    intent: Get a product from the publisher catalog
    question: How do I fetch one product from the publisher's product catalog?
  - id: override_inventory_type_api_v1_products__product_id__inventory_type_post
    intent: Override a product's inventory type
    question: Can I correct a product's inventory type that was auto-detected wrong?
  - id: get_inventory_type_override_api_v1_products__product_id__inventory_type_get
    intent: Get a product's inventory type override
    question: Is there an inventory type override set on a product?
  - id: delete_inventory_type_override_api_v1_products__product_id__inventory_type_delete
    intent: Remove a product's inventory type override
    question: How do I undo an inventory type override and go back to auto-detection?
  phrasing_ops: 8
  slug: iab-tech-lab-products-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Proposal submission and evaluation
  name: IAB Tech Lab Proposals API
  phrasing_intents:
  - id: submit_proposal_proposals_post
    intent: Submit a proposal to sell ad inventory
    question: How do I offer a set price for a block of impressions to a specific buyer?
  phrasing_ops: 1
  slug: iab-tech-lab-proposals-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Quotes API from IAB Tech Lab — 2 operation(s) for quotes.
  name: IAB Tech Lab Quotes API
  phrasing_intents:
  - id: createQuote
    intent: Request a non-binding quote
    question: How do I get a non-binding quote for a campaign?
  - id: getQuote
    intent: Retrieve a quote
    question: What are the details of a quote I requested?
  phrasing_ops: 2
  slug: iab-tech-lab-quotes-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Registry API from IAB Tech Lab — 1 operation(s) for registry.
  name: IAB Tech Lab Registry API
  phrasing_intents:
  - id: discoverAgent
    intent: Fetch and register a counterparty's agent card
    question: How do I register an ad tech partner's agent card by its base URL?
  phrasing_ops: 1
  slug: iab-tech-lab-registry-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The Reporting API from IAB Tech Lab — 7 operation(s) for reporting.
  name: IAB Tech Lab Reporting API
  phrasing_intents:
  - id: get_campaign_report_reports__job_id__get
    intent: Get delivery reports for a booking job
    question: How do I get the delivery report for a completed booking job?
  - id: meta_list_campaigns_meta_campaigns_get
    intent: List Meta campaigns
    question: Which Meta campaigns exist in my ad account?
  - id: meta_direct_report_meta_report_get
    intent: Pull Meta insights for campaigns
    question: How much spend and reach did my Meta campaigns get last month?
  - id: getAccountsByAccountIdOrdersByOrderIdLinesStats
    intent: Sum impressions and clicks across an order's lines
    question: What are the total impressions and clicks for every line in an order?
  - id: getAccountsByAccountIdOrdersByOrderIdLinesByLineIdStats
    intent: Get impressions and clicks for one line
    question: How many impressions and clicks did a single line in an order get?
  - id: gam_list_orders_gam_orders_get
    intent: List GAM orders
    question: Which GAM orders have been created in my ad server?
  - id: gam_delivery_report_gam_report_get
    intent: Pull a GAM delivery report
    question: How many impressions and clicks did my GAM orders deliver?
  phrasing_ops: 7
  slug: iab-tech-lab-reporting-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Multi-turn buyer conversation sessions
  name: IAB Tech Lab Sessions API
  phrasing_intents:
  - id: create_session_sessions_post
    intent: Start a buyer conversation session
    question: How do I start a conversation with a buyer?
  - id: list_sessions_sessions_get
    intent: List buyer conversation sessions
    question: Which buyer sessions are still open?
  - id: get_session_sessions__session_id__get
    intent: Get a buyer session and its history
    question: What is in a buyer session's conversation history?
  - id: send_session_message_sessions__session_id__messages_post
    intent: Send a message in a buyer session
    question: How do I reply to a buyer in a session?
  - id: close_session_endpoint_sessions__session_id__close_post
    intent: Close a buyer session
    question: How do I end a buyer conversation session?
  phrasing_ops: 5
  slug: iab-tech-lab-sessions-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: Supply chain transparency (sellers.json-like self-description)
  name: IAB Tech Lab Supply Chain API
  phrasing_intents:
  - id: get_supply_chain_api_v1_supply_chain_get
    intent: Get the seller's supply chain description
    question: What is the seller's supply chain configuration?
  phrasing_ops: 1
  slug: iab-tech-lab-supply-chain-api
- baseURL: https://api.iabtechlab.com
  baseurl_source: declared
  description: The .well Known API from IAB Tech Lab — 1 operation(s) for .well known.
  name: IAB Tech Lab .well Known API
  phrasing_intents:
  - id: getAgentCard
    intent: Get the agent's discovery card
    question: Where do I find the agent card for agent-to-agent discovery?
  phrasing_ops: 1
  slug: iab-tech-lab-well-known-api
artifact_total: 71
common:
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/capabilities/iab-tech-lab-capability-edges.yml
  title: IAB Tech Lab Business Capability Map
  type: CapabilityMap
  url: capabilities/iab-tech-lab-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/overlays/iab-tech-lab-opendirect-1-5-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/iab-tech-lab-opendirect-1-5-1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/iab-tech-lab/skills/iab-tech-lab-opendirect-book-line.md
  title: ''
  type: AgentSkill
  url: skills/iab-tech-lab-opendirect-book-line.md
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/overlays/iab-tech-lab-agentic-advertising-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/iab-tech-lab-agentic-advertising-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/overlays/iab-tech-lab-seller-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/iab-tech-lab-seller-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/iab-tech-lab/skills/iab-tech-lab-quote-to-book-deal.md
  title: ''
  type: AgentSkill
  url: skills/iab-tech-lab-quote-to-book-deal.md
- group: agent
  href: https://artifacts.apis.io/iab-tech-lab/skills/iab-tech-lab-negotiate-deal.md
  title: ''
  type: AgentSkill
  url: skills/iab-tech-lab-negotiate-deal.md
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/overlays/iab-tech-lab-buyer-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/iab-tech-lab-buyer-agent-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/iab-tech-lab/security/iab-tech-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iab-tech-lab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/iab-tech-lab/scopes/iab-tech-lab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/iab-tech-lab-scopes.yml
- group: auth
  href: https://artifacts.apis.io/iab-tech-lab/authentication/iab-tech-lab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iab-tech-lab-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://iabtechlab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://iabtechlab.com/standards/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IABTechLab
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InteractiveAdvertisingBureau
- group: company
  title: ''
  type: Blog
  url: https://iabtechlab.com/category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://iabtechlab.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://iabtechlab.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iabtechlab.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iabtechlab.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://iabtechlab.com/membership/
- group: start
  title: ''
  type: Login
  url: https://tools.iabtechlab.com/
- group: start
  title: ''
  type: Portal
  url: https://tools.iabtechlab.com/
- group: other
  title: ''
  type: Software
  url: https://iabtechlab.com/software/
- group: other
  title: ''
  type: Events
  url: https://iabtechlab.com/events/
- group: operate
  title: ''
  type: PressReleases
  url: https://iabtechlab.com/press-releases/
- group: build
  href: https://artifacts.apis.io/iab-tech-lab/packages/iab-tech-lab-packages.yml
  title: ''
  type: Packages
  url: packages/iab-tech-lab-packages.yml
- group: build
  href: https://artifacts.apis.io/iab-tech-lab/packages/iab-tech-lab-packages.yml
  title: ''
  type: SDKs
  url: packages/iab-tech-lab-packages.yml
- group: agent
  href: https://artifacts.apis.io/iab-tech-lab/mcp/iab-tech-lab-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/iab-tech-lab-mcp.yml
- group: build
  href: https://artifacts.apis.io/iab-tech-lab/mcp/iab-tech-lab-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/iab-tech-lab-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/iab-tech-lab/llms/iab-tech-lab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iab-tech-lab-llms.txt
- group: design
  href: https://artifacts.apis.io/iab-tech-lab/conformance/iab-tech-lab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iab-tech-lab-conformance.yml
- group: design
  href: https://artifacts.apis.io/iab-tech-lab/errors/iab-tech-lab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iab-tech-lab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iab-tech-lab/lifecycle/iab-tech-lab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iab-tech-lab-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iab-tech-lab/conventions/iab-tech-lab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iab-tech-lab-conventions.yml
- group: design
  href: https://artifacts.apis.io/iab-tech-lab/conventions/iab-tech-lab-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/iab-tech-lab-conventions.yml
- group: operate
  href: https://artifacts.apis.io/iab-tech-lab/changelog/iab-tech-lab-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/iab-tech-lab-changelog.yml
- group: build
  href: https://artifacts.apis.io/iab-tech-lab/cli/iab-tech-lab-cli.yml
  title: ''
  type: CLI
  url: cli/iab-tech-lab-cli.yml
- group: design
  href: https://artifacts.apis.io/iab-tech-lab/data-model/iab-tech-lab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iab-tech-lab-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/iab-tech-lab/plans/iab-tech-lab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iab-tech-lab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/iab-tech-lab/rate-limits/iab-tech-lab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iab-tech-lab-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/iab-tech-lab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/grpc/iab-tech-lab-openrtb-v2.proto
  title: ''
  type: Protobuf
  url: grpc/iab-tech-lab-openrtb-v2.proto
- group: commercial
  href: https://artifacts.apis.io/iab-tech-lab/terms/iab-tech-lab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iab-tech-lab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/privacy/iab-tech-lab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iab-tech-lab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iab-tech-lab/eligibility/iab-tech-lab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iab-tech-lab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/iab-tech-lab/ai-preferences/iab-tech-lab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/iab-tech-lab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/iab-tech-lab/data-license/iab-tech-lab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iab-tech-lab-data-license.yml
created: '2026-09-17'
description: 'IAB Technology Laboratory (IAB Tech Lab) is the non-profit consortium that writes the technical standards the digital advertising supply chain runs on — OpenRTB (real-time bidding), AdCOM, OpenDirect (programmatic direct), VAST and VMAP (video ad serving), the Transparency and Consent Framework and Global Privacy Platform (consent signals), ads.txt, app-ads.txt and sellers.json (supply-chain transparency), the Open Measurement SDK and the content/audience/ad-product taxonomies. Its machine-readable contracts are published in the open on GitHub: an OpenRTB 2.x Protocol Buffers definition, the AdCOM protobuf, an OpenDirect Swagger specification, VAST XSDs, and an agentic-advertising stack (buyer-agent, seller-agent, Deals API, Agentic RTB Framework gRPC) that ships OpenAPI 3.1 contracts, JSON Schema primitives, MCP servers and A2A agent cards as reference implementations. The Tech Lab Tools Portal and its Core API sit behind a member login.'
finops:
- has_sources: true
  method: derived
  name: IAB Tech Lab Finops
  primary_unit: subscription
  service_category: ''
  slug: iab-tech-lab-finops
  template: false
image: https://iabtechlab.com/wp-content/uploads/2017/08/IABTL_Logo_512.png
json_schemas:
- name: Account
  property_count: 7
  slug: iab-tech-lab-agentic-primitive-account
- name: Agent
  property_count: 17
  slug: iab-tech-lab-agentic-primitive-agent
- name: Assignment
  property_count: 9
  slug: iab-tech-lab-agentic-primitive-assignment
- name: ChangeRequest
  property_count: 20
  slug: iab-tech-lab-agentic-primitive-changerequest
- name: ConsentContext
  property_count: 8
  slug: iab-tech-lab-agentic-primitive-consentcontext
- name: Creative
  property_count: 14
  slug: iab-tech-lab-agentic-primitive-creative
- name: CreativeApproval
  property_count: 7
  slug: iab-tech-lab-agentic-primitive-creativeapproval
- name: Deal
  property_count: 18
  slug: iab-tech-lab-agentic-primitive-deal
- name: DecisionRecord
  property_count: 13
  slug: iab-tech-lab-agentic-primitive-decisionrecord
- name: Line
  property_count: 13
  slug: iab-tech-lab-agentic-primitive-line
- name: MediaKit
  property_count: 9
  slug: iab-tech-lab-agentic-primitive-mediakit
- name: Negotiation
  property_count: 10
  slug: iab-tech-lab-agentic-primitive-negotiation
- name: Order
  property_count: 14
  slug: iab-tech-lab-agentic-primitive-order
- name: Organization
  property_count: 7
  slug: iab-tech-lab-agentic-primitive-organization
- name: Product
  property_count: 16
  slug: iab-tech-lab-agentic-primitive-product
- name: Proposal
  property_count: 11
  slug: iab-tech-lab-agentic-primitive-proposal
layout: provider
mcp_servers:
- description: IAB Tech Lab publishes three MCP servers, all as open-source reference implementations that an operator runs on their own host — none is hosted by IAB Tech Lab, so no agent can reach them without a hu
  name: IAB Tech Lab MCP Server
  slug: iab-tech-lab-mcp-yml
modified: '2026-09-17'
name: IAB Tech Lab
nav: Providers
network: true
overview: 'IAB Tech Lab publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including A2a API, Accounts API, Agent Registry API, and 40 more. Tagged areas include Company, Advertising, AdTech, Standards, and Programmatic.


  The IAB Tech Lab catalog on APIs.io includes 1 Spectral governance ruleset.


  IAB Tech Lab''s developer surface includes authentication, documentation, engineering blog, support, pricing, developer portal, changelog, and 41 more developer resources.'
plans:
- name: IAB Tech Lab Plans Pricing
  plan_count: 3
  slug: iab-tech-lab-plans-pricing
- name: IAB Tech Lab Price Estimates
  plan_count: 0
  slug: iab-tech-lab-price-estimates
random_paper: 33
rate_limits:
- limit_count: 0
  name: IAB Tech Lab Rate Limits
  slug: iab-tech-lab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: IAB Tech Lab API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: iab-tech-lab-rules
scopes:
- name: IAB Tech Lab Scopes
  scope_count: 1
  slug: iab-tech-lab-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.84
  coverage:
    artifact_dirs: 41
    catalog_earned: 63.5
    catalog_earned_first_party: 12.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 62.2
    discoverability: 63.3
    operational_transparency: 19.0
  previous_composite: 54.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/iab-tech-lab/iab-tech-lab-2026-10-11T105600.png
security:
- kind: authentication
  name: IAB Tech Lab Authentication
  slug: iab-tech-lab-authentication
  summary_line: apiKey/http-bearer/oauth2 · 5 schemes
- kind: domain-security
  name: IAB Tech Lab Domain Security
  slug: iab-tech-lab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: iab-tech-lab-negotiate-deal
  slug: iab-tech-lab-negotiate-deal
  url: https://artifacts.apis.io/iab-tech-lab/skills/iab-tech-lab-negotiate-deal.md
- name: iab-tech-lab-opendirect-book-line
  slug: iab-tech-lab-opendirect-book-line
  url: https://artifacts.apis.io/iab-tech-lab/skills/iab-tech-lab-opendirect-book-line.md
- name: iab-tech-lab-quote-to-book-deal
  slug: iab-tech-lab-quote-to-book-deal
  url: https://artifacts.apis.io/iab-tech-lab/skills/iab-tech-lab-quote-to-book-deal.md
slug: iab-tech-lab
tags:
- Company
- Advertising
- AdTech
- Standards
- Programmatic
- Real-Time Bidding
- Consent
- Privacy
- Video Ads
- Agentic Advertising
- Non-Profit
website: https://iabtechlab.com/
---
