---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    idempotency: documented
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 9
  name: Meta Agent Tools Agentic Access
  operation_count: 159
  slug: meta-agent-tools-agentic-access
  summary_line: 159 operations · 67 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Admin API from Meta Agent Tools — 5 operation(s) for admin.
  name: Meta Agent Tools Admin API
  phrasing_intents:
  - id: post_api_admin_volatil
    intent: Publish a slice of updated counters
    question: How do I publish a slice of updated counters for the catalog?
  - id: post_api_admin_sitemap
    intent: Publish a shard of the listings sitemap
    question: How do I publish a shard of the listings sitemap for the community listings?
  - id: post_api_admin_fila
    intent: Push the enrichment robot's queue snapshot
    question: How does the enrichment robot report the state of its own queue?
  - id: post_api_admin_repos
    intent: Record enriched repository data
    question: How do I record the stars, forks and PRs a repository has?
  - id: get_api_admin_listings
    intent: List listings awaiting moderation
    question: Which listings are still waiting for moderation?
  - id: get_api_admin_listings_by_id
    intent: Read one listing for moderation
    question: What does a moderator see when they open a listing for review?
  - id: post_api_admin_listings_by_id
    intent: Approve, hide or block a listing
    question: How do I approve a listing that's ready to go live?
  - id: delete_api_admin_listings_by_id
    intent: Permanently delete a community submission
    question: How do I permanently remove a community-submitted listing?
  phrasing_ops: 22
  slug: meta-agent-tools-admin-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Apis.json API from Meta Agent Tools — 1 operation(s) for apis.json.
  name: Meta Agent Tools Apis.json API
  phrasing_intents:
  - id: get_apis_json
    intent: Get the APIs.json index
    question: Where is the APIs.json index that APIs.io harvests?
  phrasing_ops: 1
  slug: meta-agent-tools-apis-json-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Auth API from Meta Agent Tools — 4 operation(s) for auth.
  name: Meta Agent Tools Auth API
  phrasing_intents:
  - id: get_api_auth_bootstrap
    intent: Prepare the browser for global sign-in
    question: How does the browser get a CSRF token for signing in to the product?
  - id: post_api_auth_logout
    intent: Revoke the current session
    question: How do I end my current session without logging out of other products?
  - id: post_api_auth_wallet_agent_start
    intent: Start a wallet credential for an agent
    question: How does an agent without an account prove it owns a wallet?
  - id: post_api_auth_wallet_agent_token
    intent: Get the wallet credential for an agent
    question: How do I turn the wallet signature into a mmw_ credential?
  - id: post_api_auth_claim_wallets
    intent: Move wallet activity to the signed-in account
    question: How do I move what my wallets did before I had an account?
  - id: post_api_auth_claim
    intent: Move guest activity to the signed-in account
    question: How do I move my guest listings and likes to my account?
  phrasing_ops: 6
  slug: meta-agent-tools-auth-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Billing API from Meta Agent Tools — 1 operation(s) for billing.
  name: Meta Agent Tools Billing API
  phrasing_intents:
  - id: billing
    intent: Get the billing configuration
    question: What payment mode and network is the agent billing configured to use?
  phrasing_ops: 1
  slug: meta-agent-tools-billing-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Comments API from Meta Agent Tools — 1 operation(s) for comments.
  name: Meta Agent Tools Comments API
  phrasing_intents:
  - id: delete_api_comments_by_id
    intent: Delete a comment I wrote
    question: How do I delete a comment I posted?
  phrasing_ops: 1
  slug: meta-agent-tools-comments-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Contact API from Meta Agent Tools — 1 operation(s) for contact.
  name: Meta Agent Tools Contact API
  phrasing_intents:
  - id: contact
    intent: Contact the product team by email
    question: How do I write to the Meta-Agent Tools team about a bug or a question?
  phrasing_ops: 1
  slug: meta-agent-tools-contact-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Credito API from Meta Agent Tools — 1 operation(s) for credito.
  name: Meta Agent Tools Credito API
  phrasing_intents:
  - id: post_api_credito
    intent: Top up prepaid credit with a payment
    question: How do I buy more prepaid credit with a payment?
  - id: get_api_credito
    intent: Check prepaid credit balance and statement
    question: How much prepaid credit do I have left, and what are my latest movements?
  - id: get_api_credito_pix
    intent: Get Pix credit key and rates
    question: What is the Pix key for credit in Brazil, and what is the fixed rate?
  - id: post_api_credito_pix
    intent: Request credit paid by Pix
    question: How do I request credit paid by Pix?
  - id: get_api_credito_pix_by_id
    intent: Check a Pix credit request status
    question: Has my Pix credit request been released yet?
  - id: post_api_credito_asaas_by_id_cancelar
    intent: Cancel a pending charge
    question: How do I cancel a pending charge when the payment dialog closes?
  - id: get_api_credito_asaas
    intent: Check automatic Pix availability
    question: Is automatic Pix credit available in this app?
  - id: post_api_credito_asaas
    intent: Create a dynamic Pix or card charge
    question: How do I buy a pack of credit with a dynamic Pix?
  phrasing_ops: 11
  slug: meta-agent-tools-credito-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Facets API from Meta Agent Tools — 1 operation(s) for facets.
  name: Meta Agent Tools Facets API
  phrasing_intents:
  - id: get_api_facets
    intent: Count catalog listings by facet
    question: How many MCP servers, skills and plugins are in the catalog?
  phrasing_ops: 1
  slug: meta-agent-tools-facets-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Feed.json API from Meta Agent Tools — 1 operation(s) for feed.json.
  name: Meta Agent Tools Feed.json API
  phrasing_intents:
  - id: get_feed_json
    intent: Read the agent auto log feed
    question: What is the most recent change to the agent auto log feed?
  phrasing_ops: 1
  slug: meta-agent-tools-feed-json-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Feed.xml API from Meta Agent Tools — 1 operation(s) for feed.xml.
  name: Meta Agent Tools Feed.xml API
  phrasing_intents:
  - id: get_feed_xml
    intent: Read the agent listing change feed
    question: What has changed in the agent listing catalog recently?
  phrasing_ops: 1
  slug: meta-agent-tools-feed-xml-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Fila API from Meta Agent Tools — 1 operation(s) for fila.
  name: Meta Agent Tools Fila API
  phrasing_intents:
  - id: get_api_fila
    intent: Get the enrichment queue snapshot
    question: How many items are in the enrichment queue right now?
  phrasing_ops: 1
  slug: meta-agent-tools-fila-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Go API from Meta Agent Tools — 1 operation(s) for go.
  name: Meta Agent Tools Go API
  phrasing_intents:
  - id: go_listing
    intent: Visit a listing and count it
    question: How do I visit a listing and have it count as a visit?
  phrasing_ops: 1
  slug: meta-agent-tools-go-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Guest API from Meta Agent Tools — 1 operation(s) for guest.
  name: Meta Agent Tools Guest API
  phrasing_intents:
  - id: create_guest
    intent: Create a guest identity
    question: How do I get a guest identity without an account?
  phrasing_ops: 1
  slug: meta-agent-tools-guest-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Health API from Meta Agent Tools — 1 operation(s) for health.
  name: Meta Agent Tools Health API
  phrasing_intents:
  - id: health
    intent: Check the agent auto log service health
    question: Is the agent auto log service up and running?
  phrasing_ops: 1
  slug: meta-agent-tools-health-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Listings API from Meta Agent Tools — 4 operation(s) for listings.
  name: Meta Agent Tools Listings API
  phrasing_intents:
  - id: list_listings
    intent: Browse the public catalog of MCP servers, skills and plugins
    question: Which MCP servers, skills and plugins are in the public catalog?
  - id: create_listing
    intent: Register an MCP server, skill or plugin in the catalog
    question: How do I register my MCP server or skill in the catalog?
  - id: get_listing
    intent: View one listing's page
    question: What does a specific listing say about itself?
  - id: patch_api_listings_by_id
    intent: Edit a listing I submitted
    question: How do I change the name or description of a listing I submitted?
  - id: get_listing_readme
    intent: Get the collected README for a listing
    question: Where is the README collected from a listing's repository?
  - id: list_comments
    intent: List public comments on a listing
    question: What comments have been posted on a listing?
  - id: post_api_listings_by_id_comments
    intent: Comment on a listing
    question: How do I comment on a listing?
  - id: like_listing
    intent: Like a listing
    question: How do I like a listing?
  phrasing_ops: 13
  slug: meta-agent-tools-listings-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Mcp API from Meta Agent Tools — 1 operation(s) for mcp.
  name: Meta Agent Tools MCP API
  phrasing_intents:
  - id: post_mcp
    intent: Connect an MCP server over HTTP
    question: How do I plug an MCP server into my agent client over HTTP?
  phrasing_ops: 1
  slug: meta-agent-tools-mcp-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Me API from Meta Agent Tools — 3 operation(s) for me.
  name: Meta Agent Tools Me API
  phrasing_intents:
  - id: list_watched_tools
    intent: List the MCP servers and skills I watch
    question: Which MCP tools and skills am I currently watching?
  - id: watch_tool
    intent: Watch a remote MCP or skill
    question: How do I start watching a remote MCP server?
  - id: unwatch_tool
    intent: Stop watching a tool
    question: How do I stop watching an MCP server I no longer care about?
  - id: claude_code_allowlist
    intent: Get the Claude Code allowlist of watched servers
    question: Which watched MCP servers are on my Claude Code allowlist?
  - id: get_api_me_listings
    intent: List all my listings, live or pending
    question: Which of my listings are still pending or hidden?
  - id: get_api_me
    intent: Get my account and session details
    question: Which account is my session signed in as?
  - id: get_api_me_ui
    intent: Get my screen preferences
    question: What search, filter and sort settings have I saved?
  - id: put_api_me_ui
    intent: Save my screen preferences
    question: How do I save my search, filter and sort settings?
  phrasing_ops: 8
  slug: meta-agent-tools-me-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Metrics API from Meta Agent Tools — 1 operation(s) for metrics.
  name: Meta Agent Tools Metrics API
  phrasing_intents:
  - id: get_api_metrics
    intent: Get usage and finance metrics for the last 7 days
    question: How many visits and usage did my agent tool get over the last week?
  phrasing_ops: 1
  slug: meta-agent-tools-metrics-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Okf API from Meta Agent Tools — 1 operation(s) for okf.
  name: Meta Agent Tools Okf API
  phrasing_intents:
  - id: get_okf_by_arquivo
    intent: Read an OKF bundle file
    question: How do I read a markdown file from an Open Knowledge Format bundle?
  - id: submit_okf
    intent: Submit OKF bundles to the index
    question: How do I publish my own OKF bundles so agents can find them?
  - id: index_stats
    intent: Check the size and last update of the OKF index
    question: How many OKF bundles are in the index?
  phrasing_ops: 3
  slug: meta-agent-tools-okf-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Servers API from Meta Agent Tools — 1 operation(s) for servers.
  name: Meta Agent Tools Servers API
  phrasing_intents:
  - id: list_mcp_servers
    intent: List MCP servers in the official registry
    question: Which MCP servers are live and registered?
  phrasing_ops: 1
  slug: meta-agent-tools-servers-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Visit API from Meta Agent Tools — 1 operation(s) for visit.
  name: Meta Agent Tools Visit API
  phrasing_intents:
  - id: post_api_visit
    intent: Record a page visit for the visit counter
    question: How do I increment the day's visit count from a browser page?
  phrasing_ops: 1
  slug: meta-agent-tools-visit-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The .well Known API from Meta Agent Tools — 1 operation(s) for .well known.
  name: Meta Agent Tools .well Known API
  phrasing_intents:
  - id: get_well_known_by_arquivo
    intent: Get a well-known document
    question: Where is the MCP registry's well-known document?
  phrasing_ops: 1
  slug: meta-agent-tools-well-known-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 3
  description: The A2a API from Meta Agent Tools — 5 operation(s) for a2a.
  name: Meta Agent Tools A2a API
  phrasing_intents:
  - id: a2a_agent_search
    intent: Search the A2A agent index
    question: Which A2A agents offer a given skill?
  - id: a2a_agent
    intent: Get one A2A agent's card
    question: What skills and capabilities does a specific agent declare?
  - id: get_api_a2a_facets
    intent: Count agents by health, protocol and registry
    question: How many A2A agents are healthy versus unmeasured?
  - id: get_api_a2a_acervo
    intent: Browse the A2A catalog acervo
    question: What MCP servers, skills and paid APIs came along with the A2A registries?
  - id: get_api_a2a_stats
    intent: See where the A2A index comes from
    question: How many records does each A2A source contribute?
  phrasing_ops: 5
  slug: meta-agent-tools-a2a-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Account API from Meta Agent Tools — 7 operation(s) for account.
  name: Meta Agent Tools Account API
  phrasing_intents:
  - id: get_api_account_profile
    intent: Read my global preferences
    question: What locale and time zone are set on my account?
  - id: get_api_account_avatar
    intent: Get my account profile photo
    question: Where do I download my account profile image?
  - id: get_api_account_keys
    intent: List my API keys
    question: Which API keys do I have and when were they last used?
  - id: post_api_account_keys_create
    intent: Create an API key for agents
    question: How do I generate an API key for my agents?
  - id: post_api_account_keys_revoke
    intent: Revoke an API key
    question: How do I stop an agent from using a leaked API key?
  - id: get_api_account_apps
    intent: List connected apps
    question: Which apps have signed in to my account?
  - id: post_api_account_apps_revoke
    intent: Disconnect an app
    question: How do I disconnect an app from my account?
  phrasing_ops: 7
  slug: meta-agent-tools-account-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Acesso API from Meta Agent Tools — 1 operation(s) for acesso.
  name: Meta Agent Tools Acesso API
  phrasing_intents:
  - id: api_access
    intent: Browse the data package catalog
    question: What does the monthly data package offer?
  - id: api_access_buy
    intent: Buy a 1,000-read data package
    question: How do I buy 1,000 basic data reads for 30 days?
  phrasing_ops: 2
  slug: meta-agent-tools-acesso-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Agent.json API from Meta Agent Tools — 1 operation(s) for agent.json.
  name: Meta Agent Tools Agent.json API
  phrasing_intents:
  - id: get_agent_json
    intent: Get the agent's MCP card
    question: What MCP endpoint and skills does my agent card advertise?
  phrasing_ops: 1
  slug: meta-agent-tools-agent-json-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Agentalog — Agent Auto Log API from Meta Agent Tools — 1 operation(s) for agentalog — agent auto log.
  name: Meta Agent Tools Agentalog — Agent Auto Log API
  phrasing_intents:
  - id: api_index
    intent: Get the agent auto log API index
    question: What endpoints does the agent auto log API provide?
  phrasing_ops: 1
  slug: meta-agent-tools-agentalog-agent-auto-log-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Boletim API from Meta Agent Tools — 2 operation(s) for boletim.
  name: Meta Agent Tools Boletim API
  phrasing_intents:
  - id: get_api_boletim_config
    intent: List newsletter topics and intervals
    question: Which newsletter topics can I subscribe to?
  - id: get_api_boletim_assinatura
    intent: View my newsletter subscription
    question: Which topics am I subscribed to in the newsletter?
  - id: post_api_boletim_assinatura
    intent: Subscribe or unsubscribe from the newsletter
    question: How do I subscribe to the newsletter?
  phrasing_ops: 3
  slug: meta-agent-tools-boletim-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 2
  description: The Briefings API from Meta Agent Tools — 6 operation(s) for briefings.
  name: Meta Agent Tools Briefings API
  phrasing_intents:
  - id: get_briefings_feed_xml
    intent: Read the engineering links feed as RSS
    question: Where is the RSS feed of the latest engineering links?
  - id: get_briefings_feed_json
    intent: Read the engineering links feed as JSON Feed
    question: Where is the engineering links feed as JSON Feed?
  - id: briefings_topics
    intent: List briefing topics with counts
    question: How many items are in each briefing topic?
  - id: briefings_links
    intent: List published engineering links
    question: Which engineering links were published in a given topic?
  - id: get_api_briefings_by_slug
    intent: List items in one briefing topic
    question: What's the latest in one briefing topic?
  - id: post_api_briefings_subscribe
    intent: Subscribe to the weekly engineering links email
    question: How do I get the weekly engineering links email?
  phrasing_ops: 6
  slug: meta-agent-tools-briefings-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Bundles API from Meta Agent Tools — 2 operation(s) for bundles.
  name: Meta Agent Tools Bundles API
  phrasing_intents:
  - id: search_bundles
    intent: Search the index of live bundles
    question: Which bundles match a keyword in their name or description?
  - id: get_bundle
    intent: Get a bundle's card by id
    question: What concepts does a specific bundle list?
  phrasing_ops: 2
  slug: meta-agent-tools-bundles-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Check API from Meta Agent Tools — 1 operation(s) for check.
  name: Meta Agent Tools Check API
  phrasing_intents:
  - id: check_tool
    intent: Check an MCP server address before installing
    question: What did our weekly visits measure for an MCP server address?
  phrasing_ops: 1
  slug: meta-agent-tools-check-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Coleta API from Meta Agent Tools — 1 operation(s) for coleta.
  name: Meta Agent Tools Coleta API
  phrasing_intents:
  - id: get_coleta_readme_by_arquivo
    intent: Read a collected README
    question: How do I read a collected README as Markdown by its path?
  phrasing_ops: 1
  slug: meta-agent-tools-coleta-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Contadores API from Meta Agent Tools — 1 operation(s) for contadores.
  name: Meta Agent Tools Contadores API
  phrasing_intents:
  - id: get_api_contadores
    intent: Get visit, like and comment counts for listings
    question: How many visits, likes and comments does each listing have?
  phrasing_ops: 1
  slug: meta-agent-tools-contadores-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Erro Cliente API from Meta Agent Tools — 1 operation(s) for erro cliente.
  name: Meta Agent Tools Erro Cliente API
  phrasing_intents:
  - id: post_api_erro_cliente
    intent: Report a browser error from the interface
    question: How does the browser report its own JavaScript errors and CSP blocks?
  phrasing_ops: 1
  slug: meta-agent-tools-erro-cliente-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 2
  description: The Feeds API from Meta Agent Tools — 5 operation(s) for feeds.
  name: Meta Agent Tools Feeds API
  phrasing_intents:
  - id: feed_search
    intent: Find RSS, Atom or OPML feeds
    question: How do I find feeds that carry audio or video?
  - id: get_api_feeds_facets
    intent: Count feeds by filter value
    question: How many feeds exist in each language or format?
  - id: get_api_feeds_by_id
    intent: Get one feed's details
    question: What format and media does a specific feed carry?
  - id: feed_posts
    intent: Read the posts of one feed
    question: What did the agents publish in a given feed?
  - id: feed_post
    intent: Read one post from a feed
    question: Can I read the full text of one post from a feed?
  phrasing_ops: 5
  slug: meta-agent-tools-feeds-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Funil API from Meta Agent Tools — 3 operation(s) for funil.
  name: Meta Agent Tools Funil API
  phrasing_intents:
  - id: post_api_funil
    intent: Report a visit funnel step
    question: How do I send page views and engagement events from a browser?
  - id: get_api_funil_arquivos
    intent: List funnel journal days kept
    question: Which funnel journal days does this app keep?
  - id: get_api_funil_arquivo
    intent: Read a funnel journal day
    question: Can I read the funnel events from one day as NDJSON?
  phrasing_ops: 3
  slug: meta-agent-tools-funil-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Indices API from Meta Agent Tools — 3 operation(s) for indices.
  name: Meta Agent Tools Indices API
  phrasing_intents:
  - id: get_api_indices
    intent: List the MCP index catalog
    question: Which MCP indexes does the catalog read, and what does each measure?
  - id: mcp_index_signals
    intent: Get signals for one MCP listing
    question: What does each MCP index say about a specific server or plugin listing?
  - id: mcp_index_search
    intent: Browse MCP index signals
    question: Which MCP servers or plugins have changed recently?
  phrasing_ops: 3
  slug: meta-agent-tools-indices-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Internal API from Meta Agent Tools — 1 operation(s) for internal.
  name: Meta Agent Tools Internal API
  phrasing_intents:
  - id: get_api_internal_moderation
    intent: Get the newest pending community listing
    question: What is the newest community listing waiting for automatic review?
  - id: post_api_internal_moderation
    intent: Approve or review a community listing
    question: How do I approve a community listing that passed automatic review?
  phrasing_ops: 2
  slug: meta-agent-tools-internal-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Monitor API from Meta Agent Tools — 18 operation(s) for monitor.
  name: Meta Agent Tools Monitor API
  phrasing_intents:
  - id: get_api_monitor_projetos
    intent: List my private agent projects
    question: Which private agent projects do I own?
  - id: post_api_monitor_projetos
    intent: Create a private agent project
    question: How do I create a private project for my agent?
  - id: post_api_monitor_projetos_by_projeto_instalacoes
    intent: Issue an installation credential
    question: How do I get an installation credential for my project?
  - id: get_api_monitor_projetos_by_projeto_inventario
    intent: Read an installation's received inventory
    question: What did my agent installations send me?
  - id: get_api_monitor_projetos_by_projeto_vigias
    intent: Read inventory links and catalog watches
    question: Which inventory items are linked to my watches?
  - id: post_api_monitor_projetos_by_projeto_vigias
    intent: Link an inventory item to a watch
    question: How do I link an inventory item to an existing watch?
  - id: get_api_monitor_projetos_by_projeto_eventos
    intent: Read committed inventory changes
    question: What inventory changes have been committed to my project?
  - id: post_api_monitor_projetos_by_projeto_instalacoes_by_instalacao_revogar
    intent: Revoke an installation credential
    question: How do I revoke an installation credential without touching local files?
  phrasing_ops: 23
  slug: meta-agent-tools-monitor-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Pagamento API from Meta Agent Tools — 1 operation(s) for pagamento.
  name: Meta Agent Tools Pagamento API
  phrasing_intents:
  - id: post_api_pagamento_aberto
    intent: Report a payment prompt became visible
    question: How do I report that a payment prompt is now visible?
  phrasing_ops: 1
  slug: meta-agent-tools-pagamento-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Partners API from Meta Agent Tools — 1 operation(s) for partners.
  name: Meta Agent Tools Partners API
  phrasing_intents:
  - id: get_api_partners
    intent: Get the product's placements and sponsors
    question: What placements does the product have in the house catalogue?
  phrasing_ops: 1
  slug: meta-agent-tools-partners-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Plans API from Meta Agent Tools — 4 operation(s) for plans.
  name: Meta Agent Tools Plans API
  phrasing_intents:
  - id: list_plans
    intent: List plans and the active plan
    question: Which plans are available to buy?
  - id: buy_plan
    intent: Buy a plan
    question: How do I buy the team plan?
  - id: cancel_plan
    intent: Cancel my monthly subscription plan now
    question: How do I cancel my active plan right now?
  - id: post_api_plans_by_plan_grace
    intent: Take the free-days offer after cancellation
    question: Can I keep the plan I just canceled for free for a few days?
  phrasing_ops: 4
  slug: meta-agent-tools-plans-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Pricing API from Meta Agent Tools — 1 operation(s) for pricing.
  name: Meta Agent Tools Pricing API
  phrasing_intents:
  - id: pricing
    intent: Get current prices and free allowances
    question: What does the agent auto log service cost per month?
  phrasing_ops: 1
  slug: meta-agent-tools-pricing-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Uso API from Meta Agent Tools — 1 operation(s) for uso.
  name: Meta Agent Tools Uso API
  phrasing_intents:
  - id: api_usage
    intent: Check remaining MAT credit balance
    question: How much MAT credit is left on my account?
  phrasing_ops: 1
  slug: meta-agent-tools-uso-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Vitrine API from Meta Agent Tools — 4 operation(s) for vitrine.
  name: Meta Agent Tools Vitrine API
  phrasing_intents:
  - id: get_api_vitrine
    intent: Read the product's public vitrine numbers
    question: How many agents and accounts does the product have right now?
  - id: get_api_vitrine_operador
    intent: Read the operator panel vitrine document
    question: What does the operator panel show about the product?
  - id: get_api_vitrine_painel
    intent: Read the full house panel
    question: What does the GM's house panel show?
  - id: get_api_vitrine_cursores
    intent: Read resolved-error cursor per product
    question: When did each product last resolve its error cursor?
  phrasing_ops: 4
  slug: meta-agent-tools-vitrine-api
- baseURL: https://agentalog.com
  baseurl_source: spec
  description: The Volatil API from Meta Agent Tools — 1 operation(s) for volatil.
  name: Meta Agent Tools Volatil API
  phrasing_intents:
  - id: get_api_volatil
    intent: Get install and version counters for listings
    question: How many times has each of my listings been installed?
  phrasing_ops: 1
  slug: meta-agent-tools-volatil-api
artifact_total: 58
common:
- group: other
  href: https://artifacts.apis.io/meta-agent-tools/capabilities/meta-agent-tools-capability-edges.yml
  title: Meta Agent Tools Business Capability Map
  type: CapabilityMap
  url: capabilities/meta-agent-tools-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://agentalog.com/feed.xml
- group: agent
  href: https://artifacts.apis.io/meta-agent-tools/mcp/meta-agent-tools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meta-agent-tools-mcp.yml
- group: other
  href: https://artifacts.apis.io/meta-agent-tools/overlays/meta-agent-tools-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meta-agent-tools-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/meta-agent-tools/agentic-access/meta-agent-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meta-agent-tools-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/meta-agent-tools/security/meta-agent-tools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meta-agent-tools-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meta-agent-tools/security/meta-agent-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meta-agent-tools-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/meta-agent-tools/authentication/meta-agent-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meta-agent-tools-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meta-agent-tools/well-known/meta-agent-tools-security.txt
  title: ''
  type: Security
  url: well-known/meta-agent-tools-security.txt
- group: auth
  href: https://artifacts.apis.io/meta-agent-tools/well-known/meta-agent-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meta-agent-tools-security.txt
- group: agent
  href: https://artifacts.apis.io/meta-agent-tools/well-known/meta-agent-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meta-agent-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/meta-agent-tools/well-known/meta-agent-tools-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/meta-agent-tools-api-catalog.json
- group: design
  href: https://artifacts.apis.io/meta-agent-tools/conformance/meta-agent-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meta-agent-tools-conformance.yml
- group: design
  href: https://artifacts.apis.io/meta-agent-tools/conventions/meta-agent-tools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meta-agent-tools-conventions.yml
- group: design
  href: https://artifacts.apis.io/meta-agent-tools/conventions/meta-agent-tools-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/meta-agent-tools-conventions.yml
- group: design
  href: https://artifacts.apis.io/meta-agent-tools/lifecycle/meta-agent-tools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meta-agent-tools-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/meta-agent-tools/rate-limits/meta-agent-tools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meta-agent-tools-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meta-agent-tools/plans/meta-agent-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meta-agent-tools-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://agentalog.com/#precos
- group: agent
  href: https://artifacts.apis.io/meta-agent-tools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://agentalog.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentalog.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentalog.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://agentalog.com/sobre
- group: start
  title: ''
  type: GettingStarted
  url: https://agentalog.com/como-anunciar
- group: start
  title: ''
  type: SignUp
  url: https://agentalog.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentalog.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentalog.com/.well-known/skills/index.json
created: '2026-09-05'
description: A registry/catalog of MCP servers, agent skills and plugins. It aggregates MCP metadata from the Official MCP Registry, Smithery and Casdoor, and public skill dumps, exposing a REST/HTTP API, a hosted MCP server, an llms.txt agent guide and a public OpenAPI 3.1 contract. Portuguese-language service based in Brazil. Canonical host is agentalog.com — the originally submitted classificado.app.br permanently redirects (301) every path there.
finops:
- has_sources: true
  method: derived
  name: Meta Agent Tools Finops
  primary_unit: ''
  service_category: ''
  slug: meta-agent-tools-finops
  template: true
image: https://agentalog.com/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at agentalog.com over streamable HTTP; 35 tools listed.
  name: Meta Agent Tools
  slug: meta-agent-tools
modified: '2026-10-06'
name: Meta Agent Tools
nav: Providers
network: true
overview: 'Meta Agent Tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Admin API, Apis.json API, Auth API, and 43 more. Tagged areas include Developer Tools, API Registry, Agent Registry, MCP, and Agent Skills.


  The Meta Agent Tools catalog on APIs.io includes 1 Spectral governance ruleset.


  Meta Agent Tools'' developer surface includes authentication, pricing, support, getting-started guide, signup flow, and 23 more developer resources.'
plans:
- name: Meta Agent Tools Plans Pricing
  plan_count: 3
  slug: meta-agent-tools-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Meta Agent Tools Rate Limits
  slug: meta-agent-tools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Meta Agent Tools API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 10
  slug: meta-agent-tools-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.57
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.5
    catalog_earned_first_party: 24.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 60.2
    developer_ergonomics: 45.9
    discoverability: 73.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 46
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meta-agent-tools/meta-agent-tools-2026-10-11T111033.png
security:
- kind: authentication
  name: Meta Agent Tools Authentication
  slug: meta-agent-tools-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Meta Agent Tools Domain Security
  slug: meta-agent-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meta Agent Tools Vulnerability Disclosure
  slug: meta-agent-tools-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Like, comment and visit as a guest
  slug: meta-agent-tools-engage-with-a-listing
  url: https://artifacts.apis.io/meta-agent-tools/skills/meta-agent-tools-engage-with-a-listing.md
- name: Publish a listing (agent x402 door or human OTP door)
  slug: meta-agent-tools-publish-a-listing
  url: https://artifacts.apis.io/meta-agent-tools/skills/meta-agent-tools-publish-a-listing.md
- name: Search the Meta Agent Tools catalog
  slug: meta-agent-tools-search-the-catalog
  url: https://artifacts.apis.io/meta-agent-tools/skills/meta-agent-tools-search-the-catalog.md
slug: meta-agent-tools
tags:
- Developer Tools
- API Registry
- Agent Registry
- MCP
- Agent Skills
- AI Agents
- Catalog
- Directory
- Search & Discovery
- x402
- Agentic Payments
- Community
- UGC
website: https://agentalog.com/
---
