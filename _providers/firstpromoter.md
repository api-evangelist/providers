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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 1
  name: FirstPromoter Agentic Access
  operation_count: 157
  slug: firstpromoter-agentic-access
  summary_line: 157 operations · 87 acting · 1 human-in-the-loop
api_count: 37
apis:
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Asset Categories API from FirstPromoter — 2 operation(s) for asset categories.
  name: FirstPromoter Asset Categories API
  phrasing_intents:
  - id: getAssetCategories
    intent: List affiliate asset categories
    question: What asset categories are available to affiliates?
  - id: getAssetsCategories
    intent: List company asset categories
    question: What asset categories does my company use?
  - id: putAssetsCategories
    intent: Update asset categories
    question: How do I update my company's asset categories?
  phrasing_ops: 3
  slug: firstpromoter-asset-categories-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Assets API from FirstPromoter — 4 operation(s) for assets.
  name: FirstPromoter Assets API
  phrasing_intents:
  - id: getAssets
    intent: List affiliate assets
    question: Which affiliate assets are available to share?
  - id: postAssets
    intent: Create a company asset
    question: How do I upload a new image or document asset for my campaigns?
  - id: getAssetsById
    intent: Get an asset
    question: What are the details of one asset?
  - id: putAssetsById
    intent: Update an asset
    question: How do I change the file or URL on an existing asset?
  - id: putAssetsUpdateCategory
    intent: Move assets to a category
    question: How do I move several assets into a category at once?
  - id: deleteAssetsDestroy
    intent: Delete assets
    question: How do I delete assets I no longer use?
  phrasing_ops: 6
  slug: firstpromoter-assets-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Batch Processes API from FirstPromoter — 3 operation(s) for batch processes.
  name: FirstPromoter Batch Processes API
  phrasing_intents:
  - id: listBatchProcesses
    intent: List in-progress batch processes
    question: Which batch processes are still running?
  - id: getBatchProcess
    intent: Show a batch process
    question: How do I see the details of one batch process?
  - id: getBatchProcessProgress
    intent: Show progress of batch processes
    question: How far along are my batch processes overall?
  phrasing_ops: 3
  slug: firstpromoter-batch-processes-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Campaigns API from FirstPromoter — 2 operation(s) for campaigns.
  name: FirstPromoter Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List all campaigns
    question: What campaigns exist in my account?
  - id: postCampaigns
    intent: Create a campaign
    question: How do I create a new referral campaign?
  - id: getCampaignsById
    intent: Get a campaign
    question: What are the settings of one campaign?
  - id: putCampaignsById
    intent: Update a campaign
    question: How do I change a campaign's landing page or rewards?
  - id: deleteCampaignsById
    intent: Delete a campaign
    question: How do I delete a campaign?
  phrasing_ops: 5
  slug: firstpromoter-campaigns-api
- baseURL: https://api.firstpromoter.com/api/v2/track
  baseurl_source: contract
  description: The Cancellation API from FirstPromoter — 1 operation(s) for cancellation.
  name: FirstPromoter Cancellation API
  phrasing_intents:
  - id: postCancellation
    intent: Track a customer cancellation
    question: How do I mark a customer as cancelled and drop their MRR?
  phrasing_ops: 1
  slug: firstpromoter-cancellation-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Commissions API from FirstPromoter — 9 operation(s) for commissions.
  name: FirstPromoter Commissions API
  phrasing_intents:
  - id: getCommissions
    intent: List affiliate commissions
    question: Which affiliate commissions have been paid out?
  - id: postCommissions
    intent: Create a commission
    question: How do I add a new commission for an affiliate?
  - id: getCommissionsExport
    intent: Export affiliate commissions
    question: Can I export all affiliate commissions as a file?
  - id: putCommissionsById
    intent: Update a commission
    question: How do I add an internal note to a commission?
  - id: postCommissionsApprove
    intent: Approve commissions
    question: How do I approve several pending commissions at once?
  - id: postCommissionsDeny
    intent: Deny commissions
    question: Can I reject commissions that were paid by mistake?
  - id: postCommissionsMarkFulfilled
    intent: Mark nonmonetary commissions as fulfilled
    question: How do I mark nonmonetary commissions as fulfilled?
  - id: postCommissionsMarkUnfulfilled
    intent: Mark nonmonetary commissions as unfulfilled
    question: Can I undo a nonmonetary commission that was marked fulfilled?
  phrasing_ops: 10
  slug: firstpromoter-commissions-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Contract Documents API from FirstPromoter — 4 operation(s) for contract documents.
  name: FirstPromoter Contract Documents API
  phrasing_intents:
  - id: getContractDocuments
    intent: Get the current contract documents
    question: What are the current contract documents for my affiliate account?
  - id: getContractDocumentsById
    intent: Download a contract document as PDF or HTML
    question: How do I download a specific contract document as a PDF?
  - id: postContractDocumentsByIdSign
    intent: Sign a contract document
    question: How do I sign a contract document with my affiliate account?
  - id: postContractDocumentsDraft
    intent: Get the draft contract content
    question: What does the draft contract look like with my details filled in?
  phrasing_ops: 4
  slug: firstpromoter-contract-documents-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Contracts API from FirstPromoter — 2 operation(s) for contracts.
  name: FirstPromoter Contracts API
  phrasing_intents:
  - id: getContracts
    intent: List terms and conditions contracts
    question: Which T&C contracts exist in my account?
  - id: postContracts
    intent: Create a terms contract
    question: How do I create a new terms and conditions contract?
  - id: getContractsById
    intent: Get a terms contract
    question: Can I fetch one terms contract by its ID?
  - id: putContractsById
    intent: Update a terms contract
    question: Can I change the checkbox label on an existing contract?
  - id: deleteContractsById
    intent: Delete a terms contract
    question: Can I delete a terms contract I no longer use?
  phrasing_ops: 5
  slug: firstpromoter-contracts-api
- baseURL: https://api.firstpromoter.com/api/admin/v1
  baseurl_source: contract
  description: The Custom Referral Statuses API from FirstPromoter — 3 operation(s) for custom referral statuses.
  name: FirstPromoter Custom Referral Statuses API
  phrasing_intents:
  - id: getCustomReferralStatuses
    intent: List custom referral statuses
    question: What custom referral statuses are defined on my account?
  - id: putCustomReferralStatusesUpdate
    intent: Create, update or delete custom referral statuses
    question: How do I add a new custom referral status?
  phrasing_ops: 2
  slug: firstpromoter-custom-referral-statuses-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Dashboards API from FirstPromoter — 4 operation(s) for dashboards.
  name: FirstPromoter Dashboards API
  phrasing_intents:
  - id: getDashboardsStats
    intent: Get top stats and pending actions
    question: What are the top stats and pending actions on my dashboard?
  - id: getDashboardsTrendings
    intent: Get trending dashboard items
    question: Which dashboard items are trending right now?
  - id: getDashboardsChartData
    intent: Get dashboard chart data
    question: Can I get chart data for a specific period?
  - id: getDashboardsPayoutsAndCommissions
    intent: Get payouts and commissions data
    question: How much has been paid out and earned in commissions?
  phrasing_ops: 4
  slug: firstpromoter-dashboards-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Email Settings API from FirstPromoter — 2 operation(s) for email settings.
  name: FirstPromoter Email Settings API
  phrasing_intents:
  - id: getEmailSettings
    intent: Get affiliate email settings
    question: What email settings are configured for my affiliates?
  - id: putEmailSettingsById
    intent: Update an affiliate's email settings
    question: How do I turn off new commission emails for a promoter?
  phrasing_ops: 2
  slug: firstpromoter-email-settings-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Emails API from FirstPromoter — 8 operation(s) for emails.
  name: FirstPromoter Emails API
  phrasing_intents:
  - id: getEmails
    intent: List email templates
    question: Which email templates are available to send?
  - id: postEmails
    intent: Create an email template
    question: How do I create a new email template with a subject and body?
  - id: getEmailsById
    intent: Get an email template
    question: What subject and content does a specific email template have?
  - id: putEmailsById
    intent: Update an email template
    question: Can I change the subject or content of an existing email template?
  - id: deleteEmailsById
    intent: Delete an email template
    question: How do I delete an email template I no longer use?
  - id: postEmailsByIdCopy
    intent: Copy an email template
    question: Can I duplicate an existing email template?
  - id: postEmailsByIdSendNow
    intent: Send an email template now
    question: How do I send an email template to recipients right away?
  - id: postEmailsByIdSendTest
    intent: Send a test of an email template
    question: Can I preview how an email template will look before sending it?
  phrasing_ops: 11
  slug: firstpromoter-emails-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Invoice Templates API from FirstPromoter — 3 operation(s) for invoice templates.
  name: FirstPromoter Invoice Templates API
  phrasing_intents:
  - id: getInvoicesTemplate
    intent: Show the company invoice template
    question: What does my company's invoice template currently look like?
  - id: postInvoicesPreviewTemplate
    intent: Preview an invoice template
    question: Can I preview how an invoice will look before saving it?
  - id: putInvoicesCustomTemplate
    intent: Update the company invoice template
    question: How do I change the company invoice template?
  phrasing_ops: 3
  slug: firstpromoter-invoice-templates-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Invoices API from FirstPromoter — 8 operation(s) for invoices.
  name: FirstPromoter Invoices API
  phrasing_intents:
  - id: getInvoices
    intent: List promoter invoices
    question: Which invoices has a promoter issued?
  - id: getInvoicesById
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: postInvoicesVoid
    intent: Void invoices
    question: How do I void invoices that were issued by mistake?
  - id: postInvoicesFinalize
    intent: Finalize invoices
    question: How do I mark invoices as finalized?
  - id: deleteInvoicesDestroy
    intent: Delete invoices
    question: How do I permanently delete invoices?
  - id: getInvoicesExport
    intent: Export invoices as CSV
    question: Can I export invoices as a CSV file?
  - id: getInvoicesExportZip
    intent: Download all invoices as one zip
    question: Can I get all my invoices bundled into one ZIP of PDFs?
  - id: getInvoicesPreview
    intent: Preview invoices for a promoter
    question: Can I preview the invoices a promoter will receive?
  phrasing_ops: 8
  slug: firstpromoter-invoices-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Payments Batches API from FirstPromoter — 2 operation(s) for payments batches.
  name: FirstPromoter Payments Batches API
  phrasing_intents:
  - id: postPaymentsBatchesByIdPay
    intent: Start a payments batch
    question: How do I kick off a batch of payments?
  - id: deletePaymentsBatchesById
    intent: Delete a payments batch
    question: Can I delete a payments batch I no longer need?
  phrasing_ops: 2
  slug: firstpromoter-payments-batches-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Payout Methods API from FirstPromoter — 2 operation(s) for payout methods.
  name: FirstPromoter Payout Methods API
  phrasing_intents:
  - id: adminGetPayoutMethods
    intent: List payout methods for a promoter
    question: Which payout methods are set up for a promoter?
  - id: adminCreatePayoutMethod
    intent: Add a payout method for a promoter
    question: How do I add a bank account as a payout method for a promoter?
  - id: adminGetPayoutMethod
    intent: Get a payout method
    question: What type and details does a specific payout method have?
  - id: adminUpdatePayoutMethod
    intent: Update a payout method
    question: Can I change the details of an existing payout method?
  - id: adminDeletePayoutMethod
    intent: Delete a payout method
    question: How do I remove a payout method from a merchant account?
  phrasing_ops: 5
  slug: firstpromoter-payout-methods-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Payouts API from FirstPromoter — 10 operation(s) for payouts.
  name: FirstPromoter Payouts API
  phrasing_intents:
  - id: getPayouts
    intent: List payouts
    question: Which payouts have been issued to promoters?
  - id: getPayoutsDueStats
    intent: Get due payout totals
    question: How much is still due to promoters across all campaigns?
  - id: getPayoutsExport
    intent: Export payouts
    question: Can I export payouts as a CSV or Excel file?
  - id: generatePayouts
    intent: Generate payouts for commissions
    question: How do I turn a batch of commissions into payouts?
  - id: getAdminPayoutStats
    intent: Get payout statistics
    question: How are payouts performing across my company?
  - id: getAdminPayoutsGroupedByPromoters
    intent: List payouts grouped by promoter
    question: Which promoter has earned the most in payouts?
  - id: createPaymentsBatch
    intent: Create a payments batch
    question: How do I create a new batch of payments?
  - id: markPayoutsAsPaid
    intent: Mark payouts as paid
    question: How do I record that a payout was actually paid out?
  phrasing_ops: 10
  slug: firstpromoter-payouts-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Products API from FirstPromoter — 2 operation(s) for products.
  name: FirstPromoter Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: What products are available in my account?
  - id: postProducts
    intent: Create a product
    question: How do I add a new product with its prices?
  - id: getProductsById
    intent: Get a product
    question: What are the details of one product?
  - id: putProductsById
    intent: Update a product
    question: How do I change a product's prices?
  - id: deleteProductsById
    intent: Delete a product
    question: How do I remove a product?
  phrasing_ops: 5
  slug: firstpromoter-products-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Promo Codes API from FirstPromoter — 2 operation(s) for promo codes.
  name: FirstPromoter Promo Codes API
  phrasing_intents:
  - id: getPromoCodes
    intent: List promo codes
    question: Which promo codes have been issued for a promoter campaign?
  - id: createPromoCode
    intent: Create a promo code
    question: How do I create a promo code that gives a Stripe reward?
  - id: getPromoCode
    intent: Get a promo code
    question: What are the details of one promo code?
  - id: updatePromoCode
    intent: Update a promo code
    question: Can I change the code or description of an existing promo code?
  - id: archivePromoCode
    intent: Archive a promo code
    question: How do I retire a promo code so it can't be used?
  phrasing_ops: 5
  slug: firstpromoter-promo-codes-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Promoter Campaigns API from FirstPromoter — 5 operation(s) for promoter campaigns.
  name: FirstPromoter Promoter Campaigns API
  phrasing_intents:
  - id: getPromoterCampaigns
    intent: List promoter campaigns
    question: Which promoter campaigns are available to me?
  - id: getPromoterCampaignsSearch
    intent: Search promoter campaigns
    question: How do I find a promoter campaign by name?
  - id: updatePromoterCampaign
    intent: Update a promoter campaign
    question: Can I change the rewards offered in a promoter campaign?
  - id: getReferralLinksAssociatedWithThisPromoterCampaign
    intent: Get referral links for a promoter campaign
    question: What referral links are tied to a promoter campaign?
  - id: getPromoterCampaignChartData
    intent: Get chart data for a promoter campaign
    question: How do I get the data behind a promoter campaign's chart?
  phrasing_ops: 5
  slug: firstpromoter-promoter-campaigns-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Promoters API from FirstPromoter — 16 operation(s) for promoters.
  name: FirstPromoter Promoters API
  phrasing_intents:
  - id: getPromotersCurrent
    intent: Get the current promoter
    question: How do I find out which promoter is currently logged in to my account?
  - id: getPromotersSubAffiliates
    intent: List the current promoter's sub affiliates
    question: Who are the sub affiliates under the current promoter?
  - id: getPromotersChartData
    intent: Get chart data for a promoter
    question: How are my promoters performing over time?
  - id: getPromotersEmailFromEncryptedId
    intent: Look up a promoter's email from an encrypted ID
    question: What email address belongs to a given encrypted promoter ID?
  - id: putPromotersSetPassword
    intent: Set a promoter's password
    question: How do I set a password for a promoter?
  - id: postPromotersArchive
    intent: Archive the current promoter
    question: How do I archive the affiliate promoter of my current account?
  - id: getPromoters
    intent: List all promoters
    question: Who are all the promoters in my company?
  - id: createPromoter
    intent: Create a promoter
    question: How do I add a new promoter?
  phrasing_ops: 18
  slug: firstpromoter-promoters-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Referral Links API from FirstPromoter — 2 operation(s) for referral links.
  name: FirstPromoter Referral Links API
  phrasing_intents:
  - id: getReferralLinks
    intent: List a promoter's referral links
    question: Which referral links have I created for my promoter campaigns?
  - id: createReferralLink
    intent: Create a referral link
    question: How do I create a new referral link for a campaign?
  - id: updateReferralLink
    intent: Update a referral link
    question: Can I rename an existing referral link?
  - id: deleteReferralLink
    intent: Delete a referral link
    question: How do I remove a referral link I no longer use?
  phrasing_ops: 4
  slug: firstpromoter-referral-links-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Referrals API from FirstPromoter — 8 operation(s) for referrals.
  name: FirstPromoter Referrals API
  phrasing_intents:
  - id: getReferrals
    intent: List referrals
    question: Which referrals have I sent out to a campaign?
  - id: createReferral
    intent: Add a referral
    question: How do I add a new referral to a promoter campaign?
  - id: deleteReferrals
    intent: Delete several referrals at once
    question: Can I delete many referrals in one request?
  - id: updateReferral
    intent: Update a referral
    question: Can I change the email on an existing referral?
  - id: deleteReferral
    intent: Delete one referral
    question: How do I delete a single referral?
  - id: getReferralsById
    intent: Get a referral
    question: What is the state of one referral?
  - id: exportReferrals
    intent: Export referrals
    question: Can I export all my referrals to a file?
  - id: postReferralsApprove
    intent: Approve referrals
    question: How do I approve referrals so they start earning commissions?
  phrasing_ops: 12
  slug: firstpromoter-referrals-api
- baseURL: https://api.firstpromoter.com/api/v2/track
  baseurl_source: contract
  description: The Refund API from FirstPromoter — 1 operation(s) for refund.
  name: FirstPromoter Refund API
  phrasing_intents:
  - id: postRefund
    intent: Record a refund and reverse commissions
    question: How do I reverse commissions for a refund?
  phrasing_ops: 1
  slug: firstpromoter-refund-api
- baseURL: https://api.firstpromoter.com/api/v2/affiliate
  baseurl_source: contract
  description: The Reports API from FirstPromoter — 7 operation(s) for reports.
  name: FirstPromoter Reports API
  phrasing_intents:
  - id: getReportsOverview
    intent: Get a summary of campaign reports
    question: How do I get an overview of my campaigns' performance?
  - id: getReportsSubIds
    intent: Get a report of sub-IDs
    question: Can I report on sub-IDs instead of campaigns?
  - id: getReportsDownload
    intent: Download a report
    question: How do I download a report as a file?
  - id: getReportsCampaigns
    intent: Report on campaigns
    question: How do I get a report grouped by campaigns?
  - id: getReportsPromoters
    intent: Report on promoters
    question: How do I see which promoters are driving the most referrals?
  - id: getReportsTrafficSources
    intent: Report on traffic sources
    question: How do I see which traffic sources bring the most promoters?
  - id: getReportsUrls
    intent: Report on URLs
    question: How do I see which referral URLs perform best?
  phrasing_ops: 7
  slug: firstpromoter-reports-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Rewards API from FirstPromoter — 3 operation(s) for rewards.
  name: FirstPromoter Rewards API
  phrasing_intents:
  - id: getRewards
    intent: List available rewards
    question: What rewards are available to customers?
  - id: postRewards
    intent: Create a reward
    question: How do I create a reward for promoters?
  - id: putRewardsById
    intent: Update a reward
    question: Can I change the coupon on an existing reward?
  - id: postRewardsByIdHide
    intent: Hide a reward
    question: How do I hide a reward so customers can't see it?
  phrasing_ops: 4
  slug: firstpromoter-rewards-api
- baseURL: https://api.firstpromoter.com/api/v2/track
  baseurl_source: contract
  description: The Sale API from FirstPromoter — 1 operation(s) for sale.
  name: FirstPromoter Sale API
  phrasing_intents:
  - id: postSale
    intent: Record a sale and assign commissions
    question: How do I record a sale so promoters get commissions?
  phrasing_ops: 1
  slug: firstpromoter-sale-api
- baseURL: https://api.firstpromoter.com/api/v2/track
  baseurl_source: contract
  description: The Signup API from FirstPromoter — 1 operation(s) for signup.
  name: FirstPromoter Signup API
  phrasing_intents:
  - id: postSignup
    intent: Track a lead sign-up
    question: How do I record a lead who filled out my opt-in form?
  phrasing_ops: 1
  slug: firstpromoter-signup-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Webhook Deliveries API from FirstPromoter — 3 operation(s) for webhook deliveries.
  name: FirstPromoter Webhook Deliveries API
  phrasing_intents:
  - id: getWebhooksByWebhookIdWebhookDeliveries
    intent: List a webhook subscription's deliveries
    question: What delivery attempts have been made for one of my webhook subscriptions?
  - id: getWebhooksByWebhookIdWebhookDeliveriesById
    intent: Get one webhook delivery attempt
    question: What payload did my endpoint receive for a failed webhook delivery?
  - id: postWebhooksByWebhookIdWebhookDeliveriesByIdRetryDelivery
    intent: Retry a failed webhook delivery
    question: How do I resend a webhook delivery that failed?
  phrasing_ops: 3
  slug: firstpromoter-webhook-deliveries-api
- baseURL: https://api.firstpromoter.com/api/v2/company
  baseurl_source: declared
  description: The Webhooks API from FirstPromoter — 4 operation(s) for webhooks.
  name: FirstPromoter Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhook subscriptions
    question: Which webhooks have I subscribed to for campaign events?
  - id: postWebhooks
    intent: Create a webhook subscription
    question: How do I get a webhook sent to my server when a campaign event happens?
  - id: getWebhooksEventTypes
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  - id: postWebhooksTest
    intent: Send a test webhook to a URL
    question: Can I send a sample payload to my endpoint before creating a webhook?
  - id: getWebhooksById
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscription use?
  - id: putWebhooksById
    intent: Update a webhook subscription
    question: How do I change the URL a webhook delivers to?
  - id: deleteWebhooksById
    intent: Delete a webhook subscription
    question: How do I permanently remove a webhook subscription?
  phrasing_ops: 7
  slug: firstpromoter-webhooks-api
artifact_total: 89
asyncapis:
- description: ''
  name: Firstpromoter Webhooks
  slug: firstpromoter-webhooks
collections:
- collection_type: open
  name: FirstPromoter Admin Payouts API
  slug: open-firstpromoter-v2-advanced-payout-methods
- collection_type: open
  name: FirstPromoter Admin API - Products
  slug: open-firstpromoter-v2-advanced-products
- collection_type: open
  name: FirstPromoter Assets
  slug: open-firstpromoter-v2-affiliate-assets
- collection_type: open
  name: FirstPromoter Affiliate Campaigns API
  slug: open-firstpromoter-v2-affiliate-campaigns
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-commissions
- collection_type: open
  name: FirstPromoter Contract Documents API
  slug: open-firstpromoter-v2-affiliate-contract-documents
- collection_type: open
  name: FirstPromoter Email Settings API
  slug: open-firstpromoter-v2-affiliate-email-settings
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-payout-methods
- collection_type: open
  name: FirstPromoter Affiliate Payouts API
  slug: open-firstpromoter-v2-affiliate-payouts
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-promo-codes
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-promoter-campaigns
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-promoters
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-referral-links
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-referrals
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-affiliate-reports
- collection_type: open
  name: FirstPromoter Asset Categories API
  slug: open-firstpromoter-v2-asset-categories
- collection_type: open
  name: FirstPromoter Assets API
  slug: open-firstpromoter-v2-assets
- collection_type: open
  name: FirstPromoter Batch Processes API
  slug: open-firstpromoter-v2-batches
- collection_type: open
  name: FirstPromoter Campaigns API
  slug: open-firstpromoter-v2-campaigns
- collection_type: open
  name: FirstPromoter Commissions API
  slug: open-firstpromoter-v2-commissions
- collection_type: open
  name: FirstPromoter Contract Documents API
  slug: open-firstpromoter-v2-contract-documents
- collection_type: open
  name: FirstPromoter Contracts API
  slug: open-firstpromoter-v2-contracts
- collection_type: open
  name: FirstPromoter Custom Referral Statuses API
  slug: open-firstpromoter-v2-custom-referral-statuses
- collection_type: open
  name: FirstPromoter Dashboards API
  slug: open-firstpromoter-v2-dashboard
- collection_type: open
  name: FirstPromoter Email API
  slug: open-firstpromoter-v2-emails
- collection_type: open
  name: FirstPromoter Invoices API
  slug: open-firstpromoter-v2-invoices
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-payent-batches
- collection_type: open
  name: FirstPromoter Admin Payouts API
  slug: open-firstpromoter-v2-payouts
- collection_type: open
  name: FirstPromoter PromoCodes API
  slug: open-firstpromoter-v2-promocodes
- collection_type: open
  name: FirstPromoter Promoter Campaigns API
  slug: open-firstpromoter-v2-promoter-campaigns
- collection_type: open
  name: FirstPromoter API
  slug: open-firstpromoter-v2-promoters
- collection_type: open
  name: FirstPromoter Referral Custom Status API
  slug: open-firstpromoter-v2-referral-custom-status
- collection_type: open
  name: FirstPromoter Admin API
  slug: open-firstpromoter-v2-referrals
- collection_type: open
  name: FirstPromoter Reports API
  slug: open-firstpromoter-v2-reports
- collection_type: open
  name: FirstPromoter Admin API - Rewards
  slug: open-firstpromoter-v2-rewards
- collection_type: open
  name: FirstPromoter Tracking API V2
  slug: open-firstpromoter-v2-tracking
- collection_type: open
  name: FirstPromoter Admin API — Webhooks
  slug: open-firstpromoter-v2-webhooks
common:
- group: other
  href: https://artifacts.apis.io/firstpromoter/capabilities/firstpromoter-capability-edges.yml
  title: FirstPromoter Business Capability Map
  type: CapabilityMap
  url: capabilities/firstpromoter-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-advanced-payout-methods-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-advanced-payout-methods-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-advanced-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-advanced-products-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-assets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-assets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-commissions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-commissions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-contract-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-contract-documents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-email-settings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-email-settings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-payout-methods-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-payout-methods-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-payouts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-payouts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-promo-codes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-promo-codes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-promoter-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-promoter-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-promoters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-promoters-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-referral-links-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-referral-links-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-referrals-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-referrals-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-affiliate-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-affiliate-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-asset-categories-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-asset-categories-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-assets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-assets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-batches-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-batches-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-commissions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-commissions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-contract-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-contract-documents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-contracts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-contracts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-custom-referral-statuses-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-custom-referral-statuses-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-dashboard-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-dashboard-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-emails-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-emails-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-invoices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-invoices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-payent-batches-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-payent-batches-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-payouts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-payouts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-promocodes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-promocodes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-promoter-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-promoter-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-promoters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-promoters-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-referral-custom-status-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-referral-custom-status-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-referrals-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-referrals-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-rewards-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-rewards-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-tracking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-tracking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/firstpromoter/overlays/firstpromoter-v2-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firstpromoter-v2-webhooks-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://firstpromoter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.firstpromoter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firstpromoter.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.firstpromoter.com/api-reference-v2/api-admin/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.firstpromoter.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.firstpromoter.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.firstpromoter.com/en/
- group: company
  title: ''
  type: Blog
  url: https://firstpromoter.com/blog
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/firstpromoter
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firstpromoter
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/first-promoter
- group: other
  title: ''
  type: X
  url: https://x.com/firstpromoter
- group: commercial
  title: ''
  type: Pricing
  url: https://firstpromoter.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.firstpromoter.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.firstpromoter.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstpromoter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstpromoter.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://firstpromoter.com/gdpr
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.firstpromoter.com/
- group: operate
  href: https://artifacts.apis.io/firstpromoter/changelog/firstpromoter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/firstpromoter-changelog.yml
- group: agent
  href: https://artifacts.apis.io/firstpromoter/agentic-access/firstpromoter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firstpromoter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/firstpromoter/security/firstpromoter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstpromoter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/firstpromoter/authentication/firstpromoter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firstpromoter-authentication.yml
- group: auth
  href: https://artifacts.apis.io/firstpromoter/scopes/firstpromoter-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/firstpromoter-scopes.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/vocabulary/firstpromoter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firstpromoter-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/json-ld/firstpromoter-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/firstpromoter-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/firstpromoter/plans/firstpromoter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firstpromoter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/firstpromoter/rate-limits/firstpromoter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firstpromoter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/firstpromoter/finops/firstpromoter-finops.yml
  title: ''
  type: FinOps
  url: finops/firstpromoter-finops.yml
- group: build
  href: https://artifacts.apis.io/firstpromoter/packages/firstpromoter-packages.yml
  title: ''
  type: Packages
  url: packages/firstpromoter-packages.yml
- group: build
  href: https://artifacts.apis.io/firstpromoter/packages/firstpromoter-packages.yml
  title: ''
  type: SDKs
  url: packages/firstpromoter-packages.yml
- group: agent
  href: https://artifacts.apis.io/firstpromoter/well-known/firstpromoter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firstpromoter-well-known.yml
- group: agent
  href: https://artifacts.apis.io/firstpromoter/mcp/firstpromoter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firstpromoter-mcp.yml
- group: build
  href: https://artifacts.apis.io/firstpromoter/mcp/firstpromoter-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/firstpromoter-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/firstpromoter/a2a/firstpromoter-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/firstpromoter-a2a.yml
- group: agent
  href: https://artifacts.apis.io/firstpromoter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/firstpromoter/llms/firstpromoter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firstpromoter-llms.txt
- group: design
  href: https://artifacts.apis.io/firstpromoter/conventions/firstpromoter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firstpromoter-conventions.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/conformance/firstpromoter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firstpromoter-conformance.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/errors/firstpromoter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firstpromoter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/lifecycle/firstpromoter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/firstpromoter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/data-model/firstpromoter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firstpromoter-data-model.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/components/firstpromoter-components.yml
  title: ''
  type: Components
  url: components/firstpromoter-components.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/asyncapi/firstpromoter-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/firstpromoter-webhooks.yml
- group: design
  href: https://artifacts.apis.io/firstpromoter/rules/firstpromoter-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/firstpromoter-jsonschema-spectral-rules.yml
- group: docs
  href: https://artifacts.apis.io/firstpromoter/json-schema/firstpromoter-promoter-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/firstpromoter-promoter-schema.json
- group: docs
  href: https://artifacts.apis.io/firstpromoter/json-schema/firstpromoter-referral-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/firstpromoter-referral-schema.json
- group: docs
  href: https://artifacts.apis.io/firstpromoter/json-schema/firstpromoter-commission-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/firstpromoter-commission-schema.json
- group: build
  href: https://artifacts.apis.io/firstpromoter/examples/firstpromoter-create-promoter-example.json
  title: ''
  type: Examples
  url: examples/firstpromoter-create-promoter-example.json
- group: build
  href: https://artifacts.apis.io/firstpromoter/examples/firstpromoter-track-sale-example.json
  title: ''
  type: Examples
  url: examples/firstpromoter-track-sale-example.json
- group: build
  href: https://artifacts.apis.io/firstpromoter/examples/firstpromoter-webhook-event-example.json
  title: ''
  type: Examples
  url: examples/firstpromoter-webhook-event-example.json
- group: commercial
  href: https://artifacts.apis.io/firstpromoter/terms/firstpromoter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firstpromoter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firstpromoter/compliance/firstpromoter-compliance.yml
  title: ''
  type: Attestations
  url: compliance/firstpromoter-compliance.yml
- group: other
  href: https://artifacts.apis.io/firstpromoter/eligibility/firstpromoter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firstpromoter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/firstpromoter/ai-preferences/firstpromoter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/firstpromoter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/firstpromoter/data-license/firstpromoter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firstpromoter-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firstpromoter/skills
created: '2026-06-13'
description: FirstPromoter is an affiliate, referral and influencer marketing platform for SaaS and subscription businesses, run by Igil Web SRL since 2016. It tracks clicks, leads and sales, manages promoters and campaigns, calculates multi-tier commissions and rewards, and pays affiliates through PayPal, Wise, Stripe and managed payouts. The public v2 REST API spans 37 first-party OpenAPI definitions and 179 operations across an admin surface, a promoter-facing surface and a server-side tracking surface, alongside a 44-event webhooks v2 system, a browser tracking library, and a remote MCP server for AI clients.
examples:
- key_count: 3
  name: FirstPromoter Create Promoter Example
  slug: firstpromoter-create-promoter-example
- key_count: 3
  name: FirstPromoter Track Sale Example
  slug: firstpromoter-track-sale-example
- key_count: 4
  name: FirstPromoter Webhook Event Example
  slug: firstpromoter-webhook-event-example
finops:
- has_sources: true
  method: derived
  name: FirstPromoter Finops
  primary_unit: subscription
  service_category: ''
  slug: firstpromoter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firstpromoter.png
json_schemas:
- name: Commission
  property_count: 11
  slug: firstpromoter-commission
- name: Promoter
  property_count: 14
  slug: firstpromoter-promoter
- name: Referral
  property_count: 10
  slug: firstpromoter-referral
jsonld:
- class_count: 37
  name: Firstpromoter Context
  property_count: 9
  slug: firstpromoter-context
layout: provider
mcp_servers:
- description: FirstPromoter ships a first-party remote MCP server at https://mcp.firstpromoter.com. It is an HTTP-transport server behind OAuth 2.1 (authorization code + PKCE S256, RFC 7591 dynamic client registrat
  name: FirstPromoter MCP Server
  slug: firstpromoter-mcp-server
modified: '2026-08-13'
name: FirstPromoter
nav: Providers
network: true
overview: 'FirstPromoter publishes 37 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Asset Categories API, Assets API, Batch Processes API, and 27 more. Tagged areas include Affiliate Marketing, Referral Tracking, Software-as-a-Service, Commission Management, and Reward Distribution.


  The FirstPromoter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FirstPromoter''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 88 more developer resources.'
plans:
- name: FirstPromoter Plans Pricing
  plan_count: 6
  slug: firstpromoter-plans-pricing
- name: FirstPromoter Price Estimates
  plan_count: 0
  slug: firstpromoter-price-estimates
random_paper: 0
rate_limits:
- limit_count: 1
  name: FirstPromoter Rate Limits
  slug: firstpromoter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FirstPromoter — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: firstpromoter-jsonschema-spectral-rules
scopes:
- name: FirstPromoter Scopes
  scope_count: 2
  slug: firstpromoter-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.7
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
    base: 59.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.68
  coverage:
    artifact_dirs: 46
    catalog_earned: 75.5
    catalog_earned_first_party: 20.0
    catalog_gap: 39.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 66.6
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/firstpromoter/firstpromoter-2026-06-20T181244.png
security:
- kind: authentication
  name: FirstPromoter Authentication
  slug: firstpromoter-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: FirstPromoter Domain Security
  slug: firstpromoter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Firstpromoter
  slug: firstpromoter-firstpromoter
  url: https://artifacts.apis.io/firstpromoter/skills/firstpromoter-firstpromoter.md
- name: firstpromoter-onboard-a-promoter
  slug: firstpromoter-onboard-a-promoter
  url: https://artifacts.apis.io/firstpromoter/skills/firstpromoter-onboard-a-promoter.md
- name: firstpromoter-subscribe-to-webhooks
  slug: firstpromoter-subscribe-to-webhooks
  url: https://artifacts.apis.io/firstpromoter/skills/firstpromoter-subscribe-to-webhooks.md
- name: firstpromoter-track-revenue-events
  slug: firstpromoter-track-revenue-events
  url: https://artifacts.apis.io/firstpromoter/skills/firstpromoter-track-revenue-events.md
slug: firstpromoter
tags:
- Affiliate Marketing
- Referral Tracking
- Software-as-a-Service
- Commission Management
- Reward Distribution
- Promoters
- Partner Marketing
- Influencer Marketing
- Payouts
- Attribution
- Webhook
- MCP
- A2A
website: https://firstpromoter.com/
---
