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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 173
  human_in_the_loop: 7
  name: GTM API Agentic Access
  operation_count: 266
  slug: gtm-api-agentic-access
  summary_line: 266 operations · 173 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Orchestration service API.
  name: Orchestration
  slug: orchestration
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/account_shares`, served on MCP mount `id.access`.
  name: GTM API Account Shares API
  phrasing_intents:
  - id: create_account_share
    intent: Lend a connected account to another workspace
    question: How do I lend a connected account to another workspace?
  - id: list_received_account_shares
    intent: List account shares my team received
    question: What accounts has my team borrowed from other workspaces?
  - id: recall_account_share
    intent: Take a lent account back early
    question: How do I take a lent account back before the planned return date?
  - id: return_account_share
    intent: Return a borrowed account early
    question: How do I give a borrowed account back early?
  - id: search_account_shares
    intent: List account shares my team issued
    question: Which accounts has my team lent out?
  phrasing_ops: 5
  slug: gtm-api-account-shares-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/antidetect_browser_logs`, served on MCP mount `linkedin.browsers`.
  name: GTM API Antidetect Browser Logs API
  phrasing_intents:
  - id: search_antidetect_browser_logs
    intent: Search antidetect browser runtime logs
    question: What did my antidetect browsers report during a session, like proxy issues or logouts?
  phrasing_ops: 1
  slug: gtm-api-antidetect-browser-logs-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/antidetect_browser_proxies`, served on MCP mount `linkedin.browsers`.
  name: GTM API Antidetect Browser Proxies API
  phrasing_intents:
  - id: check_antidetect_browser_proxy_connectivity
    intent: Probe proxy connectivity and latency
    question: How do I test whether an antidetect browser proxy can connect?
  - id: check_antidetect_browser_proxy_location
    intent: Check proxy location and fraud flags
    question: Does this proxy exit from the country I expect?
  - id: search_antidetect_browser_proxies
    intent: Search the antidetect browser proxy pool
    question: Which antidetect browser proxies are available for my browser automation?
  phrasing_ops: 3
  slug: gtm-api-antidetect-browser-proxies-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/antidetect_browsers`, served on MCP mount `linkedin.browsers`.
  name: GTM API Antidetect Browsers API
  phrasing_intents:
  - id: create_antidetect_browser
    intent: Provision an antidetect browser
    question: How do I get a fresh GoLogin profile for my team?
  - id: check_antidetect_browser_proxy
    intent: Probe a custom proxy before using it
    question: How do I check that a proxy tuple resolves to the country I expect?
  - id: generate_cloud_browser_access_key
    intent: Mint a smart-link access key for a browser
    question: How do I share remote access to an antidetect browser with someone?
  - id: list_antidetect_browser_proxy_countries
    intent: List countries with active proxy stock
    question: Which countries have active proxies available right now?
  - id: replace_antidetect_browser_proxy
    intent: Rotate a browser onto another proxy of the same country
    question: How do I drop a flagged IP by rotating a browser onto a different proxy?
  - id: revoke_cloud_browser_access_key
    intent: Revoke a browser access key
    question: How do I cut off remote access to an antidetect browser?
  - id: run_antidetect_browser
    intent: Start an antidetect browser session
    question: How do I start an antidetect browser session?
  - id: search_antidetect_browsers
    intent: Find antidetect browsers by filter
    question: How do I find an antidetect browser by name?
  phrasing_ops: 13
  slug: gtm-api-antidetect-browsers-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/api_keys`, served on MCP mount `id.access`.
  name: GTM API API Keys API
  phrasing_intents:
  - id: create_api_key
    intent: Issue a new API key
    question: How do I issue a new API key for a team member?
  - id: get_api_keys_metrics
    intent: Count API keys by status
    question: How many API keys were issued or expired in a period?
  - id: search_api_keys
    intent: Audit the team's API keys
    question: Which API keys exist in my team and what can each do?
  - id: get_api_key
    intent: Get an API key's details
    question: What permissions and expiry does a specific API key have?
  - id: update_api_key
    intent: Rename or re-permission an API key
    question: Can I change the permissions on an existing API key?
  - id: delete_api_key
    intent: Revoke an API key
    question: How do I revoke an API key that leaked?
  - id: rotate_api_key
    intent: Rotate an API key's secret
    question: How do I rotate an API key after a leak?
  phrasing_ops: 7
  slug: gtm-api-api-keys-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/api_requests`, served on MCP mount `id.platform`.
  name: GTM API API Requests API
  phrasing_intents:
  - id: get_api_request_metrics
    intent: Get team API request metrics
    question: How many external API requests did our team make last month?
  - id: search_api_requests
    intent: Search the team's API requests
    question: What did our agents call on the external API?
  phrasing_ops: 2
  slug: gtm-api-api-requests-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_payment_methods`, served on MCP mount `id.billing`.
  name: GTM API Billing Payment Methods API
  phrasing_intents:
  - id: list_billing_payment_methods
    intent: List saved payment methods
    question: Which cards or PayPal accounts are saved for my workspace?
  - id: get_billing_payment_method_add_link
    intent: Get a link to add or replace a card
    question: How do I add a new card to my workspace?
  - id: delete_billing_payment_method
    intent: Remove a saved payment method
    question: How do I remove a saved card from my workspace?
  phrasing_ops: 3
  slug: gtm-api-billing-payment-methods-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_products`, served on MCP mount `id.billing`.
  name: GTM API Billing Products API
  phrasing_intents:
  - id: search_billing_products
    intent: Search the product catalog
    question: Which base plans and add-ons are in the product catalog?
  phrasing_ops: 1
  slug: gtm-api-billing-products-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_subscriptions`, served on MCP mount `id.billing`.
  name: GTM API Billing Subscriptions API
  phrasing_intents:
  - id: create_billing_subscription_checkout
    intent: Start a self-serve subscription purchase
    question: How do I let a customer buy a subscription through a hosted checkout?
  - id: search_billing_subscriptions
    intent: List billing subscriptions
    question: Which subscriptions does my account own?
  - id: get_billing_subscription
    intent: Get a billing subscription
    question: What price, product and team does a subscription have?
  - id: add_billing_subscription_addon
    intent: Add a recurring add-on to a subscription
    question: How do I add more add-on units to an existing subscription?
  - id: apply_billing_subscription
    intent: Apply a floating subscription to a team
    question: How do I activate a floating subscription on a team?
  - id: cancel_billing_subscription
    intent: Cancel a subscription at the end of the period
    question: How do I cancel a subscription so the team loses capacity at the end of the period?
  - id: change_billing_subscription
    intent: Upgrade or downgrade a subscription
    question: How do I upgrade a subscription to a higher bracket price?
  - id: get_billing_subscription_update_payment_method_link
    intent: Get a link to update a subscription's card
    question: How can a customer update their card when a subscription is past due?
  phrasing_ops: 14
  slug: gtm-api-billing-subscriptions-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/billing_transactions`, served on MCP mount `id.billing`.
  name: GTM API Billing Transactions API
  phrasing_intents:
  - id: get_billing_transactions_metrics
    intent: Sum money spent on billing transactions over a period
    question: How much did I spend on billing transactions this quarter?
  - id: search_billing_transactions
    intent: List billing transactions
    question: Which billing transactions have I been charged for?
  - id: get_billing_transaction
    intent: Get one billing transaction
    question: What are the items on a specific billing transaction?
  - id: get_billing_transaction_invoice
    intent: Get a PDF invoice for a billing transaction
    question: Where do I download the invoice for a billing transaction?
  phrasing_ops: 4
  slug: gtm-api-billing-transactions-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/cloud_browser_sessions`, served on MCP mount `linkedin.browsers`.
  name: GTM API Cloud Browser Sessions API
  phrasing_intents:
  - id: get_cloud_browser_sessions_metrics
    intent: Summarize cloud browser session activity
    question: How many cloud browser sessions ran on my team last month?
  - id: search_cloud_browser_sessions
    intent: Audit who connected to cloud browsers
    question: Who connected to which cloud browser and from where?
  phrasing_ops: 2
  slug: gtm-api-cloud-browser-sessions-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/cloud_browsers`, served on MCP mount `linkedin.browsers`.
  name: GTM API Cloud Browsers API
  phrasing_intents:
  - id: list_cloud_browser_team_occupancy
    intent: List cloud-browser team occupancy
    question: Which cloud-browser slots are my team currently using?
  phrasing_ops: 1
  slug: gtm-api-cloud-browsers-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/data_requests`, served on MCP mount `linkedin.data`.
  name: GTM API Data Requests API
  phrasing_intents:
  - id: search_data_requests
    intent: Search the data request history
    question: Which data requests were made for a given LinkedIn member?
  - id: get_data_request
    intent: Get one data request by sid
    question: How do I inspect a single data request from a webhook?
  phrasing_ops: 2
  slug: gtm-api-data-requests-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_activity_log`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Activity Log API
  phrasing_intents:
  - id: get_linkedin_account_activity_log_metrics
    intent: Aggregate LinkedIn plugin activity metrics
    question: What was the average plugin duration for LinkedIn account activity this week?
  - id: search_linkedin_account_activity_log
    intent: Search LinkedIn account activity log rows
    question: Why is a particular LinkedIn account failing?
  phrasing_ops: 2
  slug: gtm-api-linkedin-account-activity-log-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_block_log`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Block Log API
  phrasing_intents:
  - id: search_linkedin_account_block_log
    intent: Search LinkedIn account block logs
    question: Has any of our accounts been blocked by a target profile?
  phrasing_ops: 1
  slug: gtm-api-linkedin-account-block-log-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_quota_hits`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Quota Hits API
  phrasing_intents:
  - id: search_linkedin_account_quota_hits
    intent: List LinkedIn quota block events
    question: Has any account hit its LinkedIn connection or InMail limit?
  phrasing_ops: 1
  slug: gtm-api-linkedin-account-quota-hits-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_smart_limits`, served on MCP mount `linkedin.accounts`.
  name: GTM API Linkedin Account Smart Limits API
  phrasing_intents:
  - id: search_linkedin_account_smart_limits
    intent: Search LinkedIn account smart limits
    question: Which LinkedIn connection request and InMail limits are at their daily cap?
  - id: update_linkedin_account_smart_limit
    intent: Change a LinkedIn account smart limit
    question: How do I raise the daily cap on a LinkedIn account's InMails?
  - id: reset_linkedin_account_smart_limit_hold
    intent: Clear a LinkedIn account smart limit hold
    question: How do I resume a LinkedIn account after its smart limit hold was lifted?
  phrasing_ops: 3
  slug: gtm-api-linkedin-account-smart-limits-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_snapshots`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Snapshots API
  phrasing_intents:
  - id: search_linkedin_account_snapshots
    intent: Search LinkedIn account snapshots
    question: How do I see warmup snapshots for a LinkedIn account over time?
  phrasing_ops: 1
  slug: gtm-api-linkedin-account-snapshots-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_account_sync_runs`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Account Sync Runs API
  phrasing_intents:
  - id: get_linkedin_account_sync_runs_metrics
    intent: Get LinkedIn sync-run metrics
    question: How many LinkedIn account sync runs completed in a period?
  - id: search_linkedin_account_sync_runs
    intent: List LinkedIn account sync runs
    question: Which LinkedIn accounts are still syncing their connections?
  - id: get_linkedin_account_sync_run
    intent: Get one LinkedIn account sync run
    question: How far along is a specific LinkedIn sync run?
  phrasing_ops: 3
  slug: gtm-api-linkedin-account-sync-runs-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_accounts`, served on MCP mount `linkedin.accounts`.
  name: GTM API Linkedin Accounts API
  phrasing_intents:
  - id: search_linkedin_accounts
    intent: Find LinkedIn accounts on the team
    question: Which LinkedIn accounts on my team are signed out of LinkedIn?
  - id: get_linkedin_account
    intent: Get a LinkedIn account
    question: Is a particular LinkedIn account signed out of LinkedIn?
  - id: set_linkedin_account_label
    intent: Tag a LinkedIn account
    question: How do I tag a LinkedIn account with a private operator label?
  - id: check_linkedin_account_premium_subscription
    intent: Check a LinkedIn account's premium subscription
    question: Is a LinkedIn account still a Premium member?
  - id: check_linkedin_account_target_block
    intent: Check if a target person is reachable
    question: Can I reach a target person from this LinkedIn account?
  - id: endorse_linkedin_account_skill
    intent: Endorse a target's skills
    question: How do I warm up a target person by endorsing their skills?
  - id: endorse_linkedin_account_skill_by_id
    intent: Endorse one skill by id
    question: How do I endorse a specific skill on a 1st-degree connection?
  - id: get_linkedin_account_my_analytics
    intent: Get a LinkedIn account's creator analytics
    question: How is my creator content performing on LinkedIn?
  phrasing_ops: 33
  slug: gtm-api-linkedin-accounts-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_auto_scrape_results`, served on MCP mount `linkedin.auto-scrapes`.
  name: GTM API Linkedin Auto Scrape Results API
  phrasing_intents:
  - id: search_linkedin_auto_scrape_results
    intent: Search leads from LinkedIn auto-scraping
    question: Which people or companies has a LinkedIn auto-scraper collected?
  phrasing_ops: 1
  slug: gtm-api-linkedin-auto-scrape-results-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_auto_scrape_runs`, served on MCP mount `linkedin.auto-scrapes`.
  name: GTM API Linkedin Auto Scrape Runs API
  phrasing_intents:
  - id: search_linkedin_auto_scrape_runs
    intent: List LinkedIn auto-scrape runs
    question: Which LinkedIn auto-scrape runs discovered new leads?
  - id: get_linkedin_auto_scrape_run
    intent: Get a LinkedIn auto-scrape run
    question: How far along is a particular LinkedIn auto-scrape run?
  phrasing_ops: 2
  slug: gtm-api-linkedin-auto-scrape-runs-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_auto_scrapes`, served on MCP mount `linkedin.auto-scrapes`.
  name: GTM API Linkedin Auto Scrapes API
  phrasing_intents:
  - id: create_linkedin_auto_scrape
    intent: Start an auto-scrape of a LinkedIn search
    question: How do I keep pulling leads from a LinkedIn search link on a schedule?
  - id: search_linkedin_auto_scrapes
    intent: List auto-scrapes
    question: Which LinkedIn auto-scrapes are live or paused?
  - id: get_linkedin_auto_scrape
    intent: Get one auto-scrape
    question: When does a particular auto-scrape run next and what did it collect?
  - id: update_linkedin_auto_scrape
    intent: Change an auto-scrape's cadence or title
    question: Can I change how often an auto-scrape runs?
  - id: delete_linkedin_auto_scrape
    intent: Delete an auto-scrape
    question: How do I retire an auto-scrape for good?
  - id: pause_linkedin_auto_scrape
    intent: Pause an auto-scrape
    question: How do I stop an auto-scrape from running for a while?
  - id: resume_linkedin_auto_scrape
    intent: Resume a paused auto-scrape
    question: How do I start a paused auto-scrape running again?
  - id: run_linkedin_auto_scrape_now
    intent: Run an auto-scrape immediately
    question: Can I trigger an auto-scrape right now instead of waiting for its schedule?
  phrasing_ops: 10
  slug: gtm-api-linkedin-auto-scrapes-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_benchmarks`, served on MCP mount `linkedin.account-monitor`.
  name: GTM API Linkedin Benchmarks API
  phrasing_intents:
  - id: get_latest_linkedin_benchmark
    intent: Get the latest LinkedIn benchmark
    question: What is the most recent LinkedIn benchmark for my account?
  phrasing_ops: 1
  slug: gtm-api-linkedin-benchmarks-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_connection_invitations`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Connection Invitations API
  phrasing_intents:
  - id: get_my_latest_linkedin_connection_invitations
    intent: Refresh my pending LinkedIn connection invitations
    question: How do I get the newest inbound LinkedIn connection requests for an account?
  - id: get_linkedin_connection_invitations_metrics
    intent: Get acceptance metrics for connection invitations
    question: What is my average time to triage LinkedIn connection invitations?
  - id: search_linkedin_connection_invitations
    intent: Search inbound connection invitations
    question: Which inbound connection requests have I received on LinkedIn?
  - id: sync_my_linkedin_connection_invitations
    intent: Start a fresh sync of connection invitations
    question: How do I kick off a new sync of pending LinkedIn connection requests?
  - id: accept_linkedin_connection_invitation
    intent: Accept a LinkedIn connection invitation
    question: How do I accept an inbound connection request on LinkedIn?
  - id: ignore_linkedin_connection_invitation
    intent: Ignore a LinkedIn connection invitation
    question: How do I dismiss an inbound connection request on LinkedIn?
  phrasing_ops: 6
  slug: gtm-api-linkedin-connection-invitations-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_connection_requests`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Connection Requests API
  phrasing_intents:
  - id: check_linkedin_connection_request_sent
    intent: Check whether a LinkedIn connection request went out
    question: Has the connection request I sent to a person actually gone out?
  - id: get_my_latest_linkedin_connection_requests
    intent: List my latest LinkedIn connection requests
    question: What connection requests have I sent most recently?
  - id: get_linkedin_connection_requests_metrics
    intent: Get metrics on sent LinkedIn connection requests
    question: What are my average time to acceptance and note length for LinkedIn connection requests?
  - id: search_linkedin_connection_requests
    intent: Search sent LinkedIn connection requests
    question: Which of my connection requests were sent to a particular person?
  - id: send_linkedin_connection_request
    intent: Send a LinkedIn connection request
    question: How do I send a connection request to someone on LinkedIn?
  - id: sync_linkedin_connection_requests
    intent: Refresh my LinkedIn connection requests
    question: How do I sync my sent connection requests with LinkedIn?
  - id: withdraw_linkedin_connection_request
    intent: Withdraw a pending LinkedIn connection request
    question: Can I withdraw a connection request I sent by mistake?
  phrasing_ops: 7
  slug: gtm-api-linkedin-connection-requests-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_connections`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Connections API
  phrasing_intents:
  - id: check_linkedin_connection_degree
    intent: Check a contact's connection degree
    question: How close is a contact to me on LinkedIn?
  - id: get_my_latest_linkedin_connections
    intent: Refresh and list my newest connections
    question: How do I get the freshest connections from LinkedIn right now?
  - id: get_linkedin_connections_metrics
    intent: Get connection metrics over a period
    question: How many connections did I gain or lose this period?
  - id: search_linkedin_connections
    intent: Search my LinkedIn connections
    question: Can I search my connections by name?
  - id: sync_my_linkedin_connections
    intent: Sync my LinkedIn connections
    question: How do I kick off a fresh sync of my LinkedIn connections?
  - id: remove_linkedin_connection
    intent: Remove a connection
    question: Can I disconnect a 1st-degree connection on LinkedIn?
  phrasing_ops: 6
  slug: gtm-api-linkedin-connections-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_conversations`, served on MCP mount `linkedin.messaging`.
  name: GTM API Linkedin Conversations API
  phrasing_intents:
  - id: get_my_latest_linkedin_conversations
    intent: Read the latest LinkedIn messages
    question: How do I see my newest LinkedIn messages right now?
  - id: get_my_latest_linkedin_conversations_recruiter
    intent: Read the latest Recruiter messages
    question: How do I see my newest Recruiter inbox messages?
  - id: get_my_latest_linkedin_conversations_sales_nav
    intent: Read the latest Sales Navigator messages
    question: How do I see my newest Sales Navigator messages?
  - id: get_linkedin_conversations_metrics
    intent: Get LinkedIn conversation metrics
    question: How many new LinkedIn messages did my account receive in a period?
  - id: search_linkedin_conversations
    intent: Search LinkedIn conversations
    question: How do I find LinkedIn messages about a specific contact?
  - id: sync_my_linkedin_conversations
    intent: Backfill my LinkedIn messages
    question: How do I backfill my full LinkedIn message history?
  - id: sync_my_recruiter_conversations
    intent: Backfill my Recruiter messages
    question: How do I backfill the messages in my Recruiter inbox?
  - id: sync_my_sales_navigator_conversations
    intent: Backfill my Sales Navigator messages
    question: How do I backfill my full Sales Navigator message history?
  phrasing_ops: 16
  slug: gtm-api-linkedin-conversations-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_custom_requests`, served on MCP mount `linkedin.platform`.
  name: GTM API Linkedin Custom Requests API
  phrasing_intents:
  - id: execute_linkedin_custom_request
    intent: Run an arbitrary LinkedIn call under my account
    question: How do I apply to a job on LinkedIn through the API?
  phrasing_ops: 1
  slug: gtm-api-linkedin-custom-requests-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_enrichment`, served on MCP mount `linkedin.enrichment`.
  name: GTM API Linkedin Enrichment API
  phrasing_intents:
  - id: enrich_linkedin_company_lite_profile
    intent: Get a company's name, industry and logo
    question: Can I get just a company's name, industry and logo without the full profile?
  - id: enrich_linkedin_company_posts
    intent: Read a company's own feed
    question: Can I read the posts a company has published on its own page?
  - id: enrich_linkedin_company_profile
    intent: Get a company's full profile
    question: Can I get a company's HQ, industry and about text?
  - id: enrich_linkedin_company_public_identifier
    intent: Resolve a company id to its vanity slug
    question: How do I turn a LinkedIn company id into its vanity slug?
  - id: enrich_linkedin_get_activity_urn_by_url
    intent: Resolve a post URL to its activity URN
    question: Can I turn a LinkedIn post permalink into its stable activity URN?
  - id: enrich_linkedin_person_basic_profile
    intent: Get a person's name, headline and location
    question: Can I get a person's first name, last name and headline without their full profile?
  - id: enrich_linkedin_person_certifications
    intent: Get a person's licenses and certifications
    question: Can I see a person's licenses and certifications?
  - id: enrich_linkedin_person_comment_activity
    intent: Read a person's comments on other posts
    question: Can I see what a person has commented on?
  phrasing_ops: 22
  slug: gtm-api-linkedin-enrichment-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_followers`, served on MCP mount `linkedin.network`.
  name: GTM API Linkedin Followers API
  phrasing_intents:
  - id: get_my_latest_linkedin_followers
    intent: Get fresh LinkedIn followers for an account
    question: How do I get the newest followers for a LinkedIn account?
  - id: get_linkedin_followers_metrics
    intent: Get LinkedIn follower metrics for a period
    question: What is my follower growth over a period?
  - id: search_linkedin_followers
    intent: Search stored LinkedIn followers
    question: How do I find LinkedIn followers by name?
  phrasing_ops: 3
  slug: gtm-api-linkedin-followers-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_messages`, served on MCP mount `linkedin.messaging`.
  name: GTM API Linkedin Messages API
  phrasing_intents:
  - id: check_linkedin_message_sent
    intent: Check whether a LinkedIn message went out
    question: Has my LinkedIn message actually been sent?
  - id: download_linkedin_message_attachment
    intent: Download an inbound LinkedIn message attachment
    question: How do I download an attachment from an inbound LinkedIn message?
  - id: download_linkedin_sales_nav_message_attachment
    intent: Download an inbound Sales Navigator message attachment
    question: Can I download a file from an inbound Sales Navigator message?
  - id: get_my_latest_linkedin_messages
    intent: Read the latest messages in a basic-messenger thread
    question: What did the person I'm messaging reply in my latest LinkedIn message thread?
  - id: get_my_latest_linkedin_messages_recruiter
    intent: Read the latest messages in a Recruiter thread
    question: What did a candidate reply in my latest Recruiter message thread?
  - id: get_my_latest_linkedin_messages_sales_nav
    intent: Read the latest messages in a Sales Navigator thread
    question: What did a contact reply in my latest Sales Navigator thread?
  - id: get_linkedin_messages_metrics
    intent: Get LinkedIn messaging reply metrics
    question: How quickly are my LinkedIn messages getting replies?
  - id: search_linkedin_messages
    intent: Search LinkedIn messages
    question: Can I search my LinkedIn messages for a keyword?
  phrasing_ops: 16
  slug: gtm-api-linkedin-messages-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_posting`, served on MCP mount `linkedin.content`.
  name: GTM API Linkedin Posting API
  phrasing_intents:
  - id: check_linkedin_posting_sent
    intent: Check whether a LinkedIn comment went out
    question: Has the comment I sent to a LinkedIn post actually gone out?
  - id: create_linkedin_comment
    intent: Comment on a LinkedIn post
    question: How do I leave a comment on someone's LinkedIn post?
  - id: create_linkedin_post
    intent: Publish a LinkedIn post
    question: How do I post a message to my LinkedIn feed?
  - id: delete_linkedin_comment
    intent: Delete a LinkedIn comment
    question: How do I remove a comment I left on a LinkedIn post?
  - id: delete_linkedin_post
    intent: Delete a LinkedIn post
    question: How do I retract a LinkedIn post I already published?
  - id: delete_linkedin_scheduled_post
    intent: Delete a scheduled LinkedIn post
    question: How do I cancel a LinkedIn post that hasn't gone out yet?
  - id: get_linkedin_scheduled_posts
    intent: List scheduled LinkedIn posts
    question: Which LinkedIn posts are waiting in my queue?
  - id: react_linkedin_post
    intent: React to a LinkedIn post
    question: How do I like or react to a LinkedIn post?
  phrasing_ops: 10
  slug: gtm-api-linkedin-posting-api
- baseURL: https://app.gtm-api.com/linkedin/v4
  baseurl_source: declared
  description: Registry package `mcp.linkedin/linkedin_scraping`, served on MCP mount `linkedin.scraping`.
  name: GTM API Linkedin Scraping API
  phrasing_intents:
  - id: scrape_linkedin_build_search_url
    intent: Build a LinkedIn search URL from filters
    question: How do I get a LinkedIn search URL for people from a set of filters?
  - id: scrape_linkedin_company_decision_makers
    intent: Get a company's decision-makers
    question: Who are the buying committee members of a company?
  - id: scrape_linkedin_company_employees
    intent: List a company's employees
    question: Who works at a company right now?
  - id: scrape_linkedin_get_post_comments
    intent: Read comments on a LinkedIn post
    question: What are people saying in the comments of a post?
  - id: scrape_linkedin_get_post_reactors
    intent: Read who reacted to a post
    question: Who reacted to a post right now?
  - id: scrape_linkedin_get_post_resharers
    intent: Read who reshared a post
    question: Who reshared a post?
  - id: scrape_linkedin_param_id_lookup
    intent: Look up a regular LinkedIn facet id
    question: How do I turn a location name into the id a regular company search needs?
  - id: scrape_linkedin_recruiter_param_id_lookup
    intent: Look up a Recruiter facet id
    question: How do I resolve a Recruiter search term to its facet id?
  phrasing_ops: 24
  slug: gtm-api-linkedin-scraping-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/media_uploads`, served on MCP mount `id.platform`.
  name: GTM API Media Uploads API
  phrasing_intents:
  - id: request_media_upload
    intent: Get a place to upload an image or video
    question: How do I upload an image so I can post it on LinkedIn?
  phrasing_ops: 1
  slug: gtm-api-media-uploads-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/notifications`, served on MCP mount `id.platform`.
  name: GTM API Notifications API
  phrasing_intents:
  - id: get_notifications_metrics
    intent: Get notification delivery health metrics
    question: How many of my notifications were delivered versus failed in a period?
  - id: search_notifications
    intent: Search notifications
    question: What notifications has the system sent to me?
  - id: get_notification
    intent: Get a notification's subject and body
    question: What does a specific notification say, and was it delivered?
  - id: delete_notification
    intent: Dismiss a notification from my inbox
    question: How do I remove a notification from my inbox?
  phrasing_ops: 4
  slug: gtm-api-notifications-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/oauth_authorizations`, served on MCP mount `id.access`.
  name: GTM API OAUTH Authorizations API
  phrasing_intents:
  - id: search_oauth_authorizations
    intent: List connected apps
    question: Which apps have access to my workspaces?
  - id: update_oauth_authorization
    intent: Change an app's access scope
    question: Can I narrow an app's access to certain teams?
  - id: revoke_oauth_authorization
    intent: Disconnect an app
    question: How do I cut off an app's access to my workspaces?
  phrasing_ops: 3
  slug: gtm-api-oauth-authorizations-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/oauth_clients`, served on MCP mount `id.access`.
  name: GTM API OAUTH Clients API
  phrasing_intents:
  - id: create_oauth_client
    intent: Register a new OAuth application
    question: How do I register a new OAuth app for my team?
  - id: search_oauth_clients
    intent: Search OAuth clients
    question: Which OAuth clients does my team have registered?
  - id: get_oauth_client
    intent: Get an OAuth client
    question: What redirect URIs and permissions does one OAuth client have?
  - id: update_oauth_client
    intent: Update an OAuth client
    question: Can I change the redirect URIs or permissions of an existing OAuth client?
  - id: delete_oauth_client
    intent: Delete an OAuth client
    question: How do I revoke every session and grant for an OAuth app?
  phrasing_ops: 5
  slug: gtm-api-oauth-clients-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/sessions`, served on MCP mount `id.identity`.
  name: GTM API Sessions API
  phrasing_intents:
  - id: search_sessions
    intent: List sessions
    question: Which of my sessions are still active?
  - id: revoke_session
    intent: Revoke a session
    question: How do I end a session so the token stops working?
  phrasing_ops: 2
  slug: gtm-api-sessions-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/ssl_certificates`, served on MCP mount `id.platform`.
  name: GTM API Ssl Certificates API
  phrasing_intents:
  - id: create_ssl_certificate
    intent: Register a custom domain for TLS
    question: How do I register a custom domain so it gets a TLS certificate?
  - id: search_ssl_certificates
    intent: List custom email domain TLS certificates
    question: Which domains has my team registered for TLS certificates?
  - id: get_ssl_certificate
    intent: Get a custom domain TLS certificate
    question: What is the status and expiry of a custom domain certificate?
  - id: update_ssl_certificate
    intent: Update a custom domain TLS certificate metadata
    question: Can I change metadata on a custom domain certificate without touching the cert itself?
  - id: delete_ssl_certificate
    intent: Delete a custom domain TLS certificate
    question: How do I revoke a custom domain's TLS certificate?
  - id: issue_ssl_certificate
    intent: Start the Let's Encrypt challenge for a domain
    question: How do I start the ACME HTTP-01 challenge for a registered domain?
  - id: renew_ssl_certificate
    intent: Force a re-issue of an existing certificate
    question: Can I force a re-issue of a custom domain certificate before it expires?
  phrasing_ops: 7
  slug: gtm-api-ssl-certificates-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/support_requests`, served on MCP mount `id.platform`.
  name: GTM API Support Requests API
  phrasing_intents:
  - id: escalate_to_human
    intent: Escalate a support issue to human support
    question: How do I hand a support issue over to the human support team?
  - id: search_support_requests
    intent: Search support escalations
    question: Which support escalations are open?
  - id: get_support_request
    intent: Get a support escalation
    question: What did the support team receive for a given escalation?
  phrasing_ops: 3
  slug: gtm-api-support-requests-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/team_members`, served on MCP mount `id.identity`.
  name: GTM API Team Members API
  phrasing_intents:
  - id: create_team_member
    intent: Invite a person to the team
    question: How do I invite a new person to my team by email?
  - id: accept_team_member_invitation
    intent: Accept a team invitation
    question: How do I accept a team invite I was sent by email?
  - id: search_team_members
    intent: Search team members and pending invites
    question: Who are the members of my team?
  - id: update_team_member
    intent: Change a team member's permissions
    question: How do I change the permissions of an existing team member?
  - id: delete_team_member
    intent: Remove a team member or pending invite
    question: How do I kick an active team member off my team?
  - id: resend_team_member_invitation
    intent: Re-send a pending team invite
    question: How do I resend an invitation to someone who hasn't accepted it yet?
  phrasing_ops: 6
  slug: gtm-api-team-members-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/teams`, served on MCP mount `id.identity`.
  name: GTM API Teams API
  phrasing_intents:
  - id: create_team
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: search_teams
    intent: List my workspaces
    question: Which workspaces am I a member of?
  - id: get_team
    intent: Get a workspace
    question: What is the status of one workspace?
  - id: update_team
    intent: Rename or edit a workspace
    question: Can I rename a workspace?
  - id: delete_team
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: transfer_team_ownership
    intent: Transfer workspace ownership
    question: How do I hand over ownership of a workspace?
  phrasing_ops: 6
  slug: gtm-api-teams-api
- baseURL: https://app.gtm-api.com/id/v4
  baseurl_source: contract
  description: Registry package `mcp.id/users`, served on MCP mount `id.identity`.
  name: GTM API Users API
  phrasing_intents:
  - id: get_current_user
    intent: Get my own user profile
    question: How do I see my own name, email and timezone?
  - id: update_current_user
    intent: Update my own user profile
    question: How do I change my own name or avatar?
  phrasing_ops: 2
  slug: gtm-api-users-api
artifact_total: 130
asyncapis:
- description: ''
  name: Gtm Api Webhooks
  slug: gtm-api-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gtm-api/capabilities/gtm-api-capability-edges.yml
  title: GTM API Business Capability Map
  type: CapabilityMap
  url: capabilities/gtm-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gtm-api/mcp/gtm-api-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/gtm-api-hosted-mcp.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gtm-api.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtm-api.com/legal/privacy/
- group: agent
  href: https://artifacts.apis.io/gtm-api/agentic-access/gtm-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gtm-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gtm-api/plans/gtm-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtm-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/rules/gtm-api-rules.yml
  title: ''
  type: Spectral
  url: rules/gtm-api-rules.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/json-ld/gtm-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gtm-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/gtm-api/vocabulary/gtm-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gtm-api-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gtm-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/asyncapi/gtm-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gtm-api-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/data-model/gtm-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gtm-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gtm-api/changelog/gtm-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gtm-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/conventions/gtm-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gtm-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/conventions/gtm-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gtm-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/errors/gtm-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gtm-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gtm-api/conformance/gtm-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gtm-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gtm-api/llms/gtm-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtm-api-llms.txt
- group: other
  href: https://artifacts.apis.io/gtm-api/a2a/gtm-api-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gtm-api-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gtm-api/well-known/gtm-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtm-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/hosts/gtm-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtm-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/vendors/gtm-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtm-api-vendors.yml
- group: build
  href: https://artifacts.apis.io/gtm-api/packages/gtm-api-packages.yml
  title: ''
  type: SDKs
  url: packages/gtm-api-packages.yml
- group: build
  href: https://artifacts.apis.io/gtm-api/packages/gtm-api-packages.yml
  title: ''
  type: Packages
  url: packages/gtm-api-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gtm-api.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gtm-api.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gtm-api
- group: auth
  href: https://artifacts.apis.io/gtm-api/authentication/gtm-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gtm-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gtm-api/security/gtm-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtm-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtm-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gtm-api.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gtm-api.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gtm-api.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://gtm-api.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gtm-api.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.gtm-api.com/signup
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/gtm-api/workspace/gtm-api
- group: commercial
  href: https://artifacts.apis.io/gtm-api/terms/gtm-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gtm-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/privacy/gtm-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gtm-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gtm-api/eligibility/gtm-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gtm-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gtm-api/ai-preferences/gtm-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gtm-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gtm-api/data-license/gtm-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gtm-api-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gtm-api/linkedin-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gtm-api.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gtm-api.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gtm-api.com/.well-known/skills/index.json
created: '2026-10-17'
description: GTM API provides a LinkedIn API and MCP server tailored for AI agents, offering endpoints for cloud browser automation, smart limits, account snapshots, activity logs, messaging, and data enrichment. The platform enables integration with LinkedIn services, supporting automated browsing, messaging, and comprehensive data extraction for AI-driven applications.
finops:
- has_sources: true
  method: derived
  name: GTM API Finops
  primary_unit: seat
  service_category: ''
  slug: gtm-api-finops
  template: false
image: https://gtm-api.com/wp-content/uploads/2026/07/og-image.png
json_schemas:
- name: AddBillingSubscriptionAddonResponse
  property_count: 6
  slug: gtm-api-add-billing-subscription-addon-response
- name: ApplyBillingSubscriptionResponse
  property_count: 6
  slug: gtm-api-apply-billing-subscription-response
- name: CancelBillingSubscriptionResponse
  property_count: 6
  slug: gtm-api-cancel-billing-subscription-response
- name: ChangeBillingSubscriptionResponse
  property_count: 6
  slug: gtm-api-change-billing-subscription-response
- name: CheckAntidetectBrowserProxyConnectivityRequest
  property_count: 2
  slug: gtm-api-check-antidetect-browser-proxy-connectivity-request
- name: CheckAntidetectBrowserProxyConnectivityResponse
  property_count: 6
  slug: gtm-api-check-antidetect-browser-proxy-connectivity-response
- name: CheckAntidetectBrowserProxyLocationRequest
  property_count: 2
  slug: gtm-api-check-antidetect-browser-proxy-location-request
- name: CheckAntidetectBrowserProxyLocationResponse
  property_count: 6
  slug: gtm-api-check-antidetect-browser-proxy-location-response
- name: CreateApiKeyResponse
  property_count: 5
  slug: gtm-api-create-api-key-response
- name: DeleteBillingPaymentMethodResponse
  property_count: 7
  slug: gtm-api-delete-billing-payment-method-response
- name: GenerateCloudBrowserAccessKeyResponse
  property_count: 6
  slug: gtm-api-generate-cloud-browser-access-key-response
- name: GetApiKeyResponse
  property_count: 6
  slug: gtm-api-get-api-key-response
- name: GetApiRequestMetricsRequest
  property_count: 4
  slug: gtm-api-get-api-request-metrics-request
- name: GetBillingPaymentMethodAddLinkResponse
  property_count: 6
  slug: gtm-api-get-billing-payment-method-add-link-response
- name: GetBillingTransactionInvoiceResponse
  property_count: 6
  slug: gtm-api-get-billing-transaction-invoice-response
- name: GetBillingTransactionResponse
  property_count: 6
  slug: gtm-api-get-billing-transaction-response
- name: GetBillingTransactionsMetricsRequest
  property_count: 2
  slug: gtm-api-get-billing-transactions-metrics-request
- name: GetBillingTransactionsMetricsResponse
  property_count: 5
  slug: gtm-api-get-billing-transactions-metrics-response
- name: GetCloudBrowserSessionsMetricsRequest
  property_count: 3
  slug: gtm-api-get-cloud-browser-sessions-metrics-request
- name: GetCloudBrowserSessionsMetricsResponse
  property_count: 5
  slug: gtm-api-get-cloud-browser-sessions-metrics-response
- name: GetDataRequestResponse
  property_count: 6
  slug: gtm-api-get-data-request-response
- name: GetLinkedinAccountActivityLogMetricsRequest
  property_count: 3
  slug: gtm-api-get-linkedin-account-activity-log-metrics-request
- name: GetLinkedinAccountActivityLogMetricsResponse
  property_count: 5
  slug: gtm-api-get-linkedin-account-activity-log-metrics-response
- name: GetLinkedinAccountMyCatchUpResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-catch-up-response
- name: GetLinkedinAccountMyProfileViewsResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-profile-views-response
- name: GetLinkedinAccountMyRecruiterSeatResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-recruiter-seat-response
- name: GetLinkedinAccountMySalesNavNotificationsResponse
  property_count: 7
  slug: gtm-api-get-linkedin-account-my-sales-nav-notifications-response
- name: ListBillingPaymentMethodsResponse
  property_count: 8
  slug: gtm-api-list-billing-payment-methods-response
- name: ListCloudBrowserTeamOccupancyResponse
  property_count: 6
  slug: gtm-api-list-cloud-browser-team-occupancy-response
- name: ListReceivedAccountSharesResponse
  property_count: 8
  slug: gtm-api-list-received-account-shares-response
- name: RecallAccountShareResponse
  property_count: 6
  slug: gtm-api-recall-account-share-response
- name: ReplaceAntidetectBrowserProxyResponse
  property_count: 6
  slug: gtm-api-replace-antidetect-browser-proxy-response
- name: ResetLinkedinAccountSmartLimitHoldResponse
  property_count: 6
  slug: gtm-api-reset-linkedin-account-smart-limit-hold-response
- name: ReturnAccountShareResponse
  property_count: 6
  slug: gtm-api-return-account-share-response
- name: RevokeCloudBrowserAccessKeyResponse
  property_count: 6
  slug: gtm-api-revoke-cloud-browser-access-key-response
- name: RotateApiKeyResponse
  property_count: 6
  slug: gtm-api-rotate-api-key-response
- name: RunAntidetectBrowserResponse
  property_count: 6
  slug: gtm-api-run-antidetect-browser-response
- name: ScrapeLinkedinBuildSearchUrlRequest
  property_count: 6
  slug: gtm-api-scrape-linkedin-build-search-url-request
- name: ScrapeLinkedinSearchRecruiterPeopleRequest
  property_count: 5
  slug: gtm-api-scrape-linkedin-search-recruiter-people-request
- name: SearchAccountSharesResponse
  property_count: 8
  slug: gtm-api-search-account-shares-response
- name: SearchAntidetectBrowserLogsRequest
  property_count: 5
  slug: gtm-api-search-antidetect-browser-logs-request
- name: SearchAntidetectBrowserLogsResponse
  property_count: 8
  slug: gtm-api-search-antidetect-browser-logs-response
- name: SearchAntidetectBrowserProxiesRequest
  property_count: 4
  slug: gtm-api-search-antidetect-browser-proxies-request
- name: SearchAntidetectBrowserProxiesResponse
  property_count: 8
  slug: gtm-api-search-antidetect-browser-proxies-response
- name: SearchAntidetectBrowsersResponse
  property_count: 8
  slug: gtm-api-search-antidetect-browsers-response
- name: SearchApiKeysRequest
  property_count: 5
  slug: gtm-api-search-api-keys-request
- name: SearchApiKeysResponse
  property_count: 8
  slug: gtm-api-search-api-keys-response
- name: SearchApiRequestsRequest
  property_count: 4
  slug: gtm-api-search-api-requests-request
- name: SearchBillingProductsRequest
  property_count: 5
  slug: gtm-api-search-billing-products-request
- name: SearchBillingProductsResponse
  property_count: 8
  slug: gtm-api-search-billing-products-response
- name: SearchBillingSubscriptionsRequest
  property_count: 5
  slug: gtm-api-search-billing-subscriptions-request
- name: SearchBillingSubscriptionsResponse
  property_count: 8
  slug: gtm-api-search-billing-subscriptions-response
- name: SearchBillingTransactionsRequest
  property_count: 5
  slug: gtm-api-search-billing-transactions-request
- name: SearchBillingTransactionsResponse
  property_count: 8
  slug: gtm-api-search-billing-transactions-response
- name: SearchCloudBrowserSessionsRequest
  property_count: 4
  slug: gtm-api-search-cloud-browser-sessions-request
- name: SearchCloudBrowserSessionsResponse
  property_count: 8
  slug: gtm-api-search-cloud-browser-sessions-response
- name: SearchDataRequestsRequest
  property_count: 5
  slug: gtm-api-search-data-requests-request
- name: SearchDataRequestsResponse
  property_count: 8
  slug: gtm-api-search-data-requests-response
- name: SearchLinkedinAccountActivityLogRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-activity-log-request
- name: SearchLinkedinAccountActivityLogResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-activity-log-response
- name: SearchLinkedinAccountBlockLogRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-block-log-request
- name: SearchLinkedinAccountBlockLogResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-block-log-response
- name: SearchLinkedinAccountQuotaHitsRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-quota-hits-request
- name: SearchLinkedinAccountQuotaHitsResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-quota-hits-response
- name: SearchLinkedinAccountSmartLimitsRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-smart-limits-request
- name: SearchLinkedinAccountSmartLimitsResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-smart-limits-response
- name: SearchLinkedinAccountSnapshotsRequest
  property_count: 5
  slug: gtm-api-search-linkedin-account-snapshots-request
- name: SearchLinkedinAccountSnapshotsResponse
  property_count: 8
  slug: gtm-api-search-linkedin-account-snapshots-response
- name: UpdateAntidetectBrowserProxyResponse
  property_count: 6
  slug: gtm-api-update-antidetect-browser-proxy-response
- name: UpdateApiKeyResponse
  property_count: 6
  slug: gtm-api-update-api-key-response
- name: UpdateLinkedinAccountSmartLimitRequest
  property_count: 5
  slug: gtm-api-update-linkedin-account-smart-limit-request
- name: UpdateLinkedinAccountSmartLimitResponse
  property_count: 6
  slug: gtm-api-update-linkedin-account-smart-limit-response
jsonld:
- class_count: 120
  name: Gtm Api Context
  property_count: 72
  slug: gtm-api-context
layout: provider
modified: '2026-10-17'
name: GTM API
nav: Providers
network: true
overview: 'GTM API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Account Shares API, Antidetect Browser Logs API, Antidetect Browser Proxies API, and 42 more. Tagged areas include Company, LinkedIn, Artificial Intelligence, and Automation.


  The GTM API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GTM API''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: GTM API Plans Pricing
  plan_count: 3
  slug: gtm-api-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: GTM API API Rules
  rule_count: 74
  severity_counts:
    error: 63
    hint: 0
    info: 4
    warn: 7
  slug: gtm-api-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.64
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 52.9
    discoverability: 76.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/gtm-api/gtm-api-2026-11-03T133112.png
security:
- kind: authentication
  name: GTM API Authentication
  slug: gtm-api-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GTM API Domain Security
  slug: gtm-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: gtm-api-create-and-apply-billing-subscription
  slug: gtm-api-create-and-apply-billing-subscription
  url: https://artifacts.apis.io/gtm-api/skills/gtm-api-create-and-apply-billing-subscription.md
- name: gtm-api-get-billing-transaction-invoice
  slug: gtm-api-get-billing-transaction-invoice
  url: https://artifacts.apis.io/gtm-api/skills/gtm-api-get-billing-transaction-invoice.md
- name: gtm-api-get-metrics-and-search-api-requests
  slug: gtm-api-get-metrics-and-search-api-requests
  url: https://artifacts.apis.io/gtm-api/skills/gtm-api-get-metrics-and-search-api-requests.md
- name: gtm-api-manage-billing-payment-methods
  slug: gtm-api-manage-billing-payment-methods
  url: https://artifacts.apis.io/gtm-api/skills/gtm-api-manage-billing-payment-methods.md
- name: gtm-api-notification-workflow
  slug: gtm-api-notification-workflow
  url: https://artifacts.apis.io/gtm-api/skills/gtm-api-notification-workflow.md
slug: gtm-api
tags:
- Company
- LinkedIn
- Artificial Intelligence
- Automation
website: https://gtm-api.com/
---
