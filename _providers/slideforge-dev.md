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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 113
  human_in_the_loop: 5
  name: slideforge-dev Agentic Access
  operation_count: 189
  slug: slideforge-dev-agentic-access
  summary_line: 189 operations · 113 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The account API from slideforge-dev — 1 operation(s) for account.
  name: slideforge-dev Account API
  phrasing_intents:
  - id: deletion_status_v1_account_deletion_get
    intent: Check whether account erasure is pending
    question: Is there an open erasure request on my account?
  - id: request_deletion_v1_account_deletion_post
    intent: Request erasure of my account
    question: How do I delete my account under GDPR?
  - id: cancel_deletion_v1_account_deletion_delete
    intent: Cancel a pending erasure
    question: Can I stop an erasure I already requested?
  phrasing_ops: 3
  slug: slideforge-dev-account-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The admin API from slideforge-dev — 3 operation(s) for admin.
  name: slideforge-dev Admin API
  phrasing_intents:
  - id: list_candidates_v1_admin_candidate_components_get
    intent: List slide candidates awaiting triage
    question: Which slide candidates are waiting for me to triage?
  - id: get_candidate_v1_admin_candidate_components__candidate_id__get
    intent: Get a slide candidate's code and metadata
    question: Can I see the full Python code behind a slide candidate?
  - id: triage_v1_admin_candidate_components__candidate_id__triage_post
    intent: Triage a slide candidate
    question: How do I promote a slide candidate to a component?
  phrasing_ops: 3
  slug: slideforge-dev-admin-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The analyze API from slideforge-dev — 3 operation(s) for analyze.
  name: slideforge-dev Analyze API
  phrasing_intents:
  - id: perceive_image_endpoint_v1_analyze_image_perceive_post
    intent: Run full vision perception on an image
    question: How do I get a structured SlideIntentIR spec from an image with the full vision perception pass?
  - id: preflight_image_endpoint_v1_analyze_image_preflight_post
    intent: Estimate cost and duration of image analysis
    question: How much will it cost and how long will it take to analyze an image before I commit?
  - id: analyze_image_endpoint_v1_analyze_image_post
    intent: Analyze an image and return a slide brief
    question: How do I turn an uploaded image into a slide brief I can render?
  phrasing_ops: 3
  slug: slideforge-dev-analyze-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The assets API from slideforge-dev — 4 operation(s) for assets.
  name: slideforge-dev Assets API
  phrasing_intents:
  - id: upload_logo_endpoint_v1_assets_logo_post
    intent: Upload a logo for slide chrome
    question: How do I upload a company logo so it appears in the slide chrome?
  - id: upload_image_endpoint_v1_assets_image_post
    intent: Upload an image for the Image component
    question: How do I upload an image so it can be placed on a slide?
  - id: delete_asset_endpoint_v1_assets__asset_id__delete
    intent: Delete an uploaded image asset
    question: How do I remove an image I uploaded to the slide library?
  - id: generate_image_endpoint_v1_assets_image_generate_post
    intent: Generate an AI image and store it
    question: Can I generate a picture with AI and save it as a slide image?
  phrasing_ops: 4
  slug: slideforge-dev-assets-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The auth API from slideforge-dev — 4 operation(s) for auth.
  name: slideforge-dev Auth API
  phrasing_intents:
  - id: list_keys_v1_auth_keys_get
    intent: List my API keys
    question: Which SlideForge API keys do I have?
  - id: create_key_v1_auth_keys_post
    intent: Create a new API key
    question: How do I generate a new API key for my account?
  - id: get_default_key_v1_auth_keys_default_get
    intent: Get my default API key
    question: What is my default API key?
  - id: revoke_key_v1_auth_keys__key_id__delete
    intent: Revoke an API key
    question: How do I disable an API key I no longer need?
  - id: provision_user_v1_auth_provision_post
    intent: Provision a new user
    question: How do I create a new user with a wallet and API key from an OAuth user?
  phrasing_ops: 5
  slug: slideforge-dev-auth-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The billing API from slideforge-dev — 14 operation(s) for billing.
  name: slideforge-dev Billing API
  phrasing_intents:
  - id: get_billing_profile_v1_billing_profile_get
    intent: Get my company's billing profile
    question: What company and tax details are on file for my invoices?
  - id: put_billing_profile_v1_billing_profile_put
    intent: Update my billing profile
    question: How do I add my company's tax ID to my invoices?
  - id: list_invoices_v1_billing_invoices_get
    intent: List my invoices
    question: Which invoices have been issued for my wallet top-ups?
  - id: post_invoice_v1_billing_invoices_post
    intent: Issue an invoice for a top-up
    question: How do I get an invoice for a wallet top-up I already paid?
  - id: get_invoice_v1_billing_invoices__invoice_number__get
    intent: Get an invoice and download URL
    question: Can I get an invoice and a signed link to download it?
  - id: create_checkout_v1_billing_checkout_post
    intent: Start a wallet top-up checkout
    question: How do I top up my wallet with a card?
  - id: topup_redirect_v1_topup__session_id__get
    intent: Open a minted top-up link
    question: What happens when someone opens a minted top-up link?
  - id: charge_saved_card_v1_billing_charge_saved_post
    intent: Charge my saved card for a top-up
    question: Can I top up my wallet instantly from my saved card?
  phrasing_ops: 19
  slug: slideforge-dev-billing-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The brands API from slideforge-dev — 8 operation(s) for brands.
  name: slideforge-dev Brands API
  phrasing_intents:
  - id: list_my_brands_v1_brands_get
    intent: List my brand kits
    question: Which brand kits have I saved?
  - id: create_brand_from_tokens_v1_brands_post
    intent: Create a brand kit from design tokens
    question: How do I turn a W3C Design Tokens document into a brand kit?
  - id: upload_brand_template_v1_brands_upload_post
    intent: Upload a brand template PPTX
    question: Can I upload a PowerPoint template to start a brand kit?
  - id: create_brand_from_url_v1_brands_from_url_post
    intent: Create a brand kit from a website
    question: Can SlideForge read a brand kit from a website's URL?
  - id: export_tokens_json_v1_brands__slug__tokens_json_get
    intent: Export a brand kit as design tokens
    question: How do I get the design tokens of a brand kit?
  - id: export_brand_potx_v1_brands__slug__potx_get
    intent: Export a brand kit as a PPTX
    question: Can I download a brand kit as a PowerPoint template?
  - id: export_brand_thmx_v1_brands__slug__thmx_get
    intent: Export a brand kit as a THMX
    question: Can I export a brand kit as a PowerPoint theme file?
  - id: get_brand_v1_brands__slug__get
    intent: Get a brand kit
    question: What are the details of one brand kit?
  phrasing_ops: 10
  slug: slideforge-dev-brands-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The catalog API from slideforge-dev — 8 operation(s) for catalog.
  name: slideforge-dev Catalog API
  phrasing_intents:
  - id: list_catalog_v1_catalog_get
    intent: Browse the slide template catalog
    question: What slide templates are available for a given use case?
  - id: list_forms_v1_catalog_forms_get
    intent: Browse the structured-intent form menu
    question: What structured slide forms exist and what fields do they take?
  - id: get_form_schema_v1_catalog_forms__form__get
    intent: Get a slide form's JSON Schema contract
    question: What JSON Schema does a slide form expect for its data payload?
  - id: list_widgets_v1_widgets_get
    intent: Browse code-mode widgets and chart primitives
    question: Which widgets and chart primitives can I draw in code mode?
  - id: get_widget_preview_v1_widgets__name__preview_get
    intent: Get a widget's thumbnail
    question: Can I see a preview image of a widget?
  - id: list_helpers_v1_helpers_get
    intent: List python-pptx helpers for code mode
    question: Which python-pptx helper functions are available in code mode?
  - id: get_catalog_item_v1_catalog__slug__get
    intent: Get a slide template's structured intent
    question: What structured intent does a slide template expect?
  - id: get_catalog_preview_v1_catalog__slug__preview_get
    intent: Get a slide template's thumbnail
    question: How do I get a preview image of a slide template?
  phrasing_ops: 8
  slug: slideforge-dev-catalog-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The compile API from slideforge-dev — 1 operation(s) for compile.
  name: slideforge-dev Compile API
  phrasing_intents:
  - id: compile_deck_v1_compile_post
    intent: Merge slides into a PowerPoint deck
    question: How do I turn several slide jobs into one PPTX deck?
  phrasing_ops: 1
  slug: slideforge-dev-compile-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The connections API from slideforge-dev — 4 operation(s) for connections.
  name: slideforge-dev Connections API
  phrasing_intents:
  - id: list_integrations_v1_integrations_get
    intent: Browse available vendor integrations
    question: Which vendors and integrations can I connect to?
  - id: list_connections_v1_connections_get
    intent: List my connected accounts
    question: Which vendor accounts have I connected?
  - id: get_connection_v1_connections__connection_id__get
    intent: Get a connection's details
    question: How do I see the settings of one connected account?
  - id: update_connection_v1_connections__connection_id__patch
    intent: Update a connection's settings
    question: Can I rename a connected account?
  - id: revoke_connection_v1_connections__connection_id__delete
    intent: Revoke a connection
    question: How do I disconnect from a vendor account?
  - id: test_connection_v1_connections__connection_id__test_post
    intent: Test a connection works
    question: Is my connection still valid?
  phrasing_ops: 6
  slug: slideforge-dev-connections-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The deck API from slideforge-dev — 6 operation(s) for deck.
  name: slideforge-dev Deck API
  phrasing_intents:
  - id: generate_deck_v1_deck_post
    intent: Generate a deck from structured intents
    question: How do I render a PowerPoint from slide intents?
  - id: deck_outline_v1_deck_outline_post
    intent: Preview a deck's engines and cost
    question: How much will each slide cost before I render the whole deck?
  - id: update_deck_v1_deck__deck_id__patch
    intent: Replace slides in an existing deck
    question: How do I swap a slide into a deck I already rendered?
  - id: deck_from_jobs_v1_deck_from_jobs_post
    intent: Assemble a deck from completed slide jobs
    question: How do I bundle finished slide jobs into one editable deck?
  - id: fork_deck_v1_deck__deck_id__fork_post
    intent: Fork a deck into an editable copy
    question: How do I make an A/B variant of a deck without duplicating slides?
  - id: deck_combine_v1_deck_combine_post
    intent: Merge uploaded PowerPoint files into one deck
    question: How do I combine several uploaded .pptx files into one deck?
  phrasing_ops: 6
  slug: slideforge-dev-deck-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The discovery API from slideforge-dev — 7 operation(s) for discovery.
  name: slideforge-dev Discovery API
  phrasing_intents:
  - id: list_widgets_v1_widgets_get
    intent: Browse the code-mode widget catalog
    question: What board-grade widgets and chart primitives can I draw with add_widget() in code mode?
  - id: get_widget_preview_v1_widgets__name__preview_get
    intent: Get a widget thumbnail
    question: Can I preview a widget as a PNG thumbnail?
  - id: list_helpers_v1_helpers_get
    intent: Browse the python-pptx helpers
    question: Which python-pptx helper functions are available in code mode?
  - id: agent_onboarding_v1_agent_onboarding_get
    intent: Read the agent onboarding playbook
    question: What does the agent-first onboarding playbook cover?
  - id: capabilities_v1_capabilities_get
    intent: Get the capability overview
    question: What capabilities does SlideForge expose for agents?
  - id: pricing_v1_pricing_get
    intent: Get the rate card as JSON
    question: What is the machine-readable rate card?
  - id: openapi_agent_openapi_agent_json_get
    intent: Get the agent-facing OpenAPI projection
    question: Which endpoints does the agent-facing OpenAPI projection cover?
  phrasing_ops: 7
  slug: slideforge-dev-discovery-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The email API from slideforge-dev — 2 operation(s) for email.
  name: slideforge-dev Email API
  phrasing_intents:
  - id: unsubscribe_one_click_v1_email_unsubscribe_post
    intent: One-click unsubscribe from a mail client
    question: Can a mail client unsubscribe me with a single click?
  - id: unsubscribe_link_v1_email_unsubscribe_get
    intent: Open the unsubscribe link
    question: How do I unsubscribe from a SlideForge email?
  - id: record_click_v1_email_clicked_post
    intent: Record a click on a campaign link
    question: How do I attribute a click on a campaign link?
  phrasing_ops: 3
  slug: slideforge-dev-email-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The events API from slideforge-dev — 2 operation(s) for events.
  name: slideforge-dev Events API
  phrasing_intents:
  - id: track_event_v1_events_post
    intent: Track a user action for analytics
    question: How do I send a page view or click event to SlideForge for analytics?
  - id: record_attribution_v1_attribution_post
    intent: Record a visitor's first-touch source
    question: Where did a web signup come from, and how do I capture that?
  phrasing_ops: 2
  slug: slideforge-dev-events-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The feedback API from slideforge-dev — 1 operation(s) for feedback.
  name: slideforge-dev Feedback API
  phrasing_intents:
  - id: submit_feedback_v1_feedback_post
    intent: Submit feedback
    question: How do I report a bug or quality issue with a generated slide?
  - id: list_feedback_v1_feedback_get
    intent: List my feedback
    question: What feedback have I submitted?
  phrasing_ops: 2
  slug: slideforge-dev-feedback-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The files API from slideforge-dev — 2 operation(s) for files.
  name: slideforge-dev Files API
  phrasing_intents:
  - id: get_file_v1_files__path__get
    intent: Download a stored file
    question: How do I download a file from storage with its HMAC signature?
  - id: get_ephemeral_preview_v1_previews_ephemeral__path__get
    intent: Download a free ephemeral preview
    question: Can I get a free PNG preview of a slide without paying?
  phrasing_ops: 2
  slug: slideforge-dev-files-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The generate API from slideforge-dev — 3 operation(s) for generate.
  name: slideforge-dev Generate API
  phrasing_intents:
  - id: generate_slide_v1_generate_post
    intent: Generate a PowerPoint slide from a structured intent
    question: How do I turn a structured slide intent into a PowerPoint slide?
  - id: iterate_slide_v1_iterate_post
    intent: Iterate on a slide by resending the modified intent
    question: How do I get a revised slide after changing my slide intent?
  - id: themes_gone
    intent: List legacy slide themes (removed)
    question: Can I still list the legacy slide themes?
  - id: putV1Themes
    intent: Replace the legacy slide theme layer (removed)
    question: Can I still replace a legacy slide theme with my own JSON?
  - id: postV1Themes
    intent: Create a legacy slide theme (removed)
    question: Can I still create a new slide theme through the old theme layer?
  - id: deleteV1Themes
    intent: Delete a legacy slide theme (removed)
    question: Can I still delete a slide theme from the legacy theme layer?
  - id: patchV1Themes
    intent: Patch a legacy slide theme (removed)
    question: Can I still patch an existing slide theme through the old theme layer?
  phrasing_ops: 7
  slug: slideforge-dev-generate-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The health API from slideforge-dev — 2 operation(s) for health.
  name: slideforge-dev Health API
  phrasing_intents:
  - id: health_live_health_live_get
    intent: Check that the service is up
    question: Is the SlideForge service up and running right now?
  - id: health_ready_health_ready_get
    intent: Check that the service is ready to accept requests
    question: Is the service ready to accept slide generation requests?
  phrasing_ops: 2
  slug: slideforge-dev-health-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The inspect API from slideforge-dev — 1 operation(s) for inspect.
  name: slideforge-dev Inspect API
  phrasing_intents:
  - id: inspect_deck_route_v1_inspect_post
    intent: Inspect a PowerPoint for quality issues
    question: Does SlideForge check text overflow and tiny fonts in an existing deck?
  phrasing_ops: 1
  slug: slideforge-dev-inspect-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The jobs API from slideforge-dev — 11 operation(s) for jobs.
  name: slideforge-dev Jobs API
  phrasing_intents:
  - id: list_jobs_v1_jobs_get
    intent: List my generation jobs
    question: Which slide generation jobs have I run recently?
  - id: get_job_status_v1_jobs__job_id__get
    intent: Check a generation job's status
    question: Has my slide generation job finished yet?
  - id: delete_job_endpoint_v1_jobs__job_id__delete
    intent: Delete a generation job and its versions
    question: Can I delete a generation job and all its versions?
  - id: get_job_versions_v1_jobs__job_id__versions_get
    intent: Get the full iteration chain of a slide
    question: What versions exist in the iteration chain of a generation job?
  - id: mint_job_download_url_v1_jobs__job_id__download_url_post
    intent: Mint a short-lived download URL for a job
    question: How do I share a generation job without giving away the long-lived link?
  - id: get_job_pptx_v1_jobs__job_id__pptx_get
    intent: Download the PPTX for a completed job
    question: Where do I get the PowerPoint file for a finished generation job?
  - id: get_job_preview_v1_jobs__job_id__preview_get
    intent: Download the full-size slide preview
    question: Can I get a full-size PNG preview of a finished slide job?
  - id: get_job_preview_sized_v1_jobs__job_id__preview__size__get
    intent: Download a sized slide preview
    question: Can I get a thumbnail-sized preview of a finished slide job?
  phrasing_ops: 12
  slug: slideforge-dev-jobs-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The languages API from slideforge-dev — 1 operation(s) for languages.
  name: slideforge-dev Languages API
  phrasing_intents:
  - id: get_languages_v1_languages_get
    intent: List languages for slide generation
    question: Which languages can I generate slides in?
  phrasing_ops: 1
  slug: slideforge-dev-languages-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The mcp API from slideforge-dev — 12 operation(s) for mcp.
  name: slideforge-dev MCP API
  phrasing_intents:
  - id: rest_tool_dispatch_v1_tools__tool_name__post
    intent: Call an MCP tool over REST
    question: How do I call an MCP tool from a plain REST client?
  - id: widget_debug_ping__widget_debug_post
    intent: Send ChatGPT widget state for debugging
    question: How do I debug a ChatGPT widget that's not rendering?
  - id: mcp_endpoint_mcp_canonical__post
    intent: Send JSON-RPC over MCP canonical
    question: How do I stream JSON-RPC 2.0 messages over MCP?
  - id: mcp_endpoint_mcp_canonical_post
    intent: Send JSON-RPC over MCP canonical (trailing slash)
    question: Is there a trailing-slash version of the MCP canonical endpoint?
  - id: mcp_endpoint_mcp_connectors__post
    intent: Send JSON-RPC over MCP connectors
    question: How do I stream JSON-RPC messages to the MCP connectors endpoint?
  - id: mcp_endpoint_mcp_connectors_post
    intent: Send JSON-RPC over MCP connectors (trailing slash)
    question: Is there a trailing-slash version of the MCP connectors endpoint?
  - id: mcp_endpoint_mcp_copilot__post
    intent: Send JSON-RPC over MCP copilot
    question: How do I stream JSON-RPC messages to the MCP copilot endpoint?
  - id: mcp_endpoint_mcp_copilot_post
    intent: Send JSON-RPC over MCP copilot (trailing slash)
    question: Is there a trailing-slash version of the MCP copilot endpoint?
  phrasing_ops: 12
  slug: slideforge-dev-mcp-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The oauth API from slideforge-dev — 9 operation(s) for oauth.
  name: slideforge-dev OAuth API
  phrasing_intents:
  - id: agent_card__well_known_agent_card_json_get
    intent: Get the agent card for discovery
    question: What does the agent card contain for agent-to-agent discovery?
  - id: oauth_protected_resource__well_known_oauth_protected_resource_get
    intent: Get OAuth protected resource metadata
    question: Where is the OAuth protected resource metadata root path?
  - id: oauth_protected_resource_subpath__well_known_oauth_protected_resource__path__get
    intent: Get OAuth protected resource metadata for a subpath
    question: What does the protected resource metadata say about a subpath like /mcp?
  - id: oauth_authorization_server__well_known_oauth_authorization_server_get
    intent: Get authorization server metadata
    question: Where is the OAuth authorization server metadata?
  - id: oauth_register_info_oauth_register_get
    intent: Get dynamic client registration info
    question: What does the dynamic client registration endpoint return on GET?
  - id: oauth_register_oauth_register_post
    intent: Register a client dynamically
    question: How do I register a new client with dynamic client registration?
  - id: oauth_authorize_oauth_authorize_get
    intent: Start the OAuth authorization flow
    question: Where does the OAuth authorization flow begin?
  - id: oauth_callback_oauth_callback_get
    intent: Handle the OAuth callback
    question: What happens after the user grants access in OAuth?
  phrasing_ops: 10
  slug: slideforge-dev-oauth-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The oauth-connect API from slideforge-dev — 1 operation(s) for oauth-connect.
  name: slideforge-dev OAUTH Connect API
  phrasing_intents:
  - id: authorize_v1_oauth__vendor_id__authorize_post
    intent: Start OAuth authorization for an integration
    question: How do I connect my app to a vendor's OAuth authorization?
  phrasing_ops: 1
  slug: slideforge-dev-oauth-connect-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The pdf API from slideforge-dev — 4 operation(s) for pdf.
  name: slideforge-dev PDF API
  phrasing_intents:
  - id: analyze_pdf_endpoint_v1_render_from_pdf_analyze_post
    intent: Preview a PDF without charging
    question: Can I look at a PDF's text and images before rendering a deck?
  - id: analyze_pdf_endpoint_v1_deck_from_pdf_analyze_post
    intent: Estimate cost and strategy for a PDF
    question: What will it cost to convert my PDF into a deck before I commit?
  - id: deck_from_pdf_v1_render_from_pdf_post
    intent: Convert a PowerPoint-exported PDF to PPTX
    question: How do I turn a PDF exported from PowerPoint into an editable PPTX?
  - id: deck_from_pdf_v1_deck_from_pdf_post
    intent: Convert any slide-exported PDF to editable PPTX
    question: Can I convert a PDF from any slide tool into editable slides?
  phrasing_ops: 4
  slug: slideforge-dev-pdf-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The perception API from slideforge-dev — 1 operation(s) for perception.
  name: slideforge-dev Perception API
  phrasing_intents:
  - id: perception_proceed_endpoint_v1_perception_proceed_post
    intent: Generate a slide deck from an image
    question: How do I turn a photo into a presentation with SlideForge?
  phrasing_ops: 1
  slug: slideforge-dev-perception-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The plan API from slideforge-dev — 2 operation(s) for plan.
  name: slideforge-dev Plan API
  phrasing_intents:
  - id: plan_slide_endpoint_v1_plan_slide_post
    intent: Plan a slide with a structured intent
    question: How do I generate a PowerPoint slide from a structured intent?
  - id: list_shapes_v1_plan_slide_shapes_get
    intent: List known slide shapes
    question: Which slide shapes can I use in a plan?
  phrasing_ops: 2
  slug: slideforge-dev-plan-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The recipes API from slideforge-dev — 2 operation(s) for recipes.
  name: slideforge-dev Recipes API
  phrasing_intents:
  - id: list_recipes_endpoint_v1_recipes_get
    intent: Browse the slide composition recipe catalog
    question: What composition recipes are available for building slides?
  - id: get_recipe_endpoint_v1_recipes__slug__get
    intent: Get a recipe's spec template and example
    question: What spec template and example params does a recipe provide?
  phrasing_ops: 2
  slug: slideforge-dev-recipes-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The referral API from slideforge-dev — 2 operation(s) for referral.
  name: slideforge-dev Referral API
  phrasing_intents:
  - id: get_referral_v1_referral_get
    intent: Get my referral code and stats
    question: What is my SlideForge referral code?
  - id: set_referral_code_v1_referral_code_put
    intent: Set a custom referral code
    question: Can I choose my own referral code?
  phrasing_ops: 2
  slug: slideforge-dev-referral-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The render API from slideforge-dev — 10 operation(s) for render.
  name: slideforge-dev Render API
  phrasing_intents:
  - id: render_slide_removed_v1_render_post
    intent: Use the removed template render engine (v1)
    question: How do I render slides using the legacy template render engine?
  - id: render_auto_endpoint_v1_render_auto_post
    intent: Render a slide from a brief
    question: How do I turn a plain-language brief into a slide?
  - id: render_intent_endpoint_v1_render_intent_post
    intent: Render a slide from a structured intent
    question: How do I render a slide from a form and its typed fields?
  - id: render_intent_deck_endpoint_v1_render_intent_deck_post
    intent: Render a deck from several structured intents
    question: How do I turn a list of slide intents into one themed deck?
  - id: render_from_image_endpoint_v1_render_from_image_post
    intent: Turn an image into editable slides
    question: How do I convert a screenshot or image into editable slides?
  - id: render_recipe_endpoint_v1_render_recipe_post
    intent: Explain the removed semantic recipe endpoint
    question: How do I render slides using the old semantic recipe engine?
  - id: suggest_layout_endpoint_v1_suggest_layout_post
    intent: Use the removed layout suggestion helper
    question: How do I get layout suggestions for my slide brief?
  - id: render_preflight_removed_v1_render_preflight_post
    intent: Use the removed template preflight
    question: How do I validate a slide template with the removed preflight?
  phrasing_ops: 10
  slug: slideforge-dev-render-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The repair API from slideforge-dev — 1 operation(s) for repair.
  name: slideforge-dev Repair API
  phrasing_intents:
  - id: repair_deck_route_v1_repair_post
    intent: Repair a PowerPoint with deterministic fixes
    question: How do I shrink small text back to its real font size?
  phrasing_ops: 1
  slug: slideforge-dev-repair-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The report-workflows API from slideforge-dev — 5 operation(s) for report-workflows.
  name: slideforge-dev Report Workflows API
  phrasing_intents:
  - id: list_report_recipes_v1_report_recipes_get
    intent: List built-in report workflow seeds
    question: What built-in report templates can I seed a workflow from?
  - id: list_report_workflows_v1_report_workflows_get
    intent: List saved customer report workflows
    question: Which of my saved report workflows exist?
  - id: save_report_workflow_v1_report_workflows_post
    intent: Save a customer report workflow
    question: How do I save a report workflow I built?
  - id: create_report_workflow_from_deck_v1_report_workflows_from_deck_post
    intent: Draft a report workflow from a deck
    question: Can I turn a create_deck payload into a report workflow?
  - id: get_report_workflow_v1_report_workflows__workflow_id__get
    intent: Get a saved report workflow
    question: How do I fetch a saved report workflow?
  - id: run_report_workflow_v1_report_workflows__workflow_id__run_post
    intent: Run a saved report workflow
    question: How do I run a saved report workflow?
  phrasing_ops: 6
  slug: slideforge-dev-report-workflows-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The sandbox API from slideforge-dev — 1 operation(s) for sandbox.
  name: slideforge-dev Sandbox API
  slug: slideforge-dev-sandbox-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The tools-free-tier API from slideforge-dev — 6 operation(s) for tools-free-tier.
  name: slideforge-dev Tools Free Tier API
  phrasing_intents:
  - id: public_pdf_analyze_v1_tools_pdf_analyze_post
    intent: Inspect a PDF before converting it
    question: Can I check whether my PDF will convert to editable shapes before signing up?
  - id: free_pdf_to_pptx_v1_tools_pdf_to_pptx_post
    intent: Convert a PDF's first 3 pages to editable PPTX
    question: Can I get a free editable PowerPoint of the first 3 pages of my PDF?
  - id: free_combine_powerpoint_v1_tools_combine_powerpoint_post
    intent: Merge two uploaded PPTX files
    question: Can I merge my two uploaded PowerPoint files into one deck?
  - id: preview_catalog_variant_v1_tools_preview_variant_post
    intent: Render a catalog variant as a PNG
    question: Can I see a preview image of a pinned catalog variant before signing up?
  - id: preview_code_v1_tools_preview_code_post
    intent: Run python-pptx code and return a slide preview
    question: Can I run a python-pptx script and see slide 1 as an image?
  - id: record_tool_attempt_v1_tools_attempt_post
    intent: Record an anonymous free-tool attempt
    question: Can I send an anonymous beacon when a visitor tries a free tool?
  phrasing_ops: 6
  slug: slideforge-dev-tools-free-tier-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The translate API from slideforge-dev — 2 operation(s) for translate.
  name: slideforge-dev Translate API
  phrasing_intents:
  - id: translate_upload_v1_translate_post
    intent: Translate a PowerPoint file into another language
    question: How do I translate an uploaded PowerPoint into German while keeping the formatting?
  - id: translate_from_job_v1_translate_from_job_post
    intent: Translate an existing job's PowerPoint
    question: Can I translate a PowerPoint that was already generated by SlideForge without uploading the file?
  phrasing_ops: 2
  slug: slideforge-dev-translate-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The ui-feedback API from slideforge-dev — 1 operation(s) for ui-feedback.
  name: slideforge-dev UI Feedback API
  phrasing_intents:
  - id: submit_widget_rating_v1_ui_feedback__job_id__post
    intent: Rate a rendered job
    question: How do I record a star rating for a job my agent rendered?
  phrasing_ops: 1
  slug: slideforge-dev-ui-feedback-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The ui-telemetry API from slideforge-dev — 1 operation(s) for ui-telemetry.
  name: slideforge-dev UI Telemetry API
  phrasing_intents:
  - id: record_event_v1_ui_telemetry__job_id__post
    intent: Record a UI interaction event for a job
    question: How do I log a user's click or edit inside a slide editor job?
  phrasing_ops: 1
  slug: slideforge-dev-ui-telemetry-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The ui-upload API from slideforge-dev — 4 operation(s) for ui-upload.
  name: slideforge-dev UI Upload API
  phrasing_intents:
  - id: upload_pptx_for_translate_v1_ui_upload_pptx_post
    intent: Translate a PowerPoint from the iframe
    question: How does the iframe send a PPTX to be translated?
  - id: upload_theme_template_v1_ui_upload_theme_post
    intent: Upload a brand theme PPTX
    question: Can I upload a company template PPTX so all slides render on my brand theme?
  - id: upload_pdf_v1_ui_upload_pdf_post
    intent: Convert a PDF to editable slides
    question: How do I convert a PDF into editable PowerPoint slides?
  - id: upload_recreate_v1_ui_upload_recreate_post
    intent: Recreate a slide image as editable
    question: How do I turn a slide image from the MCP Apps iframe into an editable PowerPoint slide?
  phrasing_ops: 4
  slug: slideforge-dev-ui-upload-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The usage API from slideforge-dev — 1 operation(s) for usage.
  name: slideforge-dev Usage API
  phrasing_intents:
  - id: get_usage_v1_usage_get
    intent: Summarize my usage and cost
    question: How many slides have I generated and what have they cost?
  phrasing_ops: 1
  slug: slideforge-dev-usage-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The wallet API from slideforge-dev — 2 operation(s) for wallet.
  name: slideforge-dev Wallet API
  phrasing_intents:
  - id: wallet_info_v1_wallet_get
    intent: Get my wallet balance and recent transactions
    question: What is my current wallet balance and last 20 transactions?
  - id: get_me_v1_me_get
    intent: Get my identity and wallet balance
    question: Which user is my API key authenticated as, and what is their wallet balance?
  phrasing_ops: 2
  slug: slideforge-dev-wallet-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The webhooks API from slideforge-dev — 4 operation(s) for webhooks.
  name: slideforge-dev Webhooks API
  phrasing_intents:
  - id: list_webhooks_v1_webhooks_get
    intent: List my webhook subscriptions
    question: Which webhooks am I subscribed to?
  - id: create_webhook_v1_webhooks_post
    intent: Subscribe a URL to events
    question: How do I get job events pushed to my server?
  - id: get_webhook_v1_webhooks__webhook_id__get
    intent: Get a webhook and its deliveries
    question: Has my webhook endpoint received any events yet?
  - id: delete_webhook_v1_webhooks__webhook_id__delete
    intent: Deactivate a webhook
    question: How do I stop a webhook from sending events?
  - id: test_webhook_v1_webhooks__webhook_id__test_post
    intent: Send a test event to a webhook
    question: How do I check my webhook endpoint is reachable?
  - id: list_deliveries_v1_webhooks__webhook_id__deliveries_get
    intent: View a webhook's delivery history
    question: Did my webhook endpoint fail to receive any events?
  phrasing_ops: 6
  slug: slideforge-dev-webhooks-api
- baseURL: https://api.slideforge.dev
  baseurl_source: declared
  description: The workflows API from slideforge-dev — 7 operation(s) for workflows.
  name: slideforge-dev Workflows API
  phrasing_intents:
  - id: consulting_deck_v1_workflows_consulting_deck_post
    intent: Generate a consulting slide deck from a topic
    question: How do I turn a consulting topic into a finished slide deck?
  - id: list_workflows_v1_workflows__get
    intent: List available slide workflows
    question: What slide workflows are registered?
  - id: agile_sprint_retrospective_v1_workflows_agile_sprint_retrospective_post
    intent: Generate a sprint retrospective deck
    question: How do I generate a sprint retrospective for my team?
  - id: agile_executive_snapshot_v1_workflows_agile_executive_snapshot_post
    intent: Generate an executive snapshot report
    question: How do I get a quick RAG status snapshot for executives?
  - id: agile_sprint_review_v1_workflows_agile_sprint_review_post
    intent: Generate a sprint review deck
    question: How do I generate a sprint review for stakeholders?
  - id: agile_pi_progress_v1_workflows_agile_pi_progress_post
    intent: Generate a PI progress report
    question: How do I generate a Program Increment progress report?
  - id: agile_portfolio_health_v1_workflows_agile_portfolio_health_post
    intent: Generate a portfolio health deck
    question: How do I generate a cross-portfolio health report for executives?
  phrasing_ops: 7
  slug: slideforge-dev-workflows-api
artifact_total: 112
common:
- group: other
  href: https://artifacts.apis.io/slideforge-dev/capabilities/slideforge-dev-capability-edges.yml
  title: slideforge-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/slideforge-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slideforge-dev/agentic-access/slideforge-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slideforge-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/slideforge-dev/plans/slideforge-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slideforge-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slideforge-dev/rules/slideforge-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/slideforge-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/slideforge-dev/json-ld/slideforge-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slideforge-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/slideforge-dev/vocabulary/slideforge-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slideforge-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slideforge-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slideforge-dev/data-model/slideforge-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slideforge-dev-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://slideforge.dev/trust
- group: auth
  href: https://artifacts.apis.io/slideforge-dev/authentication/slideforge-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slideforge-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/slideforge-dev/errors/slideforge-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slideforge-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slideforge-dev/conformance/slideforge-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slideforge-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slideforge-dev/llms/slideforge-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slideforge-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/slideforge-dev/a2a/slideforge-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/slideforge-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/slideforge-dev/well-known/slideforge-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slideforge-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/slideforge-dev/hosts/slideforge-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slideforge-dev-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://slideforge.dev/support
- group: other
  title: ''
  type: Leadership
  url: https://slideforge.dev/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.slideforge.dev</code
- group: auth
  href: https://artifacts.apis.io/slideforge-dev/security/slideforge-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/slideforge-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/slideforge-dev/security/slideforge-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slideforge-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slideforge.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://slideforge.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://slideforge.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://slideforge.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://slideforge.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://slideforge.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slideforge.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slideforge.dev/privacy
- group: start
  title: ''
  type: SignUp
  url: https://slideforge.dev/sign-up
- group: commercial
  href: https://artifacts.apis.io/slideforge-dev/terms/slideforge-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/slideforge-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/slideforge-dev/privacy/slideforge-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/slideforge-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/slideforge-dev/compliance/slideforge-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/slideforge-dev-compliance.yml
- group: docs
  href: https://artifacts.apis.io/slideforge-dev/ai-preferences/slideforge-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/slideforge-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/slideforge-dev/data-license/slideforge-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/slideforge-dev-data-license.yml
created: '2026-10-31'
description: SlideForge is a controllable rendering engine for PowerPoint presentations, offering an API and Model Context Protocol (MCP) that lets AI agents and developers generate board‑grade PPTX files from structured intents or code. The service provides over 200 slide‑template layouts, integrates with Claude, Cursor, and other AI models, and includes pricing, documentation, templates, and a web console for testing. Operated by Smart Data Brokers GmbH in Zurich, Switzerland, SlideForge targets developers building AI‑driven slide generation workflows.
finops:
- has_sources: true
  method: derived
  name: slideforge-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: slideforge-dev-finops
  template: false
image: https://slideforge.dev/og-image.png
json_schemas:
- name: AgileWorkflowRequest
  property_count: 7
  slug: slideforge-dev-agile-workflow-request
- name: AnalyzeImageRequest
  property_count: 3
  slug: slideforge-dev-analyze-image-request
- name: AttributionRequest
  property_count: 8
  slug: slideforge-dev-attribution-request
- name: AuthorizeRequest
  property_count: 5
  slug: slideforge-dev-authorize-request
- name: AutoTopupSettings
  property_count: 4
  slug: slideforge-dev-auto-topup-settings
- name: BillingProfile
  property_count: 8
  slug: slideforge-dev-billing-profile
- name: Body_deck_combine_v1_deck_combine_post
  property_count: 1
  slug: slideforge-dev-body-deck-combine-v1-deck-combine-post
- name: Body_free_combine_powerpoint_v1_tools_combine_powerpoint_post
  property_count: 1
  slug: slideforge-dev-body-free-combine-powerpoint-v1-tools-combine-powerpoint-post
- name: Body_free_pdf_to_pptx_v1_tools_pdf_to_pptx_post
  property_count: 1
  slug: slideforge-dev-body-free-pdf-to-pptx-v1-tools-pdf-to-pptx-post
- name: Body_public_pdf_analyze_v1_tools_pdf_analyze_post
  property_count: 1
  slug: slideforge-dev-body-public-pdf-analyze-v1-tools-pdf-analyze-post
- name: Body_translate_upload_v1_translate_post
  property_count: 11
  slug: slideforge-dev-body-translate-upload-v1-translate-post
- name: Body_upload_brand_template_v1_brands_upload_post
  property_count: 3
  slug: slideforge-dev-body-upload-brand-template-v1-brands-upload-post
- name: Body_upload_image_endpoint_v1_assets_image_post
  property_count: 1
  slug: slideforge-dev-body-upload-image-endpoint-v1-assets-image-post
- name: Body_upload_logo_endpoint_v1_assets_logo_post
  property_count: 1
  slug: slideforge-dev-body-upload-logo-endpoint-v1-assets-logo-post
- name: Body_upload_pdf_v1_ui_upload_pdf_post
  property_count: 1
  slug: slideforge-dev-body-upload-pdf-v1-ui-upload-pdf-post
- name: Body_upload_pptx_for_translate_v1_ui_upload_pptx_post
  property_count: 1
  slug: slideforge-dev-body-upload-pptx-for-translate-v1-ui-upload-pptx-post
- name: Body_upload_recreate_v1_ui_upload_recreate_post
  property_count: 1
  slug: slideforge-dev-body-upload-recreate-v1-ui-upload-recreate-post
- name: Body_upload_theme_template_v1_ui_upload_theme_post
  property_count: 1
  slug: slideforge-dev-body-upload-theme-template-v1-ui-upload-theme-post
- name: CatalogDetail
  property_count: 15
  slug: slideforge-dev-catalog-detail
- name: CatalogResponse
  property_count: 5
  slug: slideforge-dev-catalog-response
- name: CheckoutRequest
  property_count: 1
  slug: slideforge-dev-checkout-request
- name: CodePreviewRequest
  property_count: 2
  slug: slideforge-dev-code-preview-request
- name: CompileRequest
  property_count: 4
  slug: slideforge-dev-compile-request
- name: ConnectionUpdate
  property_count: 3
  slug: slideforge-dev-connection-update
- name: ConsultingDeckRequest
  property_count: 8
  slug: slideforge-dev-consulting-deck-request
- name: CreateBrandRequest
  property_count: 3
  slug: slideforge-dev-create-brand-request
- name: CreateKeyRequest
  property_count: 1
  slug: slideforge-dev-create-key-request
- name: DeckForkRequest
  property_count: 3
  slug: slideforge-dev-deck-fork-request
- name: DeckFromJobsRequest
  property_count: 6
  slug: slideforge-dev-deck-from-jobs-request
- name: DeckQueued
  property_count: 3
  slug: slideforge-dev-deck-queued
- name: DeckRequest
  property_count: 16
  slug: slideforge-dev-deck-request
- name: DeckUpdateRequest
  property_count: 4
  slug: slideforge-dev-deck-update-request
- name: DeletionRequestResponse
  property_count: 4
  slug: slideforge-dev-deletion-request-response
- name: DeletionStatusResponse
  property_count: 3
  slug: slideforge-dev-deletion-status-response
- name: EventRequest
  property_count: 3
  slug: slideforge-dev-event-request
- name: FeedbackSubmit
  property_count: 7
  slug: slideforge-dev-feedback-submit
- name: FromUrlRequest
  property_count: 3
  slug: slideforge-dev-from-url-request
- name: ImageGenerateRequest
  property_count: 4
  slug: slideforge-dev-image-generate-request
- name: InspectRequest
  property_count: 3
  slug: slideforge-dev-inspect-request
- name: InspectResponse
  property_count: 11
  slug: slideforge-dev-inspect-response
- name: IntentDeckRequest
  property_count: 15
  slug: slideforge-dev-intent-deck-request
- name: IntentRenderRequest
  property_count: 42
  slug: slideforge-dev-intent-render-request
- name: IssueInvoiceRequest
  property_count: 1
  slug: slideforge-dev-issue-invoice-request
- name: JobStatus
  property_count: 21
  slug: slideforge-dev-job-status
- name: NewVersionRequest
  property_count: 1
  slug: slideforge-dev-new-version-request
- name: PdfAnalysis
  property_count: 9
  slug: slideforge-dev-pdf-analysis
- name: PlanCheckoutRequest
  property_count: 1
  slug: slideforge-dev-plan-checkout-request
- name: PlanOverflowRequest
  property_count: 1
  slug: slideforge-dev-plan-overflow-request
- name: ProceedRequest
  property_count: 11
  slug: slideforge-dev-proceed-request
- name: ProvisionRequest
  property_count: 3
  slug: slideforge-dev-provision-request
- name: RepairRequest
  property_count: 6
  slug: slideforge-dev-repair-request
- name: RepairResponse
  property_count: 9
  slug: slideforge-dev-repair-response
- name: ReportWorkflowFromDeckRequest
  property_count: 4
  slug: slideforge-dev-report-workflow-from-deck-request
- name: ReportWorkflowRunRequest
  property_count: 6
  slug: slideforge-dev-report-workflow-run-request
- name: ReportWorkflowSaveRequest
  property_count: 3
  slug: slideforge-dev-report-workflow-save-request
- name: SandboxRenderRequest
  property_count: 19
  slug: slideforge-dev-sandbox-render-request
- name: SetCodeRequest
  property_count: 1
  slug: slideforge-dev-set-code-request
- name: ToolAttempt
  property_count: 4
  slug: slideforge-dev-tool-attempt
- name: TriageRequest
  property_count: 3
  slug: slideforge-dev-triage-request
- name: VariantPreviewRequest
  property_count: 1
  slug: slideforge-dev-variant-preview-request
- name: WebhookCreate
  property_count: 3
  slug: slideforge-dev-webhook-create
jsonld:
- class_count: 86
  name: Slideforge Dev Context
  property_count: 254
  slug: slideforge-dev-context
layout: provider
modified: '2026-10-31'
name: slideforge-dev
nav: Providers
network: true
overview: 'slideforge-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Account API, Admin API, Analyze API, and 39 more. Tagged areas include Company, Artificial Intelligence, Presentation, and MCP.


  The slideforge-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  slideforge-dev''s developer surface includes authentication, support, documentation, API reference, getting-started guide, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: slideforge-dev Plans Pricing
  plan_count: 4
  slug: slideforge-dev-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: slideforge-dev API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: slideforge-dev-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.19
  coverage:
    artifact_dirs: 39
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/slideforge-dev/slideforge-dev-2026-11-03T143331.png
security:
- kind: authentication
  name: slideforge-dev Authentication
  slug: slideforge-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: slideforge-dev Domain Security
  slug: slideforge-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: slideforge-dev Trust Center
  slug: slideforge-dev-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 1
skills:
- name: getting-started
  slug: slideforge-dev-getting_started
  url: https://artifacts.apis.io/slideforge-dev/skills/slideforge-dev-getting_started.md
slug: slideforge-dev
tags:
- Company
- Artificial Intelligence
- Presentation
- MCP
website: https://slideforge.dev/
---
