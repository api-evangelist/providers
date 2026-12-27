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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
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
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 4
  name: Grade Agentic Access
  operation_count: 114
  slug: gradetv-agentic-access
  summary_line: 114 operations · 48 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Admin API from Grade — 12 operation(s) for admin.
  name: Grade Admin API
  phrasing_intents:
  - id: get_api_admin_catalogo_estado
    intent: Check IPTV catalog counts and last reload
    question: How many channels and streams are in the live catalog versus staging?
  - id: get_api_admin_catalogo_slugs
    intent: List published channel slugs
    question: What public slug does each channel have?
  - id: post_api_admin_catalogo_inicio
    intent: Start a catalog reload
    question: How do I begin a catalog reload?
  - id: post_api_admin_catalogo_lote
    intent: Load a batch of catalog rows into staging
    question: How do I load channel or stream rows into staging?
  - id: post_api_admin_guia_lote
    intent: Load a day's TV schedule for up to 500 channels
    question: How do I load the EPG grabber's schedule for one day?
  - id: post_api_admin_guia_fim
    intent: Record the EPG grabber's results
    question: How do I mark the EPG grabber as finished?
  - id: get_api_admin_logos_mortas
    intent: List channels whose logo source failed
    question: Which channels have dead logo sources?
  - id: post_api_admin_logos_overrides
    intent: Override channel logos
    question: How do I force a specific logo URL for a channel?
  phrasing_ops: 12
  slug: gradetv-admin-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Apis.json API from Grade — 1 operation(s) for apis.json.
  name: Grade Apis.json API
  phrasing_intents:
  - id: get_apis_json
    intent: Get the APIs.json index
    question: Where is the APIs.json index that tools like APIs.io use?
  phrasing_ops: 1
  slug: gradetv-apis-json-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Auth API from Grade — 4 operation(s) for auth.
  name: Grade Auth API
  phrasing_intents:
  - id: auth_start
    intent: Send a 6-digit code to email for login or signup
    question: How do I get a code to sign in or create a GradeTV account?
  - id: auth_verify
    intent: Verify the code and get a session
    question: How do I turn the 6-digit code into a session?
  - id: post_api_auth_claim
    intent: Claim a guest invite on an existing session
    question: How do I claim a guest invite from another device without a code?
  - id: post_api_auth_logout
    intent: End the current session
    question: How do I log out of my session?
  phrasing_ops: 4
  slug: gradetv-auth-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Billing API from Grade — 1 operation(s) for billing.
  name: Grade Billing API
  phrasing_intents:
  - id: billing
    intent: Read current prices and chat limits
    question: What is the current price of a chat month?
  phrasing_ops: 1
  slug: gradetv-billing-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Categories API from Grade — 2 operation(s) for categories.
  name: Grade Categories API
  phrasing_intents:
  - id: get_api_categories
    intent: List IPTV categories
    question: Which categories are available for my IPTV feed?
  - id: create_category
    intent: Create a folder in my library
    question: How do I create a folder in my IPTV library?
  - id: patch_api_categories_by_id
    intent: Rename a library folder
    question: Can I rename a folder in my library?
  - id: delete_api_categories_by_id
    intent: Delete a library folder
    question: How do I delete a folder and everything in it?
  phrasing_ops: 4
  slug: gradetv-categories-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Channels API from Grade — 5 operation(s) for channels.
  name: Grade Channels API
  phrasing_intents:
  - id: search_channels
    intent: Procurar canais de TV e rádio
    question: Como encontro canais de TV de um país ou idioma?
  - id: get_channel
    intent: Ver um canal com seus streams
    question: Onde consigo os links de stream de um canal?
  - id: channel_health
    intent: Ver por que um canal falha
    question: Por que um canal está fora do ar para mim?
  - id: get_channel_guide
    intent: Ver a programação de um canal
    question: O que está no ar agora num canal?
  - id: list_comments
    intent: Listar comentários de um canal
    question: Quais comentários foram postados no canal?
  - id: post_comment
    intent: Comentar um canal
    question: Como deixo um comentário sobre um canal?
  phrasing_ops: 6
  slug: gradetv-channels-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Chat API from Grade — 3 operation(s) for chat.
  name: Grade Chat API
  phrasing_intents:
  - id: chat_history
    intent: Read the latest messages in a chat channel
    question: What messages have been sent in a chat channel recently?
  - id: chat_send
    intent: Send a message to a chat channel
    question: How do I post a message in a chat channel without opening a WebSocket?
  - id: chat_pass
    intent: Buy or confirm the monthly chat pass
    question: How do I buy the monthly chat pass?
  - id: get_api_chat_by_channel_id_ws
    intent: Connect to a chat channel's WebSocket
    question: How do I connect to a chat channel's WebSocket with presence?
  phrasing_ops: 4
  slug: gradetv-chat-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Cities API from Grade — 1 operation(s) for cities.
  name: Grade Cities API
  phrasing_intents:
  - id: list_cities
    intent: List cities with TV or radio channels
    question: Which cities have TV channels I can tune into?
  phrasing_ops: 1
  slug: gradetv-cities-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Comments API from Grade — 1 operation(s) for comments.
  name: Grade Comments API
  phrasing_intents:
  - id: delete_comment
    intent: Delete a comment I posted
    question: How do I delete a comment I posted?
  phrasing_ops: 1
  slug: gradetv-comments-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Contact API from Grade — 1 operation(s) for contact.
  name: Grade Contact API
  phrasing_intents:
  - id: contact
    intent: Contact a producer
    question: How do I contact a producer to pitch a project?
  phrasing_ops: 1
  slug: gradetv-contact-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Countries API from Grade — 1 operation(s) for countries.
  name: Grade Countries API
  phrasing_intents:
  - id: list_countries
    intent: List countries with playable channels
    question: Which countries have playable TV channels?
  phrasing_ops: 1
  slug: gradetv-countries-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Credito API from Grade — 1 operation(s) for credito.
  name: Grade Credito API
  phrasing_intents:
  - id: post_api_credito
    intent: Buy prepaid credit
    question: How do I buy more prepaid credit?
  - id: get_api_credito
    intent: Check prepaid credit balance and movements
    question: How much prepaid credit do I have left?
  phrasing_ops: 2
  slug: gradetv-credito-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The F API from Grade — 3 operation(s) for f.
  name: Grade F API
  phrasing_intents:
  - id: get_f_by_token_library_formato
    intent: Get a user's full library feed
    question: How do I get the full playlist of a user's library?
  - id: get_f_by_token_c_by_categoria_formato
    intent: Get a library folder's feed
    question: How do I get just one folder of a user's library?
  - id: get_f_by_token_c_by_categoria_g_by_grupo_formato
    intent: Get a library sub-aba feed
    question: How do I get the playlist for one sub-aba of a library?
  phrasing_ops: 3
  slug: gradetv-f-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Favorites API from Grade — 2 operation(s) for favorites.
  name: Grade Favorites API
  phrasing_intents:
  - id: list_favorites
    intent: List my favorite channels
    question: Which channels have I favorited?
  - id: add_favorite
    intent: Favorite a channel
    question: How do I add a channel to my favorites?
  - id: remove_favorite
    intent: Remove a favorite channel
    question: How do I unfavorite a channel?
  phrasing_ops: 3
  slug: gradetv-favorites-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Geo API from Grade — 1 operation(s) for geo.
  name: Grade Geo API
  phrasing_intents:
  - id: geo
    intent: Detect the caller's country and language
    question: Which country and language does the API detect for the caller?
  phrasing_ops: 1
  slug: gradetv-geo-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Grade API from Grade — 1 operation(s) for grade.
  name: Grade Grade API
  phrasing_intents:
  - id: api_index
    intent: Browse the Grade API index
    question: What does the Grade API index document contain?
  phrasing_ops: 1
  slug: gradetv-grade-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Groups API from Grade — 2 operation(s) for groups.
  name: Grade Groups API
  phrasing_intents:
  - id: create_group
    intent: Create a sub-aba in a folder
    question: How do I add a new sub-aba to a folder?
  - id: delete_api_groups_by_id
    intent: Delete a sub-aba and its channels
    question: How do I remove a sub-aba and all its channels?
  phrasing_ops: 2
  slug: gradetv-groups-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Guest API from Grade — 1 operation(s) for guest.
  name: Grade Guest API
  phrasing_intents:
  - id: create_guest
    intent: Create a guest account
    question: How do I get a guest token to save my watched history?
  phrasing_ops: 1
  slug: gradetv-guest-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Health API from Grade — 1 operation(s) for health.
  name: Grade Health API
  phrasing_intents:
  - id: health
    intent: Check service liveness and build
    question: Is the GradeTV service up right now?
  phrasing_ops: 1
  slug: gradetv-health-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The History API from Grade — 2 operation(s) for history.
  name: Grade History API
  phrasing_intents:
  - id: get_history
    intent: List watched channels
    question: Which channels have I watched most recently?
  - id: record_watch
    intent: Record a watched channel
    question: How do I log that I watched a channel?
  - id: clear_history
    intent: Clear the whole watch history
    question: Can I wipe all my watched channels at once?
  - id: forget_watch
    intent: Remove a watched channel
    question: How do I remove one channel from my history?
  phrasing_ops: 4
  slug: gradetv-history-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Items API from Grade — 3 operation(s) for items.
  name: Grade Items API
  phrasing_intents:
  - id: add_item
    intent: Add a channel to a library sub-tab
    question: How do I put a channel from the catalog into a sub-tab of my library?
  - id: delete_api_items_by_id
    intent: Remove a channel from a sub-tab
    question: How do I take a channel out of a sub-tab without removing it from the catalog?
  - id: post_api_items_by_id_play
    intent: Mark a channel as last played in a sub-tab
    question: How do I mark a channel as the last one I played in a sub-tab?
  phrasing_ops: 3
  slug: gradetv-items-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Keys API from Grade — 2 operation(s) for keys.
  name: Grade Keys API
  phrasing_intents:
  - id: mint_key
    intent: Create an API key for an agent
    question: How do I give an agent a permanent API key?
  - id: get_api_keys
    intent: List my API keys
    question: Which API keys have I created, and which ones are revoked?
  - id: delete_api_keys_by_id
    intent: Revoke an API key
    question: How do I revoke a leaked API key?
  phrasing_ops: 3
  slug: gradetv-keys-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Languages API from Grade — 1 operation(s) for languages.
  name: Grade Languages API
  phrasing_intents:
  - id: list_languages
    intent: List languages with channels
    question: Which languages have TV channels available?
  phrasing_ops: 1
  slug: gradetv-languages-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Library API from Grade — 1 operation(s) for library.
  name: Grade Library API
  phrasing_intents:
  - id: get_library
    intent: List the owner's library
    question: What folders, tabs and channels does the owner's library contain?
  phrasing_ops: 1
  slug: gradetv-library-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Logos API from Grade — 1 operation(s) for logos.
  name: Grade Logos API
  phrasing_intents:
  - id: get_logos_by_id
    intent: Get a channel logo for the card
    question: Where do I get the logo for a channel to show on the card?
  phrasing_ops: 1
  slug: gradetv-logos-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The M API from Grade — 1 operation(s) for m.
  name: Grade M API
  phrasing_intents:
  - id: get_api_m_by_ticket
    intent: Stream a video through the legacy relay
    question: What happened to the old video stream pass-through?
  phrasing_ops: 1
  slug: gradetv-m-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Mcp API from Grade — 1 operation(s) for mcp.
  name: Grade MCP API
  phrasing_intents:
  - id: post_mcp
    intent: Connect to the MCP server over HTTP
    question: How do I connect to the MCP server over HTTP?
  phrasing_ops: 1
  slug: gradetv-mcp-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Me API from Grade — 1 operation(s) for me.
  name: Grade Me API
  phrasing_intents:
  - id: me
    intent: Get my account and library
    question: Which email is my session signed in with?
  phrasing_ops: 1
  slug: gradetv-me-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Metrics API from Grade — 1 operation(s) for metrics.
  name: Grade Metrics API
  phrasing_intents:
  - id: get_api_metrics
    intent: Get usage and payment metrics for the last 7 days
    question: How many visits and plays has my app had in the last week?
  phrasing_ops: 1
  slug: gradetv-metrics-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Networks API from Grade — 1 operation(s) for networks.
  name: Grade Networks API
  phrasing_intents:
  - id: list_networks
    intent: List TV and radio networks
    question: Which TV and radio networks carry channels I can watch?
  phrasing_ops: 1
  slug: gradetv-networks-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Nsfw API from Grade — 1 operation(s) for nsfw.
  name: Grade Nsfw API
  phrasing_intents:
  - id: nsfw_pass_buy
    intent: Buy an adult content pass
    question: How do I buy a 30-day adult content pass?
  - id: nsfw_pass_status
    intent: Check my adult content pass
    question: Is my adult content pass still active?
  phrasing_ops: 2
  slug: gradetv-nsfw-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Nsfw Consent API from Grade — 1 operation(s) for nsfw consent.
  name: Grade Nsfw Consent API
  phrasing_intents:
  - id: nsfw_consent_status
    intent: Check my adult content consent
    question: Have I given age and content consent for adult channels?
  - id: nsfw_consent_accept
    intent: Accept adult content terms and confirm age
    question: How do I get past the 403 nsfw_consent_required error on adult channels?
  - id: nsfw_consent_revoke
    intent: Revoke adult content consent
    question: How do I close the adult content gate again?
  phrasing_ops: 3
  slug: gradetv-nsfw-consent-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Okf API from Grade — 1 operation(s) for okf.
  name: Grade Okf API
  phrasing_intents:
  - id: get_okf_by_arquivo
    intent: Read an OKF bundle file
    question: How do I read a single file from an Open Knowledge Format bundle?
  phrasing_ops: 1
  slug: gradetv-okf-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Play Report API from Grade — 1 operation(s) for play report.
  name: Grade Play Report API
  phrasing_intents:
  - id: report_play
    intent: Report whether a channel played or failed
    question: Did my stream of a channel actually play or fail?
  phrasing_ops: 1
  slug: gradetv-play-report-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Play Reports API from Grade — 1 operation(s) for play reports.
  name: Grade Play Reports API
  phrasing_intents:
  - id: play_reports
    intent: Investigate a channel's playback reports
    question: Why can't I see a channel's IP address in the public health check?
  phrasing_ops: 1
  slug: gradetv-play-reports-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Producers API from Grade — 1 operation(s) for producers.
  name: Grade Producers API
  phrasing_intents:
  - id: producer_services
    intent: Get the content offer for producers
    question: What content is available for producers to broadcast?
  phrasing_ops: 1
  slug: gradetv-producers-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Qualities API from Grade — 1 operation(s) for qualities.
  name: Grade Qualities API
  phrasing_intents:
  - id: list_qualities
    intent: List stream qualities in the catalog
    question: What bitrates and qualities are available in the stream catalog?
  phrasing_ops: 1
  slug: gradetv-qualities-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The S API from Grade — 1 operation(s) for s.
  name: Grade S API
  phrasing_intents:
  - id: get_api_s_by_id
    intent: Get a stream hop for a channel
    question: How do I get the M3U playlist URL for a channel?
  phrasing_ops: 1
  slug: gradetv-s-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Subdivisions API from Grade — 1 operation(s) for subdivisions.
  name: Grade Subdivisions API
  phrasing_intents:
  - id: list_subdivisions
    intent: List TV and radio subdivisions
    question: Which states and provinces have a TV channel available?
  phrasing_ops: 1
  slug: gradetv-subdivisions-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Tags API from Grade — 1 operation(s) for tags.
  name: Grade Tags API
  phrasing_intents:
  - id: list_tags
    intent: List radio station tags
    question: What radio station tags are available in a given country?
  phrasing_ops: 1
  slug: gradetv-tags-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The Visit API from Grade — 1 operation(s) for visit.
  name: Grade Visit API
  phrasing_intents:
  - id: post_api_visit
    intent: Ping the visit counter
    question: How do I increment the daily visit counter?
  phrasing_ops: 1
  slug: gradetv-visit-api
- baseURL: https://gradetv.net
  baseurl_source: spec
  description: The .well Known API from Grade — 1 operation(s) for .well known.
  name: Grade .well Known API
  phrasing_intents:
  - id: get_well_known_by_arquivo
    intent: Read the well-known discovery file
    question: What does the well-known file for a given name return?
  phrasing_ops: 1
  slug: gradetv-well-known-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The Account API from Grade — 7 operation(s) for account.
  name: Grade Account API
  phrasing_intents:
  - id: get_api_account_profile
    intent: Read my account profile
    question: What are my account preferences like name, locale and theme?
  - id: get_api_account_avatar
    intent: Get my account profile photo
    question: Where can I download my profile picture?
  - id: get_api_account_keys
    intent: List my API keys
    question: Which API keys do I have in this product?
  - id: post_api_account_keys_create
    intent: Create an API key
    question: How do I generate an API key for a script?
  - id: post_api_account_keys_revoke
    intent: Revoke an API key
    question: How do I stop an API key from working?
  - id: get_api_account_apps
    intent: List connected apps
    question: Which apps have access to my account?
  - id: post_api_account_apps_revoke
    intent: Disconnect an app
    question: How do I revoke an app's access to my account?
  phrasing_ops: 7
  slug: gradetv-account-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent.json API from Grade — 1 operation(s) for agent.json.
  name: Grade Agent.json API
  phrasing_intents:
  - id: get_agent_json
    intent: Get the agent card
    question: What identity and operator does the agent card carry?
  phrasing_ops: 1
  slug: gradetv-agent-json-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The Erro Cliente API from Grade — 1 operation(s) for erro cliente.
  name: Grade Erro Cliente API
  phrasing_intents:
  - id: post_api_erro_cliente
    intent: Report a browser error from the interface
    question: How do I send a JavaScript error from the browser interface?
  phrasing_ops: 1
  slug: gradetv-erro-cliente-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The Funil API from Grade — 3 operation(s) for funil.
  name: Grade Funil API
  phrasing_intents:
  - id: post_api_funil
    intent: Report a visit funnel batch
    question: How do I send a batch of funnel events from the page itself?
  - id: get_api_funil_arquivos
    intent: List funnel log days
    question: Which days of funnel data are stored in the app?
  - id: get_api_funil_arquivo
    intent: Read a funnel log part
    question: Can I read a part of a funnel log day from a byte offset?
  phrasing_ops: 3
  slug: gradetv-funil-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The Legacy API from Grade — 1 operation(s) for legacy.
  name: Grade Legacy API
  phrasing_intents:
  - id: legacy_stream
    intent: Get metadata for a legacy stream
    question: How do I get the legacy URL for a stream without logging in?
  phrasing_ops: 1
  slug: gradetv-legacy-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The Pagamento API from Grade — 1 operation(s) for pagamento.
  name: Grade Pagamento API
  phrasing_intents:
  - id: post_api_pagamento_aberto
    intent: Report a payment charge became visible
    question: How do I report that a charge has become visible to the user?
  phrasing_ops: 1
  slug: gradetv-pagamento-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Partners API from Grade — 1 operation(s) for partners.
  name: Grade Partners API
  phrasing_intents:
  - id: get_api_partners
    intent: Get partnership and sponsorship slots
    question: What is the suggested price for a product slot in the house catalog?
  phrasing_ops: 1
  slug: gradetv-partners-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The Pay API from Grade — 1 operation(s) for pay.
  name: Grade Pay API
  phrasing_intents:
  - id: get_pay
    intent: Open the pay pass with the TV code
    question: How do I pay for a TV program using the code shown on screen?
  phrasing_ops: 1
  slug: gradetv-pay-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Pricing API from Grade — 1 operation(s) for pricing.
  name: Grade Pricing API
  phrasing_intents:
  - id: pricing
    intent: Get current prices and free allowances
    question: What are the current prices and free allowances for GradeTV?
  phrasing_ops: 1
  slug: gradetv-pricing-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Programacao API from Grade — 3 operation(s) for programacao.
  name: Grade Programacao API
  phrasing_intents:
  - id: list_programacao
    intent: List TV and radio channels with schedules
    question: Which TV and radio channels have a collected schedule?
  - id: get_programacao
    intent: Get a channel's schedule for today and history
    question: What is on a channel today and in the recent past?
  - id: get_programacao_dia
    intent: Get a channel's schedule for one day
    question: What is on a channel on a specific day?
  phrasing_ops: 3
  slug: gradetv-programacao-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The TV API from Grade — 6 operation(s) for tv.
  name: Grade TV API
  phrasing_intents:
  - id: get_api_tv_tela_js
    intent: Load the activation screen behavior
    question: How does the activation screen load its JavaScript behavior?
  - id: tv_state
    intent: Check a TV activation code
    question: Is the TV activation code still active?
  - id: get_api_tv_by_codigo_ws
    intent: Follow TV activation over WebSocket
    question: Can I follow the TV activation confirmation over WebSocket?
  - id: tv_pass
    intent: Buy a TV network pass
    question: How do I buy a 30-day TV pass for 0.10 USDC?
  - id: get_api_tv_by_codigo_aviso_formato
    intent: Get the TV activation notice image or video
    question: Can I get the TV notice as a PNG with a QR code?
  - id: get_api_tv_hop_playlist
    intent: Check the list server's pass allowance
    question: Does the list server confirm my pass before serving the playlist?
  phrasing_ops: 6
  slug: gradetv-tv-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  description: The Vitrine API from Grade — 4 operation(s) for vitrine.
  name: Grade Vitrine API
  phrasing_intents:
  - id: get_api_vitrine
    intent: Get public product metrics
    question: How many agents and usage does the product have right now?
  - id: get_api_vitrine_operador
    intent: Get the operator dashboard document
    question: What does the operator dashboard show about the product?
  - id: get_api_vitrine_painel
    intent: Get the house dashboard
    question: What does the house dashboard show for each app?
  - id: get_api_vitrine_cursores
    intent: Get resolved-error cursor per product
    question: When did the operator last resolve the borda and cli errors?
  phrasing_ops: 4
  slug: gradetv-vitrine-api
- baseURL: https://gradetv.net
  baseurl_source: declared
  conformant_ops: 1
  description: The GradeTV API from Grade, for gradetv.
  name: Grade Grade TV API
  phrasing_intents:
  - id: api_index
    intent: Browse the Grade TV API index
    question: What languages does the Grade TV API support?
  phrasing_ops: 1
  slug: gradetv-gradetv-api
artifact_total: 67
common:
- group: other
  href: https://artifacts.apis.io/gradetv/capabilities/gradetv-capability-edges.yml
  title: Grade Business Capability Map
  type: CapabilityMap
  url: capabilities/gradetv-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://gradetv.net/mcp
- group: company
  title: ''
  type: Website
  url: https://gradetv.net
- group: build
  href: https://artifacts.apis.io/gradetv/mcp/gradetv-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gradetv-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gradetv/mcp/gradetv-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gradetv-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gradetv/well-known/gradetv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gradetv-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gradetv/well-known/gradetv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gradetv-security.txt
- group: auth
  href: https://artifacts.apis.io/gradetv/security/gradetv-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gradetv-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gradetv/conformance/gradetv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gradetv-conformance.yml
- group: design
  href: https://artifacts.apis.io/gradetv/errors/gradetv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gradetv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gradetv/lifecycle/gradetv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gradetv-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gradetv/conventions/gradetv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gradetv-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/gradetv/plans/gradetv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gradetv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gradetv/rate-limits/gradetv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gradetv-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gradetv/data-model/gradetv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gradetv-data-model.yml
- group: other
  href: https://artifacts.apis.io/gradetv/overlays/gradetv-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gradetv-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gradetv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://gradetv.net/api/billing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gradetv.net/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gradetv.net/privacidade
- group: start
  title: ''
  type: GettingStarted
  url: https://gradetv.net/como-usar
- group: agent
  href: https://artifacts.apis.io/gradetv/agentic-access/gradetv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gradetv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gradetv/security/gradetv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gradetv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gradetv/security/gradetv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradetv-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gradetv/authentication/gradetv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gradetv-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/gradetv/terms/gradetv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gradetv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gradetv/privacy/gradetv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gradetv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gradetv/eligibility/gradetv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gradetv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gradetv/ai-preferences/gradetv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gradetv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gradetv/data-license/gradetv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gradetv-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gradetv.net/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gradetv.net/.well-known/skills/index.json
created: '2026-09-05'
description: A searchable directory of public/free-to-air TV and radio broadcasts (sourced from iptv-org) plus a personal, URL-addressable media library with exportable feeds (M3U, M3U8, JSON, XSPF), EPG guide, per-channel health scores, and live chat. Exposes a REST API with OpenAPI 3.1, a hosted MCP server, and llms.txt agent docs.
finops:
- has_sources: true
  method: derived
  name: Grade Finops
  primary_unit: chat
  service_category: ''
  slug: gradetv-finops
  template: false
image: https://gradetv.net/icon.svg
layout: provider
mcp_servers:
- description: ''
  name: Grade MCP Server
  slug: mcp
modified: '2026-09-05'
name: Grade
nav: Providers
network: true
overview: 'Grade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Admin API, Apis.json API, Auth API, and 52 more. Tagged areas include IPTV, Streaming, Live TV, Live Radio, and Media Catalog.


  The Grade catalog on APIs.io includes 1 Spectral governance ruleset.


  Grade''s developer surface includes pricing, getting-started guide, authentication, and 29 more developer resources.'
plans:
- name: Grade Plans Pricing
  plan_count: 2
  slug: gradetv-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Grade Rate Limits
  slug: gradetv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Grade API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 12
  slug: gradetv-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 51.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.97
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 59.2
    developer_ergonomics: 41.3
    discoverability: 73.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 78.2
      total: 55
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/gradetv/gradetv-2026-10-11T105008.png
security:
- kind: authentication
  name: Grade Authentication
  slug: gradetv-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Grade Domain Security
  slug: gradetv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grade Vulnerability Disclosure
  slug: gradetv-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Build a personal library and export it as M3U feeds
  slug: gradetv-build-library-and-feeds
  url: https://artifacts.apis.io/gradetv/skills/gradetv-build-library-and-feeds.md
- name: Find a live TV or radio channel and check it actually plays
  slug: gradetv-find-and-check-channel
  url: https://artifacts.apis.io/gradetv/skills/gradetv-find-and-check-channel.md
- name: Pay for chat, NSFW or producer contact with x402
  slug: gradetv-paid-actions-x402
  url: https://artifacts.apis.io/gradetv/skills/gradetv-paid-actions-x402.md
slug: gradetv
tags:
- IPTV
- Streaming
- Live TV
- Live Radio
- Media Catalog
- Broadcast Metadata
- EPG
- TV Guide
- Content Aggregation
- Agent-Native
- MCP
- x402
- Micropayments
- Brazil
website: https://gradetv.net
---
