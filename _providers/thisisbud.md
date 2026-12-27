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
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 2
  name: Bud Financial Limited Agentic Access
  operation_count: 216
  slug: thisisbud-agentic-access
  summary_line: 216 operations · 97 acting · 2 human-in-the-loop
api_count: 16
apis:
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manage virtual "buckets" for grouping and aggregating transactions by their underlying categories. Use this for retrieving financial data for customers of the Assess Dashboard (where the `bucket_id` i
  name: Bud Financial Limited Aggregation Buckets API
  phrasing_intents:
  - id: aggregations_v2_buckets_post
    intent: Create aggregation buckets
    question: How do I group transactions into buckets for totals?
  - id: aggregations_v2_buckets_get
    intent: List all my aggregation buckets
    question: Which transaction buckets have I created so far?
  - id: aggregations_v2_bucket_get
    intent: Get an aggregation bucket's definition
    question: What categories does a particular bucket cover?
  - id: aggregations_v2_bucket_put
    intent: Replace an aggregation bucket
    question: How do I overwrite an existing bucket's categories?
  - id: aggregations_v2_bucket_delete
    intent: Delete an aggregation bucket
    question: How do I remove a bucket I no longer use?
  - id: aggregations_v2_bucket_totals_get
    intent: Get a bucket's totals for a customer
    question: How much has a customer spent in a bucket this month?
  phrasing_ops: 6
  slug: thisisbud-aggregation-buckets-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create, list, and revoke Client Secrets used, alongside the `client_id`, to authenticate to the Bud platform via OAuth2.
  name: Bud Financial Limited Client Secrets API
  phrasing_intents:
  - id: v1_client_secrets_get
    intent: List my client secrets
    question: Which client secrets are active for my API credentials?
  - id: v1_client_secrets_post
    intent: Create a client secret
    question: How do I get a new client secret for my API credentials?
  - id: v1_client_secret_revoke
    intent: Revoke a client secret
    question: How do I disable a leaked client secret?
  phrasing_ops: 3
  slug: thisisbud-client-secrets-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manipulate Transactions held on the Bud platform by finding similar transactions and submitting corrections.
  name: Bud Financial Limited Correct Financial Data API
  phrasing_intents:
  - id: corrections_v2_categories_post
    intent: Correct a transaction's category or subcategory
    question: How do I fix the category Bud guessed for a transaction?
  - id: corrections_v2_merchants_post
    intent: Correct a transaction's merchant
    question: Can a customer fix the wrong merchant Bud recorded on a transaction?
  - id: corrections_v2_merchant_search_get
    intent: Search merchants for a correction
    question: How do I find the right merchant name to correct a transaction?
  - id: corrections_v2_custom_merchants_post
    intent: Create a custom merchant
    question: How do I add a custom merchant name for a transaction correction?
  - id: corrections_v2_custom_merchants_get
    intent: List a customer's custom merchant corrections
    question: Which merchants has this customer corrected for Bud?
  - id: corrections_v2_similar_categories_get
    intent: Find transactions similar by category
    question: Which transactions have the same category as a given transaction?
  - id: corrections_v2_similar_merchants_get
    intent: Find transactions similar by merchant
    question: Which transactions share the same merchant as a given transaction?
  - id: corrections_v2_merchant_feedback_post
    intent: Suggest changes to a merchant
    question: How do I suggest a new logo for a merchant?
  phrasing_ops: 13
  slug: thisisbud-correct-financial-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: 'Create a new connection to an Open Banking provider by using either: (i) Bud''s configurable frontend UI (__Bud Connect__), built to maximise conversion; or (ii) Bud''s individual API endpoints to help '
  name: Bud Financial Limited Create a Connection API
  phrasing_intents:
  - id: open_banking_providers_get
    intent: List supported Open Banking providers
    question: Which banks can my customers connect to for open banking?
  - id: v2_ob_authorisation_gateway_url_post
    intent: Start an open-banking connection flow
    question: How do I get my customer to authorise a bank connection through Bud Connect?
  - id: open_banking_authorisation_url_post
    intent: Get an authorisation URL for a TSP connection
    question: How do I get an authorisation URL for a customer to connect to a bank through my own interface?
  - id: open_banking_authorisation_url_get
    intent: Check the status of a TSP authorisation task
    question: Has the customer finished authorising with the bank yet?
  - id: v1_open_banking_authorisation_codes_post
    intent: Submit authorisation codes from a TSP redirect
    question: How do I finish a connection when the customer returns to my app after authorising?
  - id: v2_open_banking_authorisation_codes_post
    intent: Submit authorisation codes (v2) from a TSP redirect
    question: Is there a v2 endpoint for submitting authorisation codes after a TSP redirect?
  - id: open_banking_connect_get
    intent: Check an account connection task
    question: Has the customer's account connection finished?
  phrasing_ops: 7
  slug: thisisbud-create-a-connection-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Understand and target messaging to your customers more effectively by defining your own custom insights.
  name: Bud Financial Limited Custom Insights API
  phrasing_intents:
  - id: custom_insight_v1_manage_post
    intent: Create a custom insight
    question: How do I create a custom insight that runs on every customer?
  - id: custom_insight_v1_manage_get
    intent: List my existing custom insights
    question: Which custom insights have I created, and are they active?
  - id: custom_insight_v1_detail_get
    intent: See the transactions behind a custom insight
    question: Which transactions triggered a custom insight?
  - id: custom_insight_v1_manage_delete
    intent: Delete a custom insight
    question: How do I permanently delete one custom insight?
  - id: custom_insight_v1_manage_patch
    intent: Update a custom insight
    question: How do I change the query behind an existing custom insight?
  - id: custom_insight_v1_manage_delete_all
    intent: Delete all custom insights at once
    question: How do I wipe every custom insight query in one call?
  - id: custom_insight_v1_profile_post
    intent: Build a customer's custom insight profile
    question: How do I manually build a custom insight profile for a customer?
  - id: custom_insight_v1_profile_get
    intent: Get a customer's custom insight profile
    question: What custom insights applied to a customer at a given time?
  phrasing_ops: 8
  slug: thisisbud-custom-insights-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create a link for a customer to follow, which will allow them to connect their bank accounts and submit their financial data for the application.
  name: Bud Financial Limited Customer Application Links API
  phrasing_intents:
  - id: v1_customer_applications_customer_links_post
    intent: Get a link for a customer to share their account
    question: How do I give a customer a link to share their account with an application?
  phrasing_ops: 1
  slug: thisisbud-customer-application-links-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create, retrieve and manage financial applications for customers using the Assess product. Applications created on this platform can be viewed using the Assess Dashboard to observe application statuse
  name: Bud Financial Limited Customer Applications API
  phrasing_intents:
  - id: v1_customer_applications_post
    intent: Create a customer application
    question: How do I create a customer application with a joint applicant?
  - id: v1_customer_applications_get
    intent: List customer applications
    question: Which customer applications have I created?
  - id: v1_customer_application_get
    intent: Retrieve a customer application
    question: What data is on a specific customer application?
  - id: v1_customer_application_delete
    intent: Delete a customer application
    question: How do I delete a customer application and its financial data?
  phrasing_ops: 4
  slug: thisisbud-customer-applications-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve flags and facts calculated in real time from a customer's financial data.
  name: Bud Financial Limited Customer-Level Insights API
  phrasing_intents:
  - id: v1_organisation_customer_facts_list
    intent: List all customer-level facts
    question: What customer-level facts can I calculate from a customer's data?
  - id: v1_organisation_customer_fact_get
    intent: Get one customer-level fact
    question: How do I calculate a single customer-level fact?
  - id: v1_organisation_customer_flags_list
    intent: List customer-level flags
    question: Which customer-level flags match a customer?
  - id: v1_organisation_customer_flag_get
    intent: Check one customer-level flag
    question: Does a customer match a particular flag?
  phrasing_ops: 4
  slug: thisisbud-customer-level-insights-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's debts.
  name: Bud Financial Limited Debt Collection Finder API
  phrasing_intents:
  - id: v1_debt_collection_get
    intent: List a customer's debt collection transactions
    question: Which debt collection transactions has a customer made?
  phrasing_ops: 1
  slug: thisisbud-debt-collection-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create and manage campaigns — by hand, or by describing a business goal for Drive's campaign agent to build one from — track their performance, and retrieve the customer-facing banner widgets and temp
  name: Bud Financial Limited Drive Campaigns API
  phrasing_intents:
  - id: v1_compiled_templates_get
    intent: List compiled campaign templates
    question: Which campaign templates are available to my organization?
  - id: v1_client_campaign_templates_delete
    intent: Delete a campaign template
    question: How do I remove my organization's customization of a campaign template?
  - id: drive_v1_campaigns_get
    intent: List campaigns
    question: What campaigns have I created?
  - id: drive_v1_campaigns_post
    intent: Create a campaign
    question: How do I create a new campaign that targets a segment?
  - id: drive_v1_campaigns_agent_post
    intent: Build a campaign from a business goal
    question: Can an agent write a campaign for me from a plain-language goal?
  - id: drive_v1_campaigns_agent_get
    intent: Check a campaign agent run
    question: Has my campaign agent run finished?
  - id: drive_v1_campaigns_banner_widgets_get
    intent: Get active campaign banners for a customer
    question: Which campaign banners is a specific customer eligible to see?
  - id: drive_v1_campaigns_content_variables_get
    intent: List campaign personalization variables
    question: What personalization variables can I use in campaign content?
  phrasing_ops: 14
  slug: thisisbud-drive-campaigns-api-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Connection URLs for Drive's remote Model Context Protocol servers, for use with AI/LLM driven agents — the general Drive copilot, and dedicated servers for segments and campaigns. They authenticate th
  name: Bud Financial Limited Drive MCP API
  phrasing_intents:
  - id: v1_drive_mcp_campaigns_post
    intent: Connect an MCP client to Drive campaigns
    question: How do I connect my MCP client to Drive campaigns?
  - id: v1_drive_mcp_copilot_post
    intent: Connect an MCP client to Drive copilot
    question: How do I connect my MCP client to Drive copilot?
  - id: v1_drive_mcp_segments_post
    intent: Connect an MCP client to Drive segments
    question: How do I connect my MCP client to Drive segments?
  phrasing_ops: 3
  slug: thisisbud-drive-mcp-api-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create and manage customer segments — Drive's V1 model (fixed customer lists, criteria copied from an existing segment) and V2 model (a recursive criteria tree of flags, segment dependencies, and logi
  name: Bud Financial Limited Drive Segments API
  phrasing_intents:
  - id: v1_segment_from_existing_criteria_post
    intent: Create a segment copied from existing criteria
    question: How do I make a new segment that uses the same criteria as an existing segment?
  - id: v1_segment_from_existing_fixed_customers_post
    intent: Create a segment from another segment's current members
    question: Can I make a segment from the customers a segment has right now, frozen in time?
  - id: v1_segments_upload
    intent: Create a fixed segment from an uploaded customer list
    question: How do I create a segment from a list of customer IDs I upload?
  - id: v1_segment_get
    intent: Retrieve a segment
    question: What are the details of a segment I already created?
  - id: v1_segment_patch
    intent: Rename or retag a segment
    question: Can I rename a segment or change its tags?
  - id: v1_segment_delete
    intent: Delete a segment
    question: How do I delete a segment I no longer need?
  - id: v1_segment_query_post
    intent: Export the customers in a segment
    question: How do I download a list of every customer in a segment?
  - id: v1_compare_segments_get
    intent: Compare two segments for overlap
    question: How much do two segments have in common?
  phrasing_ops: 23
  slug: thisisbud-drive-segments-api-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Obtain greater context to Bud's enrichment services.
  name: Bud Financial Limited Enrichment Resources API
  phrasing_intents:
  - id: resources_v2_models_get
    intent: List categorisation models
    question: Which categorisation models can I use for transaction categorisation?
  - id: resources_v2_categories_get
    intent: List categories for a model
    question: What primary and secondary categories does a given model support?
  - id: categories_get
    intent: List v1 categories
    question: What category taxonomy does the v1 categorisation service use?
  phrasing_ops: 3
  slug: thisisbud-enrichment-resources-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Breakdown your customer's income and expenditure based on Bud's enrichments to help orientate their financial world.
  name: Bud Financial Limited Enrichment Totals API
  phrasing_intents:
  - id: v2_category_totals_get
    intent: Get income and expenditure per category
    question: How much has a customer spent and earned in each category over a period?
  - id: v2_category_totals_trends_get
    intent: Get category totals over time
    question: How have a customer's category totals changed over time?
  - id: aggregations_v2_totals_essential_statistics_get
    intent: Get essential vs non-essential spend
    question: What percentage of a customer's spend is essential versus non-essential?
  - id: v2_merchants_totals_get
    intent: Get spend per merchant
    question: Which merchants has a customer spent the most money with?
  - id: v2_merchants_totals_trends_get
    intent: Get merchant totals over time
    question: How has a customer's spending at each merchant changed over time?
  phrasing_ops: 5
  slug: thisisbud-enrichment-totals-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: A collection of frontend widgets representing customer financial data.
  name: Bud Financial Limited Frontend Widgets API
  phrasing_intents:
  - id: insights_v1_summary_url_post
    intent: Generate a weekly summary insights URL
    question: How do I get a link to a customer's weekly financial summary?
  - id: insights_v1_financial_calendar_url_post
    intent: Generate a financial calendar URL
    question: Can I get a link to a customer's financial calendar?
  - id: insights_v1_balances_over_time_url_post
    intent: Generate a balances over time URL
    question: How do I show a customer their account balances over time?
  - id: insights_v1_recurring_and_forecasted_transactions_url_post
    intent: Generate a recurring and forecasted transactions URL
    question: Can I get a link to a customer's recurring and forecasted transactions?
  - id: insights_v1_spending_analysis_url_post
    intent: Generate a spending analysis URL
    question: How do I get a link to a customer's spending analysis?
  - id: insights_v1_spending_budgets_url_post
    intent: Generate a spending budgets URL
    question: Can I get a link to a customer's spending budgets?
  - id: insights_v1_savings_goals_url_post
    intent: Generate a savings goals URL
    question: How do I get a link to a customer's savings goals?
  - id: insights_v1_intelligent_search_url_post
    intent: Generate an intelligent search widget URL
    question: Can I generate a link to a customer's transaction search widget?
  phrasing_ops: 11
  slug: thisisbud-frontend-widgets-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's income.
  name: Bud Financial Limited Income Finder API
  phrasing_intents:
  - id: v2_income_get
    intent: List a customer's income transactions
    question: Which of a customer's transactions are predicted to be salary or wages?
  - id: v1_benefits_get
    intent: List a customer's benefits transactions
    question: What benefits transactions has a customer received?
  - id: v1_benefits_totals_get
    intent: Sum a customer's benefits income
    question: How much of a customer's income comes from benefits?
  phrasing_ops: 3
  slug: thisisbud-income-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Initiate the asynchronous process of pushing a customer's account information (i.e. first party data) onto the Bud platform. These asynchronous requests create a task to store the given accounts or tr
  name: Bud Financial Limited Ingest First Party Data API
  phrasing_intents:
  - id: v2_ingest_accounts_post
    intent: Ingest customer accounts and balances
    question: How do I push customer account and balance data into the platform?
  - id: v3_ingest_accounts_close_post
    intent: Close customer accounts
    question: How do I close a customer's account?
  - id: v3_ingest_accounts_reopen_post
    intent: Reopen closed customer accounts
    question: How do I reopen an account that was closed?
  - id: v2_ingest_transactions_post
    intent: Ingest customer transactions
    question: How do I load customer transactions into the platform?
  - id: v3_ingest_transactions_book_post
    intent: Book pending transactions
    question: How do I mark pending transactions as booked?
  - id: v3_ingest_transactions_decline_post
    intent: Decline pending transactions
    question: How do I decline transactions that were pending?
  - id: v3_ingest_status_get
    intent: Check an async ingestion task
    question: How do I check whether an asynchronous account or transaction ingest finished?
  phrasing_ops: 7
  slug: thisisbud-ingest-first-party-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Authenticates and securely creates a new payment from a customer’s chosen account(s) using Bud's regulatory licence as a [Third Party Provider (TPP)](https://www.openbanking.org.uk/providers/third-par
  name: Bud Financial Limited Initiate Payment - Bud license API
  phrasing_intents:
  - id: v1_payments_providers_get
    intent: List payment providers
    question: Which payment providers can I use for single payments?
  - id: v1_payments_single_bud_pay_url_post
    intent: Get a single payment link
    question: How do I get a Bud Pay URL for a one-off payment?
  - id: v1_payments_standing_order_bud_pay_url_post
    intent: Get a standing order link
    question: How do I get a Bud Pay URL for a standing order?
  - id: v1_payments_scheduled_bud_pay_url_post
    intent: Get a scheduled payment link
    question: How do I get a Bud Pay URL for a scheduled payment?
  phrasing_ops: 4
  slug: thisisbud-initiate-payment-bud-license-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Authenticates and securely creates a new payment from a customer’s chosen account(s) using your organisation's regulatory permission as a Payment Initiation Service Provider (PISP).
  name: Bud Financial Limited Initiate Payment - Client license API
  phrasing_intents:
  - id: v1_payments_providers_get
    intent: List payment service providers
    question: Which payment providers does Bud support for payments?
  - id: v1_payments_single_post
    intent: Start a single payment
    question: How do I start a one-off payment through a payment provider?
  - id: v1_payments_authorisation_codes_post
    intent: Submit authorisation codes from a provider redirect
    question: What do I do with the authorisation code a customer returns from their bank?
  - id: v1_payments_single_confirm_post
    intent: Confirm and execute a single payment
    question: How do I finalise a one-off payment after the customer authorises?
  - id: v1_payments_standing_order_post
    intent: Start a standing order payment
    question: How do I set up a recurring standing order payment?
  - id: v1_payments_standing_order_confirm_post
    intent: Confirm a standing order payment
    question: How do I finalise a standing order payment?
  - id: v1_payments_scheduled_post
    intent: Start a scheduled payment
    question: How do I schedule a payment for a future date?
  - id: v1_payments_scheduled_payment_id_confirm_post
    intent: Confirm a scheduled payment
    question: How do I finalise a scheduled payment?
  phrasing_ops: 8
  slug: thisisbud-initiate-payment-client-license-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's loans.
  name: Bud Financial Limited Loan Finder API
  phrasing_intents:
  - id: v1_loans_get
    intent: List a customer's outgoing loans
    question: Which loans has a customer paid out of their connected accounts?
  phrasing_ops: 1
  slug: thisisbud-loan-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: 'Different endpoints that allow to to manage an existing customer connection. This includes the ability to: (i) Refresh the data associated with a given connection, pulling in the latest account inform'
  name: Bud Financial Limited Manage a Connection API
  phrasing_intents:
  - id: open_banking_refresh_post
    intent: Refresh a single provider's account data
    question: How do I pull the latest transactions from one bank for a customer?
  - id: open_banking_refresh_get
    intent: Check a single-provider refresh task
    question: Has the single-provider refresh I started finished?
  - id: v2_open_banking_refresh_post
    intent: Refresh a customer's open banking connections
    question: How do I pull the latest account and transaction data for a customer?
  - id: v2_open_banking_refresh_get
    intent: Check an all-providers refresh task
    question: Has the refresh of all my customer's connected banks completed?
  - id: open_banking_connections_get
    intent: List a customer's Open Banking consents
    question: Which banks has my customer given me access to?
  - id: open_banking_account_access_consent_revoke_post
    intent: Revoke a customer's bank access consent
    question: How do I stop pulling data from one bank for a customer?
  - id: open_banking_account_access_consent_revoke_get
    intent: Check a consent revocation task
    question: Has the bank access revocation I started finished?
  - id: open_banking_consents_reconfirm_post
    intent: Extend a customer's consent expiry
    question: How do I keep a customer's bank access going by reconfirming their consent?
  phrasing_ops: 8
  slug: thisisbud-manage-a-connection-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manage the number of customers registered onto the Bud platform.
  name: Bud Financial Limited Manage Customers API
  phrasing_intents:
  - id: platform_v3_customers_post
    intent: Create a customer in the current project
    question: How do I register a new customer so they can use Bud?
  - id: platform_v3_customers_get
    intent: List customers in the current project
    question: Which customers belong to my project?
  - id: platform_v3_customers_batch_post
    intent: Create many customers in one request
    question: Can I register a batch of new customers in a single call?
  - id: platform_v3_customers_delete
    intent: Delete a customer by ID
    question: How do I delete a customer from my project?
  - id: platform_v3_customers_idempotent_identifier_delete
    intent: Delete a customer by idempotent identifier
    question: Can I delete a customer using the idempotent identifier I set when creating them?
  - id: platform_v3_customers_delete_status
    intent: Check a customer deletion task
    question: Has the async task to delete a customer finished?
  - id: customers_create_v1
    intent: Create a customer (deprecated v1)
    question: Is the v1 customer creation endpoint still supported?
  - id: customers_create_v2
    intent: Create one or many customers (v2)
    question: How do I create several customers in one request on v2?
  phrasing_ops: 11
  slug: thisisbud-manage-customers-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manipulate Transactions held on the Bud platform by removing data, submitting corrections, or adding tags through different rulesets.
  name: Bud Financial Limited Manage Financial Data API
  phrasing_intents:
  - id: v2_transaction_labels_post
    intent: Label a transaction
    question: How do I tag a transaction with a customer label?
  - id: v2_transaction_labels_delete
    intent: Remove a label from a transaction
    question: How do I take a label off a transaction?
  - id: v2_account_delete
    intent: Delete an account and its data
    question: How do I wipe all data for one of my accounts?
  - id: v1_provider_delete
    intent: Delete all data for a provider
    question: How do I wipe every transaction and account for a bank?
  phrasing_ops: 4
  slug: thisisbud-manage-financial-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manage payments to initiated through Bud's Payments API
  name: Bud Financial Limited Manage Payments API
  phrasing_intents:
  - id: v1_payment_get
    intent: Search single payments
    question: How do I look up a single payment by its ID?
  - id: v1_payments_single_payment_id_get
    intent: Get a single payment's status
    question: What is the current status of one specific payment?
  - id: v1_payments_standing_order_get
    intent: Search standing orders
    question: How do I find standing orders that are still running?
  - id: v1_payments_standing_order_payment_id_get
    intent: Get a standing order payment's status
    question: What is the status of a specific standing order payment?
  - id: v1_payments_scheduled_get
    intent: Search scheduled payments
    question: How do I find payments that are scheduled to go out?
  - id: v1_payments_scheduled_payment_id_get
    intent: Get a scheduled payment's status
    question: What is the status of a scheduled payment?
  phrasing_ops: 6
  slug: thisisbud-manage-payments-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create, list, rename, and delete customer-authored labels that can be attached to transactions. Labels are customer-defined strings used to group transactions in ways that are meaningful to the custom
  name: Bud Financial Limited Manage Transaction Labels API
  phrasing_intents:
  - id: financial_v2_labels_post
    intent: Create a transaction label
    question: How do I create a label for categorising transactions?
  - id: financial_v2_labels_get
    intent: List transaction labels
    question: What transaction labels have I created?
  - id: financial_v2_labels_patch
    intent: Rename a transaction label
    question: Can I rename an existing transaction label?
  - id: financial_v2_labels_delete
    intent: Delete a transaction label
    question: How do I remove a transaction label I no longer use?
  phrasing_ops: 4
  slug: thisisbud-manage-transaction-labels-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Allows an MCP Client to connect to Bud API endpoints as tools. Currently in beta
  name: Bud Financial Limited MCP (Model Context Protocol) API
  phrasing_intents:
  - id: beta_bud_api_mcp_url_post
    intent: Create an MCP URL for an agent client
    question: How does an MCP client get a connection URL and bearer token?
  phrasing_ops: 1
  slug: thisisbud-mcp-model-context-protocol-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve and manage access and refresh tokens to authenticate to the Bud platform via OAuth2 protocol.
  name: Bud Financial Limited O Auth2 API
  phrasing_intents:
  - id: oauth_token_post
    intent: Get or refresh an access token
    question: How do I get an access token for the Bud API?
  phrasing_ops: 1
  slug: thisisbud-oauth2-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's financial products.
  name: Bud Financial Limited Product Finder API
  phrasing_intents:
  - id: insights_v2_products
    intent: List a customer's financial products
    question: Which loans, credit cards and mortgages does a customer hold?
  phrasing_ops: 1
  slug: thisisbud-product-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information relating to any regularity found across certain groups of transactions within your customer's accounts.
  name: Bud Financial Limited Regular Payments Finder API
  phrasing_intents:
  - id: regular_transactions_get
    intent: List a customer's regular transactions
    question: Which transactions does a customer pay on a regular schedule?
  - id: v2_future_transactions_get
    intent: Predict a customer's future transactions
    question: What transactions is a customer likely to pay in the next few months?
  phrasing_ops: 2
  slug: thisisbud-regular-payments-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve a customer's actionable insights generated from their financial data.
  name: Bud Financial Limited Retrieve Actionable Insights API
  phrasing_intents:
  - id: insights_v1_actionable_balances_get
    intent: List balances actionable insights
    question: What balances insights are triggered for a customer?
  - id: insights_v1_actionable_balances_details_get
    intent: Get details behind a balances insight
    question: What transactions caused a balances insight?
  - id: insights_v1_actionable_income_get
    intent: List income actionable insights
    question: What income insights are triggered for a customer?
  - id: insights_v1_actionable_income_details_get
    intent: Get details behind an income insight
    question: What transactions caused an income insight?
  - id: insights_v1_actionable_spending_get
    intent: List spending actionable insights
    question: What spending insights are triggered for a customer?
  - id: insights_v1_actionable_spending_details_get
    intent: Get details behind a spending insight
    question: What transactions caused a spending insight?
  phrasing_ops: 6
  slug: thisisbud-retrieve-actionable-insights-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Breakdown your customer's transactions by fixed/flexible spend and discretionary vs non discretionary high-level totals.
  name: Bud Financial Limited Retrieve Affordability Report API
  phrasing_intents:
  - id: v1_affordability_report
    intent: Get a customer's affordability report
    question: How do I get an overview of a customer's financial status?
  - id: v1_affordability_transactions_get
    intent: List transactions behind an affordability report
    question: Which transactions were used to calculate a customer's affordability report?
  phrasing_ops: 2
  slug: thisisbud-retrieve-affordability-report-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: 'Breakdown your customer''s transactions by fixed/flexible spend and discretionary vs non discretionary high-level totals. Retrieve Affordability Report V2 endpoints are designed to closely reflect the '
  name: Bud Financial Limited Retrieve Affordability Report V2 API
  phrasing_intents:
  - id: v2_affordability_report
    intent: Get a customer's affordability overview
    question: How do I get an overview of a customer's financial status?
  - id: v2_affordability_transactions_get
    intent: List transactions behind an affordability report
    question: Which transactions were used to generate a customer's affordability report?
  phrasing_ops: 2
  slug: thisisbud-retrieve-affordability-report-v2-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve a customer's report insights generated from their financial data. In contrast to the alert style actionable insights, these insights should be used more as a summary.
  name: Bud Financial Limited Retrieve Affordability Risk Insights API
  phrasing_intents:
  - id: insights_beta_report_income_expenditure_get
    intent: Get income vs. expenditure for a customer
    question: How much does a customer spend compared with their income?
  - id: insights_beta_report_income_expenditure_transactions_get
    intent: List transactions behind an income vs. expenditure section
    question: Which transactions made up a particular income vs. expenditure section?
  - id: insights_beta_report_merchants_get
    intent: Get a merchant spending breakdown
    question: Which merchants does a customer spend the most money at?
  - id: insights_beta_report_merchants_transactions_get
    intent: List transactions behind a merchant spending section
    question: Which transactions made up a merchant spending section?
  - id: insights_beta_report_balance_unauthorised_overdraft_get
    intent: Get a report on unauthorised overdrafts
    question: Has a customer been overdrawn without authorisation?
  - id: insights_beta_report_unauthorised_overdraft_transactions_get
    intent: List transactions behind an overdraft section
    question: Which transactions caused a customer's unauthorised overdraft?
  - id: insights_beta_report_income_health_get
    intent: Get an income health report
    question: Is a customer's income stable and healthy?
  - id: insights_beta_report_income_health_transactions_get
    intent: List transactions behind an income health section
    question: Which transactions made up an income health section?
  phrasing_ops: 8
  slug: thisisbud-retrieve-affordability-risk-insights-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve Characteristics associated with an individual Customer based on their financial data.
  name: Bud Financial Limited Retrieve Customer Characteristics API
  phrasing_intents:
  - id: characteristics_v1_customer_get
    intent: List a customer's financial characteristics
    question: Which financial characteristics apply to a customer, like credit card or loan use?
  - id: characteristics_v1_customer_credit_card_get
    intent: Get a customer's credit card characteristic
    question: Is this customer a credit card user?
  - id: characteristics_v1_customer_loan_get
    intent: Get a customer's loan characteristic
    question: Is this customer a loan user?
  - id: characteristics_v1_customer_overdraft_get
    intent: Get a customer's overdraft characteristic
    question: Has this customer paid overdraft fees?
  - id: characteristics_v1_customer_saver_get
    intent: Get a customer's saver characteristic
    question: Is this customer a saver?
  phrasing_ops: 5
  slug: thisisbud-retrieve-customer-characteristics-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve a customer's financial data from a range of sources.
  name: Bud Financial Limited Retrieve Financial Data API
  phrasing_intents:
  - id: financial_v3_accounts_get
    intent: List a customer's connected accounts (v3)
    question: Which bank accounts are connected to a customer?
  - id: financial_v3_accounts_account_id_get
    intent: Get one connected account (v3)
    question: How do I look up a single bank account by its ID?
  - id: financial_v3_accounts_transaction_dates_get
    intent: Get first and last transaction dates per account
    question: When did a customer's accounts last have a transaction?
  - id: financial_v3_balances_get
    intent: Get balances over time for all accounts (v3)
    question: How has a customer's total balance changed over time?
  - id: financial_v3_accounts_balances_get
    intent: Get balances over time for one account (v3)
    question: What was the balance of a single account each day?
  - id: v2_transactions_get
    intent: List a customer's transactions across all accounts
    question: Can I pull every transaction a customer made across all their connected accounts?
  - id: financial_v2_authorised_payments_get
    intent: List a customer's authorised payments (v2)
    question: Which direct debits and standing orders does a customer have?
  - id: financial_v2_accounts
    intent: List a customer's connected accounts (v2)
    question: Which bank accounts are connected to a customer, v2 endpoint?
  phrasing_ops: 11
  slug: thisisbud-retrieve-financial-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Savings goals management API V2.
  name: Bud Financial Limited Savings Goals V2 API
  phrasing_intents:
  - id: goals_v2_savings_goal_post
    intent: Create a savings goal
    question: How do I set up a savings goal for a customer's account?
  - id: goals_v2_savings_goals_get
    intent: List savings goals
    question: What savings goals does a customer have?
  - id: goals_v2_savings_goal_get
    intent: Get a savings goal
    question: How far along is a particular savings goal?
  - id: goals_v2_savings_goal_patch
    intent: Update a savings goal
    question: Can I change the target amount of an existing savings goal?
  - id: goals_v2_savings_goal_delete
    intent: Delete a savings goal
    question: How do I remove a savings goal?
  phrasing_ops: 5
  slug: thisisbud-savings-goals-v2-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Spending budgets management API.
  name: Bud Financial Limited Spending Budgets API
  phrasing_intents:
  - id: goals_v1_spending_budgets_post
    intent: Create a spending budget
    question: How do I set a monthly spending budget?
  - id: goals_v1_spending_budgets_get
    intent: List spending budgets
    question: What spending budgets have I set up?
  - id: goals_v1_spending_budgets_delete_all
    intent: Delete all spending budgets
    question: Can I wipe every spending budget at once?
  - id: goals_v1_spending_budgets_patch
    intent: Update a spending budget
    question: Can I raise the amount of an existing budget?
  - id: goals_v1_spending_budgets_delete
    intent: Delete a spending budget
    question: How do I delete one spending budget?
  - id: goals_v1_spending_budget_transactions_get
    intent: List transactions in a spending budget
    question: Which transactions count toward a budget?
  phrasing_ops: 6
  slug: thisisbud-spending-budgets-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's subscriptions.
  name: Bud Financial Limited Subscription Finder API
  phrasing_intents:
  - id: v1_subscriptions_get
    intent: List a customer's subscriptions
    question: What subscriptions does a customer have?
  phrasing_ops: 1
  slug: thisisbud-subscription-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Allows customers to search & ask questions about their financial transactions.
  name: Bud Financial Limited Transaction Search API
  phrasing_intents:
  - id: search_beta_transactions_get
    intent: Search a customer's transactions
    question: How do I find transactions a customer made at a particular merchant?
  - id: search_beta_transactions_search_get
    intent: Get a saved transaction search
    question: How do I fetch the results of a transaction search I saved earlier?
  - id: search_beta_transactions_insight_get
    intent: Get an AI insight for a transaction search
    question: Can I get an AI-generated insight explaining a customer's spending?
  - id: search_beta_transactions_insight_transactions_get
    intent: List transactions behind a search insight
    question: Which transactions did the AI insight use to form its conclusion?
  phrasing_ops: 4
  slug: thisisbud-transaction-search-api
artifact_total: 58
asyncapis:
- description: ''
  name: Thisisbud Webhooks
  slug: thisisbud-webhooks
common:
- group: other
  href: https://artifacts.apis.io/thisisbud/capabilities/thisisbud-capability-edges.yml
  title: Bud Financial Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/thisisbud-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/thisisbud/well-known/thisisbud-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thisisbud-status-security.txt
- group: start
  title: ''
  type: SignUp
  url: https://console.thisisbud.com/signup
- group: agent
  href: https://artifacts.apis.io/thisisbud/agentic-access/thisisbud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thisisbud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thisisbud/rules/thisisbud-rules.yml
  title: ''
  type: Spectral
  url: rules/thisisbud-rules.yml
- group: design
  href: https://artifacts.apis.io/thisisbud/json-ld/thisisbud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thisisbud-context.jsonld
- group: design
  href: https://artifacts.apis.io/thisisbud/vocabulary/thisisbud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thisisbud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thisisbud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thisisbud/asyncapi/thisisbud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thisisbud-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thisisbud/data-model/thisisbud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thisisbud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/thisisbud/changelog/thisisbud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thisisbud-changelog.yml
- group: start
  href: https://artifacts.apis.io/thisisbud/sandbox/thisisbud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thisisbud-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/thisisbud/authentication/thisisbud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thisisbud-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.thisisbud.com/docs/versioning.md
- group: design
  href: https://artifacts.apis.io/thisisbud/lifecycle/thisisbud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thisisbud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thisisbud/errors/thisisbud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thisisbud-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/thisisbud/llms/thisisbud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thisisbud-llms.txt
- group: auth
  href: https://artifacts.apis.io/thisisbud/well-known/thisisbud-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thisisbud-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/thisisbud/well-known/thisisbud-console-us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thisisbud-console-us-security.txt
- group: auth
  href: https://artifacts.apis.io/thisisbud/well-known/thisisbud-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thisisbud-console-security.txt
- group: auth
  href: https://artifacts.apis.io/thisisbud/well-known/thisisbud-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thisisbud-api-security.txt
- group: auth
  href: https://artifacts.apis.io/thisisbud/well-known/thisisbud-api-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thisisbud-api-sandbox-security.txt
- group: agent
  href: https://artifacts.apis.io/thisisbud/well-known/thisisbud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thisisbud-well-known.yml
- group: other
  href: https://artifacts.apis.io/thisisbud/hosts/thisisbud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thisisbud-hosts.yml
- group: other
  href: https://artifacts.apis.io/thisisbud/vendors/thisisbud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thisisbud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thisisbud.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.thisisbud.com/hc/en-gb
- group: operate
  title: ''
  type: StatusPage
  url: https://status.thisisbud.com/access/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thisisbud.com/en-us/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.thisisbud.com/en-us/company/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.thisisbud.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.thisisbud.com/en-us/company/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thisisbud.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.thisisbud.com/docs/postman-collection
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thisisbud.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thisisbud
- group: auth
  href: https://artifacts.apis.io/thisisbud/security/thisisbud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thisisbud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thisisbud.com/
- group: operate
  href: https://artifacts.apis.io/thisisbud/deprecation/thisisbud-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/thisisbud-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/thisisbud/terms/thisisbud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thisisbud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thisisbud/privacy/thisisbud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thisisbud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thisisbud/eligibility/thisisbud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thisisbud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thisisbud/ai-preferences/thisisbud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thisisbud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thisisbud/data-license/thisisbud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thisisbud-data-license.yml
created: '2026-10-21'
description: Bud Financial Limited is a financial technology company offering digital banking solutions, including personal and business accounts, budgeting tools, and API-driven services for developers. The company focuses on providing seamless, secure, and user-friendly financial experiences through modern APIs, enabling integration with third‑party applications and services. Bud Financial aims to empower users with real‑time insights, automated savings, and flexible payment options, positioning itself as an innovative player in the fintech ecosystem.
json_schemas:
- name: Authorisation Gateweay URL Request Payload
  property_count: 11
  slug: thisisbud-auth-gateway-urlrequestv2
- name: Get Balances Response
  property_count: 3
  slug: thisisbud-get-balances-response
- name: Get Balances Response
  property_count: 3
  slug: thisisbud-get-balances-v3-response
- name: Retrieve Financial Products V2 Response Structure
  property_count: 3
  slug: thisisbud-get-products-response-v2
- name: Patch Spending Budget
  property_count: 4
  slug: thisisbud-patch-spending-budget
- name: Transaction
  property_count: 21
  slug: thisisbud-schemas-transaction
- name: Transaction
  property_count: 21
  slug: thisisbud-transaction
- name: Authorisation Gateweay URL Request Payload
  property_count: 7
  slug: thisisbud-usauth-gateway-urlrequestv2
jsonld:
- class_count: 85
  name: Thisisbud Context
  property_count: 155
  slug: thisisbud-context
layout: provider
modified: '2026-10-21'
name: Bud Financial Limited
nav: Providers
network: true
overview: 'Bud Financial Limited publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Aggregation Buckets API, Client Secrets API, Correct Financial Data API, and 36 more. Tagged areas include Company, Fintech, Digital Banking, API Platform, and Financial Services.


  The Bud Financial Limited catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bud Financial Limited''s developer surface includes signup flow, changelog, sandbox, authentication, support, engineering blog, API reference, and 37 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Bud Financial Limited API Rules
  rule_count: 61
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 15
  slug: thisisbud-rules
scopes:
- name: Bud Financial Limited Scopes
  scope_count: 0
  slug: thisisbud-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.4
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.91
  coverage:
    artifact_dirs: 38
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 17.4
    contract_quality: 75.5
    developer_ergonomics: 41.3
    discoverability: 87.5
    operational_transparency: 51.2
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 12.8
      total: 39
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thisisbud/thisisbud-2026-11-03T144700.png
security:
- kind: authentication
  name: Bud Financial Limited Authentication
  slug: thisisbud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bud Financial Limited Domain Security
  slug: thisisbud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: thisisbud-initiate-payment-client-license
  slug: thisisbud-initiate-payment-client-license
  url: https://artifacts.apis.io/thisisbud/skills/thisisbud-initiate-payment-client-license.md
- name: thisisbud-initiate-payment
  slug: thisisbud-initiate-payment
  url: https://artifacts.apis.io/thisisbud/skills/thisisbud-initiate-payment.md
- name: thisisbud-manage-customers-create-and-retrieve
  slug: thisisbud-manage-customers-create-and-retrieve
  url: https://artifacts.apis.io/thisisbud/skills/thisisbud-manage-customers-create-and-retrieve.md
- name: thisisbud-manage-transaction-labels
  slug: thisisbud-manage-transaction-labels
  url: https://artifacts.apis.io/thisisbud/skills/thisisbud-manage-transaction-labels.md
slug: thisisbud
tags:
- Company
- Fintech
- Digital Banking
- API Platform
- Financial Services
website: https://thisisbud.com/
---
