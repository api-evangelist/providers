---
access_model:
  confidence: high
  label: Self-serve signup with free trial credits; pricing behind the dashboard
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - https://docs.ntropy.com/onboarding
  - https://docs.ntropy.com/introduction
  - plans/ntropy-plans-pricing.yml
  trial: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 1
  name: Ntropy Agentic Access
  operation_count: 77
  slug: ntropy-agentic-access
  summary_line: 77 operations · 37 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: Ledger operations
  name: Ntropy Account Holder API
  phrasing_intents:
  - id: create_account_holder_v2_account_holder_post
    intent: Register an account holder
    question: How do I register a new business or consumer as an account holder?
  - id: get_account_holders_v2_account_holder_get
    intent: List account holders
    question: Which businesses or consumers are registered as account holders?
  - id: replace_account_holder_v2_account_holder__account_holder_id__put
    intent: Replace an account holder
    question: How do I overwrite an existing account holder's details?
  - id: get_account_holder_v2_account_holder__account_holder_id__get
    intent: Get an account holder
    question: What details are stored for a particular account holder?
  - id: patch_account_holder_v2_account_holder__account_holder_id__patch
    intent: Rename an account holder
    question: How do I rename an existing account holder?
  - id: delete_account_holder_v2_account_holder__account_holder_id__delete
    intent: Delete an account holder
    question: How do I permanently delete an account holder and its ledger?
  - id: get_account_holder_transactions_v2_account_holder__account_holder_id__transactions_get
    intent: List an account holder's transactions
    question: What transactions has a given account holder made?
  - id: get_account_holder_transactions_by_id_v2_account_holder__account_holder_id__transactions_post
    intent: Fetch an account holder's transactions by id
    question: How do I retrieve specific transactions from an account holder's ledger?
  phrasing_ops: 11
  slug: ntropy-account-holder-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The bank statements API allows you to view and enrich transactions found in bank statements. Below is a table with the description of each of the statuses and steps that each bank statement goes throu
  name: Ntropy Bank statements API
  phrasing_intents:
  - id: _post_bank_statement_datasources_bank_statements_post
    intent: Submit a bank statement PDF
    question: How do I upload a bank statement PDF for OCR?
  - id: _get_bank_statements_datasources_bank_statements_get
    intent: List bank statements by status
    question: Which bank statements have finished processing?
  - id: _get_bank_statement_datasources_bank_statements__uuid__get
    intent: Check a bank statement's processing status
    question: Is my bank statement still processing?
  - id: _delete_bank_statement_datasources_bank_statements__uuid__delete
    intent: Delete a bank statement
    question: Can I delete a bank statement and its transactions?
  - id: patch_statement_datasources_bank_statements__uuid__patch
    intent: Rename a bank statement
    question: How do I rename an existing bank statement?
  - id: get_bank_statement_transactions_datasources_bank_statements__uuid__transactions_get
    intent: List a bank statement's enriched transactions
    question: What transactions were extracted from my bank statement?
  - id: get_bank_statement_statement_info_datasources_bank_statements__uuid__statement_info_get
    intent: Get bank and account details from a statement
    question: Which bank and account holder does my statement belong to?
  - id: _get_bank_statement_results_datasources_bank_statements__uuid__results_get
    intent: Get a bank statement's processed results
    question: Where do I get the extracted transactions from a processed bank statement?
  phrasing_ops: 14
  slug: ntropy-bank-statements-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The batches API from Ntropy — 3 operation(s) for batches.
  name: Ntropy Batches API
  phrasing_intents:
  - id: post-batch-v-3-batches-post
    intent: Submit a batch of requests
    question: How do I submit a batch of requests to run asynchronously?
  - id: get-batches-v-3-batches-get
    intent: List submitted batches
    question: Which batches have I submitted to the API?
  - id: get-single-batch-v-3-batches-id-get
    intent: Retrieve a submitted batch
    question: What is the status of a batch I submitted?
  - id: get-batch-results-v-3-batches-id-results-get
    intent: Get the results of a batch
    question: Where do I get the results of a batch once it finishes?
  phrasing_ops: 4
  slug: ntropy-batches-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The categories API from Ntropy — 2 operation(s) for categories.
  name: Ntropy Categories API
  phrasing_intents:
  - id: custom-categories-post-v-3-categories-id-post
    intent: Set custom incoming and outgoing categories
    question: How do I set custom categories for incoming and outgoing transactions?
  - id: get-category-set-v-3-categories-id-get
    intent: Get a category set
    question: What categories are defined for a given category set?
  - id: delete-custom-category-set-v-3-categories-id-reset-post
    intent: Reset a category set to original values
    question: How do I restore a category set to its original values?
  phrasing_ops: 3
  slug: ntropy-categories-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: Transaction enrichment.
  name: Ntropy Enrichment API
  phrasing_intents:
  - id: enrich_transactions_sync_v2_transactions_sync_post
    intent: Add and enrich transactions synchronously
    question: How do I add a batch of transactions to account holders' ledgers and get enriched versions back right away?
  - id: enrich_transactions_async_v2_transactions_async_post
    intent: Add transactions to ledgers in the background
    question: Can I push a huge batch of transactions into ledgers without waiting for the enriched results?
  - id: get_async_enrichment_result_v2_transactions_async__id__get
    intent: Get a batch transaction enrichment result
    question: Where do I fetch the enriched results for a batch I sent earlier?
  phrasing_ops: 3
  slug: ntropy-enrichment-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The entities API from Ntropy — 4 operation(s) for entities.
  name: Ntropy Entities API
  phrasing_intents:
  - id: get-entity-by-id-v-3-entities-id-get
    intent: Look up an entity by ID (v3)
    question: How do I get full details for an entity when I already have its ID?
  - id: search-entity-v-3-entities-resolve-post
    intent: Resolve an entity by name or website (v3)
    question: How do I resolve a company name into an entity using the v3 resolve endpoint?
  - id: search_entity_v2_entities_get
    intent: Search entities by name, website or location (v2)
    question: How do I find an entity by name using the v2 search endpoint?
  - id: get_entity_by_id_v2_entities__id__get
    intent: Look up an entity by ID (v2)
    question: How do I fetch an enriched entity record from the v2 entities endpoint?
  phrasing_ops: 4
  slug: ntropy-entities-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The Labels API from Ntropy — 2 operation(s) for labels.
  name: Ntropy Labels API
  phrasing_intents:
  - id: get_labels_hierarchy_v2_labels_hierarchy__account_holder_type__get
    intent: Get the default label hierarchy
    question: What are the default labels for categorizing transactions?
  - id: custom_hierarchy_post_v2_labels_hierarchy_custom__account_holder_type__post
    intent: Upload a custom label hierarchy
    question: How do I upload my own labels for incoming and outgoing transactions?
  - id: custom_hierarchy_get_v2_labels_hierarchy_custom__account_holder_type__get
    intent: Get a custom label hierarchy
    question: How do I fetch the custom label hierarchy for a transaction account holder type?
  - id: delete_custom_hierarchy_v2_labels_hierarchy_custom__account_holder_type__delete
    intent: Delete a custom label hierarchy
    question: Can I remove the custom labels I uploaded?
  phrasing_ops: 4
  slug: ntropy-labels-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  conformant_ops: 1
  description: Miscellaneous endpoint.
  name: Ntropy Misc API
  phrasing_intents:
  - id: get_mccs_v2_mcc_get
    intent: List merchant category codes
    question: What merchant category codes can I assign to a transaction?
  - id: health_get_health_get
    intent: Check API health
    question: Is the API up and responding?
  phrasing_ops: 2
  slug: ntropy-misc-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The personalization API from Ntropy — 6 operation(s) for personalization.
  name: Ntropy Personalization API
  phrasing_intents:
  - id: filter-post-v-3-rules-post
    intent: Add a rule to the v3 ruleset
    question: How do I add a new rule to the v3 personalization ruleset?
  - id: filter-get-v-3-rules-get
    intent: List the v3 personalization rules
    question: What personalization rules are configured in the v3 API?
  - id: filter-replace-v-3-rules-replace-post
    intent: Replace the v3 ruleset
    question: Can I overwrite the entire v3 personalization ruleset at once?
  - id: filter-patch-v-3-rules-id-patch
    intent: Modify a v3 rule by index
    question: Can I edit an existing rule in the v3 ruleset by its index?
  - id: filter-delete-v-3-rules-id-delete
    intent: Delete a v3 rule by index
    question: How do I remove a rule from the v3 ruleset by its index?
  - id: filter_get_v2_rules__get
    intent: Get the v2 personalization ruleset
    question: What personalization rules are set in the v2 API?
  - id: filter_post_v2_rules__post
    intent: Set the v2 ruleset
    question: How do I replace the whole v2 personalization ruleset?
  - id: filter_append_v2_rules_append_post
    intent: Append a rule to the v2 ruleset
    question: Can I add a single rule to the v2 personalization ruleset?
  phrasing_ops: 10
  slug: ntropy-personalization-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The recurrence API from Ntropy — 1 operation(s) for recurrence.
  name: Ntropy Recurrence API
  phrasing_intents:
  - id: get-account-holder-recurring-payments-v-3-account-holders-id-recurring-groups-post
    intent: Find recurring payment patterns in a history
    question: Which recurring payments or subscriptions did a customer make over time?
  phrasing_ops: 1
  slug: ntropy-recurrence-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The Reporting API from Ntropy — 2 operation(s) for reporting.
  name: Ntropy Reporting API
  phrasing_intents:
  - id: report_post_v2_v2_report_post
    intent: Report a wrongly classified transaction
    question: How do I flag a transaction that was classified wrong?
  - id: report_list_v2_report_get
    intent: List previously submitted reports
    question: Which reports have I already submitted?
  - id: report_get_specific_v2_report__id__get
    intent: Get a submitted report
    question: What does a specific report contain?
  phrasing_ops: 3
  slug: ntropy-reporting-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The reports API from Ntropy — 2 operation(s) for reports.
  name: Ntropy Reports API
  phrasing_intents:
  - id: post-report-v-3-reports-post
    intent: Report a transaction with wrong fields
    question: How do I report a transaction that has the wrong fields?
  - id: get-reports-v-3-reports-get
    intent: List transaction reports
    question: Which transactions have I reported?
  - id: get-report-v-3-reports-id-get
    intent: Get a transaction report
    question: What does a specific transaction report say?
  - id: delete-report-v-3-reports-id-delete
    intent: Delete a transaction report
    question: Can I delete a transaction report I reported by mistake?
  phrasing_ops: 4
  slug: ntropy-reports-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The transactions API from Ntropy — 3 operation(s) for transactions.
  name: Ntropy Transactions API
  phrasing_intents:
  - id: post-transaction-v-3-transactions-post
    intent: Enrich a transaction with categories and locations
    question: How do I get a transaction categorized and geolocated?
  - id: list-transactions-v-3-transactions-get
    intent: List enriched transactions
    question: Which transactions have been enriched with categories and locations?
  - id: get-transaction-v-3-transactions-id-get
    intent: Retrieve an enriched transaction
    question: What categories and location were assigned to a transaction?
  - id: delete-transaction-v-3-transactions-id-delete
    intent: Delete a transaction
    question: Can I permanently delete a transaction from my data?
  - id: set-transaction-ah-v-3-transactions-id-assign-post
    intent: Assign a transaction to an account holder
    question: How do I reassign a transaction to a different account holder?
  phrasing_ops: 5
  slug: ntropy-transactions-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The webhooks API from Ntropy — 2 operation(s) for webhooks.
  name: Ntropy Webhooks API
  phrasing_intents:
  - id: post-webhook-v-3-webhooks-post
    intent: Create a webhook
    question: How do I get notified when certain events happen by posting to a URL?
  - id: get-webhooks-v-3-webhooks-get
    intent: List webhooks
    question: Which webhooks are configured to receive my events?
  - id: get-webhook-v-3-webhooks-id-get
    intent: Retrieve a webhook
    question: What URL and events does a specific webhook have?
  - id: patch-webhook-v-3-webhooks-id-patch
    intent: Update a webhook
    question: Can I change which events a webhook listens for?
  - id: delete-webhook-v-3-webhooks-id-delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 5
  slug: ntropy-webhooks-api
- baseURL: https://api.ntropy.com
  baseurl_source: declared
  description: The Account Holders API from Ntropy — 2 operation(s) for account holders.
  name: Ntropy Account Holders API
  phrasing_intents:
  - id: create-account-holder-v-3-account-holders-post
    intent: Create an account holder
    question: How do I add a new account holder for transactions?
  - id: get-account-holders-v-3-account-holders-get
    intent: List account holders
    question: Which account holders have been created since a certain date?
  - id: get-account-holder-v-3-account-holders-id-get
    intent: Retrieve an account holder
    question: What details are stored for one account holder?
  - id: delete-account-holder-v-3-account-holders-id-delete
    intent: Delete an account holder and their transactions
    question: How do I permanently remove an account holder and all their transactions?
  phrasing_ops: 4
  slug: ntropy-account-holders-api
artifact_total: 44
asyncapis:
- description: Event-driven notifications from the Ntropy API. Ntropy POSTs an event to the registered webhook url. If a token was set at creation it is sent in the X-Ntropy-Token header. Delivery is at-least-once (
  name: Ntropy Webhooks
  slug: ntropy-webhooks-asyncapi
collections:
- collection_type: open
  name: API Reference Account Holder API
  slug: open-ntropy-account-holder-api
- collection_type: open
  name: API Reference Account Holder accountHolders API
  slug: open-ntropy-accountholders-api
- collection_type: open
  name: API Reference Account Holder Bank statements API
  slug: open-ntropy-bank-statements-api
- collection_type: open
  name: API Reference Account Holder bankStatements API
  slug: open-ntropy-bankstatements-api
- collection_type: open
  name: API Reference Account Holder batches API
  slug: open-ntropy-batches-api
- collection_type: open
  name: API Reference Account Holder categories API
  slug: open-ntropy-categories-api
- collection_type: open
  name: API Reference Account Holder Enrichment API
  slug: open-ntropy-enrichment-api
- collection_type: open
  name: API Reference Account Holder entities API
  slug: open-ntropy-entities-api
- collection_type: open
  name: API Reference Account Holder Labels API
  slug: open-ntropy-labels-api
- collection_type: open
  name: API Reference Account Holder Misc API
  slug: open-ntropy-misc-api
- collection_type: open
  name: API Reference Account Holder personalization API
  slug: open-ntropy-personalization-api
- collection_type: open
  name: API Reference Account Holder recurrence API
  slug: open-ntropy-recurrence-api
- collection_type: open
  name: API Reference Account Holder Reporting API
  slug: open-ntropy-reporting-api
- collection_type: open
  name: API Reference Account Holder reports API
  slug: open-ntropy-reports-api
- collection_type: open
  name: API Reference Account Holder transactions API
  slug: open-ntropy-transactions-api
- collection_type: open
  name: API Reference Account Holder webhooks API
  slug: open-ntropy-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/ntropy/plans/ntropy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ntropy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ntropy/rate-limits/ntropy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ntropy-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/ntropy/capabilities/ntropy-capability-edges.yml
  title: Ntropy Business Capability Map
  type: CapabilityMap
  url: capabilities/ntropy-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ntropy-network/ntropy-sdk/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/ntropy/overlays/ntropy-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ntropy-api-v3-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ntropy/terms/ntropy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ntropy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ntropy/privacy/ntropy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ntropy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ntropy/compliance/ntropy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ntropy-compliance.yml
- group: other
  href: https://artifacts.apis.io/ntropy/eligibility/ntropy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ntropy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ntropy/data-license/ntropy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ntropy-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://ntropy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ntropy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ntropy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ntropy.com/documentation/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ntropy.com/onboarding
- group: operate
  title: ''
  type: Support
  url: https://docs.ntropy.com/support
- group: company
  title: ''
  type: Blog
  url: https://ntropy.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ntropy-network
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.ntropy.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.ntropy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ntropy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ntropy.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ntropy.com/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/17988251/UVsQriab
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ntropy.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ntropy-network/ntropy-sdk
- group: build
  href: https://artifacts.apis.io/ntropy/packages/ntropy-packages.yml
  title: ''
  type: Packages
  url: packages/ntropy-packages.yml
- group: build
  href: https://artifacts.apis.io/ntropy/packages/ntropy-packages.yml
  title: ''
  type: SDKs
  url: packages/ntropy-packages.yml
- group: agent
  href: https://artifacts.apis.io/ntropy/mcp/ntropy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ntropy-mcp.yml
- group: build
  href: https://artifacts.apis.io/ntropy/mcp/ntropy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ntropy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ntropy/llms/ntropy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ntropy-llms.txt
- group: agent
  href: https://artifacts.apis.io/ntropy/well-known/ntropy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ntropy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ntropy/authentication/ntropy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ntropy-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ntropy/agentic-access/ntropy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ntropy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ntropy/security/ntropy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ntropy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ntropy/security/ntropy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ntropy-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ntropy/conformance/ntropy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ntropy-conformance.yml
- group: design
  href: https://artifacts.apis.io/ntropy/errors/ntropy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ntropy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ntropy/lifecycle/ntropy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ntropy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ntropy/conventions/ntropy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ntropy-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ntropy/changelog/ntropy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ntropy-changelog.yml
- group: design
  href: https://artifacts.apis.io/ntropy/data-model/ntropy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ntropy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ntropy/rate-limits/ntropy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ntropy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ntropy/plans/ntropy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ntropy-plans-pricing.yml
- group: docs
  href: https://artifacts.apis.io/ntropy/asyncapi/ntropy-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/ntropy-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/ntropy/asyncapi/ntropy-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/ntropy-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/ntropy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Ntropy provides a financial data standardization and enrichment API that turns raw bank transactions and bank-statement PDFs into structured, contextual data. Its products cover transaction enrichment (categorization, entity/merchant identification and recurring-payment detection), bank-statement OCR and extraction, account-holder ledgers, entity resolution, personalization rules, and event webhooks. The v3 REST API (base https://api.ntropy.com) uses API-key header auth, cursor pagination, and a credit-based rate model, and is used for underwriting, transaction approval, personal finance, customer retention and accounting. Ntropy is a fintech company backed by QED Investors; it ships an official Python SDK and a first-party MCP server.
finops:
- has_sources: true
  method: derived
  name: Ntropy Finops
  primary_unit: ''
  service_category: ''
  slug: ntropy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ntropy.png
layout: provider
mcp_servers:
- description: ''
  name: Ntropy MCP Server
  slug: ntropy-mcp-yml
modified: '2026-08-14'
name: Ntropy
nav: Providers
network: true
overview: 'Ntropy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account Holder API, Bank statements API, Batches API, and 12 more. Tagged areas include Company, Fintech, Transaction Enrichment, Financial Data, and Data Enrichment.


  The Ntropy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ntropy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 40 more developer resources.'
plans:
- name: Ntropy Plans Pricing
  plan_count: 0
  slug: ntropy-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 24
  name: Ntropy Rate Limits
  slug: ntropy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Ntropy API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 9
  slug: ntropy-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.47
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 65.1
    developer_ergonomics: 69.2
    discoverability: 81.7
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ntropy/ntropy-2026-08-07T185714.png
security:
- kind: authentication
  name: Ntropy Authentication
  slug: ntropy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ntropy Domain Security
  slug: ntropy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ntropy Trust Center
  slug: ntropy-trust-center
  summary_line: SOC 2 Type 2
skill_count: 3
skills:
- name: Enrich bank transactions with Ntropy
  slug: ntropy-enrich-transactions
  url: https://artifacts.apis.io/ntropy/skills/ntropy-enrich-transactions.md
- name: Manage Ntropy webhooks
  slug: ntropy-manage-webhooks
  url: https://artifacts.apis.io/ntropy/skills/ntropy-manage-webhooks.md
- name: Process a bank statement with Ntropy
  slug: ntropy-process-bank-statement
  url: https://artifacts.apis.io/ntropy/skills/ntropy-process-bank-statement.md
slug: ntropy
tags:
- Company
- Fintech
- Transaction Enrichment
- Financial Data
- Data Enrichment
- Bank Statements
- Categorization
- Underwriting
website: https://ntropy.com/
---
