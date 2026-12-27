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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 106
  human_in_the_loop: 3
  name: Ironfang Agentic Access
  operation_count: 230
  slug: ironfang-agentic-access
  summary_line: 230 operations · 106 acting · 3 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.ironfang.com/render
  baseurl_source: declared
  conformant_ops: 1
  description: Usage against quota.
  name: Ironfang Account API
  phrasing_intents:
  - id: getCapabilities
    intent: List what Ironfang Render offers
    question: Which render formats and options does Ironfang Render actually support?
  - id: listRequests
    intent: List render requests from the last seven days
    question: What did my renders do over the last week?
  - id: getUsage
    intent: Show this month's render usage
    question: How much of my render allowance have I used this month?
  phrasing_ops: 3
  slug: ironfang-account-api
- baseURL: https://api.ironfang.com/render
  baseurl_source: declared
  description: Up to 100 renders submitted, and refused, together.
  name: Ironfang Batches API
  phrasing_intents:
  - id: listBatches
    intent: List render batches
    question: What render batches have I submitted?
  - id: submitBatch
    intent: Submit a batch of render jobs
    question: How do I render many pages to images in one submission?
  - id: getBatch
    intent: Poll a render batch
    question: Has my render batch finished yet?
  phrasing_ops: 3
  slug: ironfang-batches-api
- baseURL: https://api.ironfang.com/render
  baseurl_source: declared
  description: Where a finished job goes - a signed webhook, or your own S3 bucket.
  name: Ironfang Destinations API
  phrasing_intents:
  - id: createDestination
    intent: Register a delivery destination
    question: How do I send rendered pages to a webhook URL?
  - id: listDestinations
    intent: List delivery destinations
    question: Which destinations have I registered for delivery?
  - id: getDestination
    intent: Get a delivery destination
    question: What type and status is a particular destination?
  - id: updateDestination
    intent: Rename or enable a destination
    question: Can I rename a destination or turn it back on?
  - id: deleteDestination
    intent: Remove a delivery destination
    question: How do I stop a webhook from receiving deliveries?
  - id: testDestination
    intent: Test a destination now
    question: Can I send a test event to a webhook destination?
  - id: listDeliveries
    intent: List deliveries
    question: Which deliveries to a destination failed?
  - id: getDelivery
    intent: Get a delivery and its posted body
    question: What did a failed delivery actually post to my endpoint?
  phrasing_ops: 9
  slug: ironfang-destinations-api
- baseURL: https://api.ironfang.com/render
  baseurl_source: declared
  description: The Jobs API from Ironfang — 4 operation(s) for jobs.
  name: Ironfang Jobs API
  phrasing_intents:
  - id: submitJob
    intent: Submit a durable render job
    question: How do I render a screenshot and get a signed link to the result later?
  - id: listJobs
    intent: List render jobs
    question: Which render jobs have I submitted?
  - id: getJob
    intent: Poll a render job
    question: Has my render job finished yet?
  - id: cancelJob
    intent: Cancel a render job
    question: Can I cancel a render job that is still running?
  - id: getJobResult
    intent: Download a finished render
    question: Where do I download the image or PDF a job produced?
  - id: getSignedResult
    intent: Download a result by signed link
    question: How do I download a render result using the link from a job?
  phrasing_ops: 6
  slug: ironfang-jobs-api
- baseURL: https://api.ironfang.com/render
  baseurl_source: declared
  description: Turn a URL or HTML into an image, PDF or video.
  name: Ironfang Render API
  phrasing_intents:
  - id: createScreenshot
    intent: Render a screenshot of a web page
    question: How do I take a screenshot of a web page at a specific size?
  - id: createQr
    intent: Generate a scannable QR code
    question: How do I generate a QR code that a phone can scan?
  - id: createPdf
    intent: Render a web page as a PDF
    question: How do I print a web page to PDF with a header and footer?
  - id: createClip
    intent: Render a video clip
    question: How do I render a video clip of a page with captions and a watermark?
  - id: createSitePreview
    intent: Record a scrolling preview of a website
    question: How do I record a video preview of a long web page?
  phrasing_ops: 5
  slug: ironfang-render-api
- baseURL: https://api.ironfang.com/render
  baseurl_source: declared
  description: Shareable render URLs that need no API key.
  name: Ironfang Signed URLs API
  phrasing_intents:
  - id: createSignedUrl
    intent: Mint a signed render URL
    question: How do I get a link that renders a page without an API key?
  - id: renderSignedUrl
    intent: Render a page from a signed URL
    question: Can I embed a signed URL directly in an email?
  phrasing_ops: 2
  slug: ironfang-signed-urls-api
- baseURL: https://api.ironfang.com/render
  baseurl_source: declared
  description: Stored HTML with `{{variable}}` placeholders, rendered on demand.
  name: Ironfang Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List rendering templates
    question: Which HTML templates have I saved for rendering pages into images?
  - id: createTemplate
    intent: Create a rendering template
    question: How do I save an HTML template with placeholders for later rendering?
  - id: getTemplate
    intent: Fetch a rendering template
    question: What HTML and dimensions does a saved template have?
  - id: updateTemplate
    intent: Replace a rendering template
    question: How do I overwrite an existing template's HTML and dimensions?
  - id: deleteTemplate
    intent: Delete a rendering template
    question: How do I remove a template so it can't be rendered again?
  - id: renderTemplate
    intent: Render a template into an image
    question: How do I turn a template's HTML into an image with placeholder values?
  phrasing_ops: 6
  slug: ironfang-templates-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Stored screenshots and other captured artifacts.
  name: Ironfang Audit Artifacts API
  phrasing_intents:
  - id: getArtifactsByArtifactId
    intent: Stream a raw audit artifact
    question: How do I download the raw file behind an audit artifact?
  phrasing_ops: 1
  slug: ironfang-audit-artifacts-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Audit runs, their pages and evidence.
  name: Ironfang Audit Audits API
  phrasing_intents:
  - id: listAudits
    intent: List my organisation's audits
    question: Which website audits has my organisation run?
  - id: getAuditsByAuditId
    intent: Get an audit's lifecycle and integrity state
    question: Has my audit passed its rules yet, or is it still processing?
  - id: listAuditsByAuditIdPages
    intent: Page an audit's observations
    question: How do I see every page an audit checked?
  - id: listAuditsByAuditIdEvidence
    intent: Download an audit's evidence ZIP
    question: Where do I download the signed evidence ZIP for a completed audit?
  - id: exportAuditsByAuditId
    intent: Export an audit's evidence to S3
    question: How do I send an audit's evidence bundle to my own S3 bucket?
  phrasing_ops: 5
  slug: ironfang-audit-audits-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: The account event stream.
  name: Ironfang Audit Events API
  phrasing_intents:
  - id: listEvents
    intent: List recent product events
    question: What audit and compliance events has Ironfang recorded recently?
  phrasing_ops: 1
  slug: ironfang-audit-events-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Where exports are delivered.
  name: Ironfang Audit Export Destinations API
  phrasing_intents:
  - id: listExportDestinations
    intent: List S3 export destinations
    question: Which S3 buckets are my audit exports going to?
  - id: createExportDestinations
    intent: Store an S3 bucket for audit exports
    question: How do I store an S3 bucket so Ironfang can export site audits into it?
  - id: testExportDestinationsByDestinationId
    intent: Test an S3 export destination
    question: How do I check that my S3 destination is reachable?
  phrasing_ops: 3
  slug: ironfang-audit-exportdestinations-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Evidence bundle exports.
  name: Ironfang Audit Exports API
  phrasing_intents:
  - id: listExports
    intent: List audit export jobs
    question: Which audit exports has my organisation completed?
  phrasing_ops: 1
  slug: ironfang-audit-exports-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Findings raised by audits.
  name: Ironfang Audit Findings API
  phrasing_intents:
  - id: listFindings
    intent: List outstanding audit findings
    question: What problems are still open on my site's audit inbox?
  - id: getFindingsSummary
    intent: Summarize the audit findings inbox
    question: How many findings are open, acknowledged or accepted right now?
  - id: bulkUpdateFindings
    intent: Apply one decision to many findings
    question: Can I assign a batch of findings to a teammate at once?
  - id: getFindingsByFindingId
    intent: Get one audit finding
    question: What is the current triage state of a specific finding?
  - id: updateFindingsByFindingId
    intent: Assign, schedule or close a finding
    question: How do I assign a finding to a teammate?
  - id: listFindingsByFindingIdEvents
    intent: Read a finding's change history
    question: Who changed a finding and when?
  phrasing_ops: 6
  slug: ironfang-audit-findings-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Scheduled re-audits of a site.
  name: Ironfang Audit Monitors API
  phrasing_intents:
  - id: listMonitors
    intent: List website monitors
    question: Which websites am I auditing and how many pages does each capture?
  - id: getMonitorsByMonitorId
    intent: Get a monitor's configuration
    question: What URLs and capture profile does a monitor use?
  - id: updateMonitorsByMonitorId
    intent: Change a monitor's settings
    question: How do I change a monitor's cadence or anchor minute?
  - id: replaceMonitorsByMonitorIdUrls
    intent: Replace a monitor's URL list
    question: How do I add or remove URLs from a monitor?
  - id: pauseMonitorsByMonitorId
    intent: Pause a monitor's scheduling
    question: How do I stop a monitor from running future audits?
  - id: resumeMonitorsByMonitorId
    intent: Resume a monitor's scheduling
    question: How do I restart a paused monitor?
  - id: archiveMonitorsByMonitorId
    intent: Archive a monitor
    question: How do I permanently stop a monitor from running again?
  - id: runMonitorsByMonitorId
    intent: Queue an immediate audit for a monitor
    question: How do I run a monitor's audit right now?
  phrasing_ops: 9
  slug: ironfang-audit-monitors-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: How the organisation is notified.
  name: Ironfang Audit Notification Preferences API
  phrasing_intents:
  - id: getNotificationPreferences
    intent: Get the organisation's audit email preferences
    question: Which audit events does my organisation get emailed about?
  - id: replaceNotificationPreferences
    intent: Set audit email notification preferences
    question: Which events trigger audit emails?
  phrasing_ops: 2
  slug: ironfang-audit-notificationpreferences-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Notifications raised for the organisation.
  name: Ironfang Audit Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List recent audit notification emails
    question: Did my organisation's audit notification emails go out?
  phrasing_ops: 1
  slug: ironfang-audit-notifications-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Per-page observations and comparisons.
  name: Ironfang Audit Page Observations API
  phrasing_intents:
  - id: getPageObservationsByObservationId
    intent: Get one page audit observation
    question: What did the audit find for a specific page observation?
  - id: getPageObservationsByObservationIdComparison
    intent: Compare an observation to the one before
    question: What changed between this page observation and the one before it?
  phrasing_ops: 2
  slug: ironfang-audit-pageobservations-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Pages within an audit.
  name: Ironfang Audit Pages API
  phrasing_intents:
  - id: listPagesByPageIdObservations
    intent: List a page's audit observations
    question: What did my website audit find on each run?
  phrasing_ops: 1
  slug: ironfang-audit-pages-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Quoted, fixed-price extensions of hosted evidence retention.
  name: Ironfang Audit Retention API
  phrasing_intents:
  - id: createRetentionQuote
    intent: Price a retention extension for audits
    question: How much would it cost to keep my hosted evidence for a few more months?
  - id: purchaseRetentionQuote
    intent: Buy a retention quote
    question: How do I buy a retention quote exactly as quoted?
  phrasing_ops: 2
  slug: ironfang-audit-retention-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Installable rule packs.
  name: Ironfang Audit Rule Packs API
  phrasing_intents:
  - id: listRulePacks
    intent: Browse the rule pack catalogue
    question: What rule packs does Ironfang offer?
  - id: upgradeRulePacksInstalledByInstallationId
    intent: Upgrade an installed rule pack
    question: How do I get the latest rules into a pack I already installed?
  - id: deleteRulePacksInstalledByInstallationId
    intent: Uninstall a rule pack
    question: How do I retire a rule pack from my site?
  phrasing_ops: 3
  slug: ironfang-audit-rulepacks-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Rules and their revisions.
  name: Ironfang Audit Rules API
  phrasing_intents:
  - id: getRulesByLineageId
    intent: Get a rule's active revision
    question: What does the current version of a rule say?
  - id: updateRulesByLineageId
    intent: Revise a rule
    question: How do I change a rule's configuration and make it active?
  - id: deleteRulesByLineageId
    intent: Retire a rule permanently
    question: How do I retire a rule so it's never evaluated again?
  - id: listRulesByLineageIdRevisions
    intent: List a rule's revision history
    question: What revisions has a rule had over time?
  - id: enableRulesByLineageId
    intent: Enable a rule for future audits
    question: How do I start evaluating a rule in future audits?
  - id: disableRulesByLineageId
    intent: Disable a rule for future audits
    question: How do I stop a rule from being evaluated in future audits?
  phrasing_ops: 6
  slug: ironfang-audit-rules-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Sites under audit.
  name: Ironfang Audit Sites API
  phrasing_intents:
  - id: listSites
    intent: List websites registered to my organisation
    question: Which websites has my organisation registered for auditing?
  - id: createSites
    intent: Register a new website for auditing
    question: How do I register a new website for automated audits?
  - id: getSitesBySiteId
    intent: Get a website's configuration and activity facts
    question: What configuration and activity facts are stored for one of my sites?
  - id: listSitesBySiteIdRules
    intent: List a site's deterministic rules
    question: Which deterministic rules are configured for one of my sites?
  - id: createSitesBySiteIdRules
    intent: Create a deterministic rule on a site
    question: How do I add a new rule to a specific website?
  - id: listSitesBySiteIdRulePacks
    intent: List rule packs installed on a site
    question: Which rule packs are installed on one of my sites?
  - id: createSitesBySiteIdRulePacks
    intent: Install a rule pack on a site
    question: How do I install a rule pack from the catalogue on a website?
  - id: listSitesBySiteIdAudits
    intent: List a site's audit runs
    question: What audit runs have been run on one of my websites?
  phrasing_ops: 11
  slug: ironfang-audit-sites-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: This month's metered use, capacity and hosted evidence.
  name: Ironfang Audit Usage API
  phrasing_intents:
  - id: getProductHome
    intent: Get portal setup facts and recent activity
    question: What setup counts and recent activity does my organisation have in the portal?
  - id: getUsage
    intent: See this month's metered usage and capacity
    question: How many captures and retention extensions have I used this month?
  phrasing_ops: 2
  slug: ironfang-audit-usage-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  conformant_ops: 0
  description: Public verification of evidence bundles.
  name: Ironfang Audit Verify API
  phrasing_intents:
  - id: createVerifyBundles
    intent: Verify an audit evidence ZIP
    question: How do I check an Ironfang Audit ZIP for a valid signature and timestamp?
  - id: listVerifySigningKeys
    intent: List the audit signing-key ledger
    question: Which public signing keys are used to verify Ironfang Audit evidence?
  phrasing_ops: 2
  slug: ironfang-audit-verify-api
- baseURL: https://api.ironfang.com/audit
  baseurl_source: declared
  description: Webhook endpoints and deliveries.
  name: Ironfang Audit Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints does my organisation have configured?
  - id: createWebhooks
    intent: Create a signed webhook endpoint
    question: How do I register a URL to receive audit events?
  - id: testWebhooksByEndpointId
    intent: Send a test event to an endpoint
    question: How do I check that my endpoint accepts webhook events?
  - id: rotateWebhooksByEndpointIdSecret
    intent: Rotate an endpoint's signing secret
    question: How do I rotate the signing secret of a webhook endpoint?
  - id: listWebhookDeliveries
    intent: List webhook deliveries
    question: Which webhook deliveries failed for my organisation?
  - id: getWebhookDelivery
    intent: Read one webhook delivery
    question: What was the payload and response of a specific webhook delivery?
  - id: listWebhooksByEndpointIdDeliveries
    intent: List deliveries for one endpoint
    question: What deliveries has a particular endpoint received?
  - id: updateWebhooksByEndpointId
    intent: Enable, disable or change events for an endpoint
    question: How do I disable a webhook endpoint temporarily?
  phrasing_ops: 10
  slug: ironfang-audit-webhooks-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Ironfang Finance usage as the organisation's billing account meters it, beside Finance's own content-free record. Payment, limits and invoices belong to the account at /billing/v1.
  name: Ironfang Finance E-Invoicing Billing API
  phrasing_intents:
  - id: getEinvoiceUsage
    intent: Read e-invoice validation usage for a month
    question: How many e-invoices did I validate last month?
  phrasing_ops: 1
  slug: ironfang-finance-billing-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Destinations subscribe to future terminal validation/generation operations in their organisation.
  name: Ironfang Finance E-Invoicing Deliveries API
  phrasing_intents:
  - id: createEinvoiceDestination
    intent: Create a webhook or S3 destination
    question: How do I send validated e-invoices to a webhook or S3 bucket?
  - id: listEinvoiceDestinations
    intent: List active invoice delivery destinations
    question: Which webhook and S3 destinations are set up for delivering validated e-invoices?
  - id: getEinvoiceDestination
    intent: Read an invoice destination
    question: What configuration does a particular invoice destination have?
  - id: updateEinvoiceDestination
    intent: Enable, disable or rotate an invoice destination
    question: How do I turn off a destination without deleting it?
  - id: deleteEinvoiceDestination
    intent: Retire and erase an invoice destination
    question: How do I retire a webhook destination and wipe its stored credentials?
  - id: listEinvoiceDeliveries
    intent: List e-invoice delivery history
    question: Which validated e-invoices have been delivered to which destinations?
  - id: getEinvoiceDelivery
    intent: Read an e-invoice delivery and its attempt history
    question: What happened when a particular e-invoice was delivered?
  - id: retryEinvoiceDelivery
    intent: Retry a failed e-invoice delivery
    question: How do I resend a failed e-invoice delivery without revalidating it?
  phrasing_ops: 8
  slug: ironfang-finance-deliveries-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Deterministic JSON-to-UBL generation, validated before success.
  name: Ironfang Finance E-Invoicing Generation API
  phrasing_intents:
  - id: generateEInvoice
    intent: Generate and validate a UBL e-invoice
    question: How do I generate a UBL e-invoice that is validated against the latest EN 16931 ruleset?
  phrasing_ops: 1
  slug: ironfang-finance-generation-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Authenticated durable validation and generation jobs and ordered batches.
  name: Ironfang Finance E-Invoicing Jobs API
  phrasing_intents:
  - id: listEinvoiceJobs
    intent: List e-invoice validation jobs
    question: Which e-invoice validation jobs has my tenant submitted?
  - id: createEinvoiceJob
    intent: Submit one e-invoice for validation
    question: How do I validate a single e-invoice against the EN 16931 rules?
  - id: getEinvoiceJob
    intent: Get an e-invoice job
    question: What is the status of a specific e-invoice validation job?
  - id: cancelEinvoiceJob
    intent: Cancel an e-invoice job
    question: Can I cancel an e-invoice validation job that is still queued?
  - id: listEinvoiceBatches
    intent: List UBL e-invoice batches
    question: Which batches of e-invoices have been created for my tenant?
  - id: createEinvoiceBatch
    intent: Submit an ordered batch of e-invoices
    question: How do I validate a batch of e-invoices in one request?
  - id: getEinvoiceBatch
    intent: Get an e-invoice batch
    question: What is the status of a specific e-invoice batch?
  - id: cancelEinvoiceBatch
    intent: Cancel an e-invoice batch
    question: How do I cancel a batch of e-invoices I ordered but it hasn't finished?
  phrasing_ops: 8
  slug: ironfang-finance-jobs-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Safe readable PDFs of retained successfully validated generation results.
  name: Ironfang Finance E-Invoicing Rendering API
  phrasing_intents:
  - id: renderEinvoice
    intent: Render a saved e-invoice generation as PDF
    question: How do I turn a saved e-invoice generation into a readable PDF?
  phrasing_ops: 1
  slug: ironfang-finance-rendering-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  conformant_ops: 1
  description: Signed validation observations and independent report integrity verification.
  name: Ironfang Finance E-Invoicing Reports API
  phrasing_intents:
  - id: createEinvoiceReport
    intent: Download a signed report for a retained e-invoice result
    question: How do I download the signed report for an e-invoice validation I already ran?
  - id: verifyEinvoiceReport
    intent: Verify an e-invoice report's integrity locally
    question: Can I check an e-invoice report's signature without logging in?
  - id: getEinvoiceReportKeys
    intent: Get the public keys for e-invoice report signatures
    question: Which public keys are used to sign e-invoice reports?
  phrasing_ops: 3
  slug: ironfang-finance-reports-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Authenticated retained validation and generation results.
  name: Ironfang Finance E-Invoicing Results API
  phrasing_intents:
  - id: listValidationResults
    intent: List saved e-invoice validation results
    question: Which e-invoice validations have I saved?
  - id: getValidationResult
    intent: Read a saved e-invoice validation result
    question: What did the validation find in a saved result?
  - id: deleteValidationResult
    intent: Delete a saved e-invoice validation result
    question: Can I delete a saved e-invoice validation result?
  phrasing_ops: 3
  slug: ironfang-finance-results-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  conformant_ops: 1
  description: The immutable ruleset registry validation results are pinned to.
  name: Ironfang Finance E-Invoicing Rulesets API
  phrasing_intents:
  - id: listEInvoiceRulesets
    intent: List e-invoice rulesets for validation
    question: Which EN 16931 and Peppol BIS rulesets can I validate against?
  - id: getEInvoiceRuleset
    intent: Look up an e-invoice ruleset
    question: Which EN 16931 release ruleset did a validation use?
  phrasing_ops: 2
  slug: ironfang-finance-rulesets-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: PHIVE validation of UBL Invoice and CreditNote XML with structured findings.
  name: Ironfang Finance E-Invoicing Validation API
  phrasing_intents:
  - id: validateEInvoice
    intent: Validate a UBL e-invoice
    question: Is this UBL invoice valid against the latest EN 16931 rules?
  phrasing_ops: 1
  slug: ironfang-finance-validation-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Webhook and S3 deliveries of V1 and V2 events together.
  name: Ironfang Finance E-Invoicing V2 Deliveries API
  phrasing_intents:
  - id: listEInvoiceDeliveriesV2
    intent: List e-invoice deliveries
    question: Which webhook and S3 deliveries of my e-invoices have been made?
  - id: getEInvoiceDeliveryV2
    intent: Get an e-invoice delivery and its attempts
    question: What happened when an e-invoice delivery failed?
  - id: retryEInvoiceDeliveryV2
    intent: Retry a failed e-invoice delivery
    question: How do I resend an e-invoice delivery that failed?
  phrasing_ops: 3
  slug: ironfang-finance-v2-deliveries-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Durable validation jobs and batches, V1 and V2 together.
  name: Ironfang Finance E-Invoicing V2 Jobs API
  phrasing_intents:
  - id: submitEInvoiceJobV2
    intent: Queue one e-invoice for validation
    question: How do I validate a single e-invoice document?
  - id: listEInvoiceJobsV2
    intent: List e-invoice validation jobs
    question: Which e-invoice validation jobs has my organisation queued?
  - id: getEInvoiceJobV2
    intent: Get one e-invoice validation job
    question: What is the status and outcome of one e-invoice job?
  - id: cancelEInvoiceJobV2
    intent: Cancel an e-invoice validation job
    question: Can I cancel a single e-invoice job that hasn't finished?
  - id: submitEInvoiceBatchV2
    intent: Queue a batch of e-invoices for validation
    question: How do I validate up to 100 e-invoices in one batch?
  - id: listEInvoiceBatchesV2
    intent: List e-invoice validation batches
    question: Which e-invoice validation batches has my organisation run?
  - id: getEInvoiceBatchV2
    intent: Get one e-invoice validation batch
    question: What is the status of each invoice in a validation batch?
  - id: cancelEInvoiceBatchV2
    intent: Cancel an e-invoice validation batch
    question: Can I cancel every unfinished job in a batch?
  phrasing_ops: 8
  slug: ironfang-finance-v2-jobs-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Signed reports of retained results, and their verification.
  name: Ironfang Finance E-Invoicing V2 Reports API
  phrasing_intents:
  - id: createEInvoiceReportV2
    intent: Download a signed report of a retained e-invoice result
    question: How do I get a signed ZIP report of an e-invoice result I already retained?
  - id: verifyEInvoiceReportV2
    intent: Verify a signed e-invoice report without an account
    question: Can I verify a signed e-invoice report without logging in?
  phrasing_ops: 2
  slug: ironfang-finance-v2-reports-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Retained results, V1 and V2 together.
  name: Ironfang Finance E-Invoicing V2 Results API
  phrasing_intents:
  - id: listEInvoiceResultsV2
    intent: List retained e-invoice results
    question: Which e-invoice validations and generations has my organisation kept?
  - id: getEInvoiceResultV2
    intent: Read one retained e-invoice result
    question: What did a specific e-invoice validation return?
  - id: deleteEInvoiceResultV2
    intent: Erase a retained e-invoice result early
    question: Can I delete an e-invoice result before its 30 days are up?
  phrasing_ops: 3
  slug: ironfang-finance-v2-results-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  conformant_ops: 1
  description: The immutable releases a validation can name.
  name: Ironfang Finance E-Invoicing V2 Rulesets API
  phrasing_intents:
  - id: listEInvoiceRulesetsV2
    intent: List e-invoice ruleset releases
    question: Which e-invoice ruleset releases are available for validation?
  - id: getEInvoiceRulesetV2
    intent: Get an e-invoice ruleset release
    question: What pipeline and layers does a specific e-invoice ruleset release have?
  phrasing_ops: 2
  slug: ironfang-finance-v2-rulesets-api
- baseURL: https://api.ironfang.com/finance
  baseurl_source: declared
  description: Validate one invoice, XML or PDF.
  name: Ironfang Finance E-Invoicing V2 Validation API
  phrasing_intents:
  - id: validateEInvoiceV2
    intent: Validate an e-invoice against its ruleset
    question: How do I check whether an e-invoice matches its family's rules?
  phrasing_ops: 1
  slug: ironfang-finance-v2-validation-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: Outbound connectors that forward a run's callbacks to fixed local routes.
  name: Ironfang Rig Connectors API
  phrasing_intents:
  - id: listConnectors
    intent: List a run's connectors
    question: Which connectors did my run mint, and are they online?
  - id: createConnector
    intent: Mint a connector and its bootstrap token
    question: How do I get a bootstrap token for a new connector on my run?
  phrasing_ops: 2
  slug: ironfang-rig-connectors-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: The run timeline.
  name: Ironfang Rig Events API
  phrasing_intents:
  - id: replayCallback
    intent: Replay a callback to test retry handling
    question: How do I replay a callback a run received to test my app's retry logic?
  - id: exportEvidence
    intent: Export a run's evidence bundle
    question: Where do I get every message and request body a run recorded?
  - id: listEvents
    intent: Read a run's timeline events
    question: What happened in a run's timeline after a given sequence number?
  - id: waitForEvent
    intent: Wait for an event to match a condition
    question: How do I wait until a callback arrives on a resource?
  - id: getEvent
    intent: Get one event from a run's timeline
    question: What did a specific event in a run record?
  - id: getEventPayload
    intent: Download a callback's payload bytes
    question: How do I download the raw bytes a callback carried?
  phrasing_ops: 6
  slug: ironfang-rig-events-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: Bundles, receipts and the keys they are signed with.
  name: Ironfang Rig Evidence API
  phrasing_intents:
  - id: createRunReceipt
    intent: Get a signed receipt for a run
    question: How do I get a signed statement of what my test run was and how it ended?
  - id: listEvidenceKeys
    intent: List the keys evidence is signed with
    question: Which public keys are used to sign bundles and receipts?
  phrasing_ops: 2
  slug: ironfang-rig-evidence-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: Deterministic interference armed on a run's resources.
  name: Ironfang Rig Faults API
  phrasing_intents:
  - id: listFaults
    intent: List a run's armed faults
    question: Which faults were armed on my test run, and how often has each fired?
  - id: addFault
    intent: Arm a deterministic fault on a run
    question: How do I make a callback fail on a test run?
  - id: removeFault
    intent: Disarm a fault on a run
    question: How do I disarm a fault I armed on a test run?
  phrasing_ops: 3
  slug: ironfang-rig-faults-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: Persistent containers for one application or product.
  name: Ironfang Rig Projects API
  phrasing_intents:
  - id: listProjects
    intent: List test rig projects
    question: Which test projects has my organisation created?
  - id: createProject
    intent: Create a test rig project
    question: How do I create a new test project for a run?
  - id: getProject
    intent: Get a test rig project
    question: What are the details of one test project?
  phrasing_ops: 3
  slug: ironfang-rig-projects-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: The external identities a run receives.
  name: Ironfang Rig Resources API
  phrasing_intents:
  - id: listResources
    intent: List a run's allocated resources
    question: Which callback URLs and mock endpoints did my test run get?
  - id: createResource
    intent: Allocate a resource on a run
    question: How do I add a temporary inbox or callback URL to a test run?
  - id: setMockRules
    intent: Replace a mock's rules
    question: How do I change what a mock HTTP endpoint replies with during a run?
  phrasing_ops: 3
  slug: ironfang-rig-resources-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: Disposable executions of a suite version.
  name: Ironfang Rig Runs API
  phrasing_intents:
  - id: createRun
    intent: Start a disposable test run
    question: How do I start a fresh test run with its own inbox and callback URL?
  - id: listRuns
    intent: List test runs
    question: Which test runs has my organisation started?
  - id: getRun
    intent: Get a test run
    question: What state is a particular test run in?
  - id: finishRun
    intent: Mark a test run as finished
    question: How do I report a test run as passing or failing?
  - id: cancelRun
    intent: Cancel a test run
    question: How do I cancel a test run that is still active?
  - id: holdRun
    intent: Hold a test run from retention
    question: How do I keep a test run's events and payloads around until a date?
  - id: releaseRun
    intent: Lift a retention hold on a run
    question: How do I release a test run from its retention hold?
  phrasing_ops: 7
  slug: ironfang-rig-runs-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: Persistent, versioned test definitions.
  name: Ironfang Rig Suites API
  phrasing_intents:
  - id: listSuites
    intent: List test rig suites
    question: Which test rig suites does my organisation have?
  - id: createSuite
    intent: Create a test rig suite
    question: How do I create a new test rig suite from a definition?
  - id: getSuite
    intent: Get a test rig suite
    question: What is the current version of a test rig suite?
  - id: reviseSuite
    intent: Revise a test rig suite
    question: How do I change a suite's definition and get a new version?
  - id: listSuiteVersions
    intent: List a suite's versions
    question: What versions exist for a test rig suite?
  phrasing_ops: 5
  slug: ironfang-rig-suites-api
- baseURL: https://api.ironfang.com/rig
  baseurl_source: declared
  description: What the organisation has used, and the deployment's fixed facts.
  name: Ironfang Rig Usage API
  phrasing_intents:
  - id: getUsage
    intent: Count runs, events and interactions
    question: How many runs has my organisation started this month?
  - id: getProductHome
    intent: Show setup facts and recent activity
    question: When did my first run start and finish?
  - id: getEnvironment
    intent: Get the hosts and bounds for builds
    question: What inbox domain and callback URLs does the deployment use?
  phrasing_ops: 3
  slug: ironfang-rig-usage-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: What this deployment can do and the limits it applies.
  name: Ironfang Analytics Capabilities API
  phrasing_intents:
  - id: getCapabilities
    intent: List analytics capabilities and limits
    question: Which analytics features are enabled on my deployment?
  phrasing_ops: 1
  slug: ironfang-analytics-capabilities-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: Totals of where visitors click, how far they scroll, how long each part of a page is on screen and where the pointer goes, across the recorded visits to one page. Computed from recordings, so they kee
  name: Ironfang Analytics Heatmaps API
  phrasing_intents:
  - id: listHeatmapPages
    intent: List pages with recorded visits
    question: Which pages on my site recorded visits in a period?
  - id: listLayoutChanges
    intent: List days a page's layout changed
    question: When did a page's layout change compared with the previous visit?
  - id: getHeatmap
    intent: Get a page's heatmap for a period
    question: How much attention did a page get, and where did people click?
  - id: compareHeatmaps
    intent: Compare a page's heatmap across two periods
    question: How did attention and clicks on a page change between two periods?
  phrasing_ops: 4
  slug: ironfang-analytics-heatmaps-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: The public collection key a site's install snippet carries.
  name: Ironfang Analytics Keys API
  phrasing_intents:
  - id: rotateSiteKey
    intent: Rotate a site's public collection key
    question: How do I rotate the public key a site's snippet uses to record?
  phrasing_ops: 1
  slug: ironfang-analytics-keys-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: The origins a site's recorder may send from and their DNS verification.
  name: Ironfang Analytics Origins API
  phrasing_intents:
  - id: addOrigin
    intent: Add a site origin for recording
    question: How do I let the recorder send data from a new origin on my site?
  - id: removeOrigin
    intent: Remove a site origin
    question: How do I stop the recorder sending data from an origin?
  - id: verifyOrigin
    intent: Check an origin's DNS TXT record
    question: How do I confirm the DNS TXT record for an origin?
  phrasing_ops: 3
  slug: ironfang-analytics-origins-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: 'Recordings of one tab within a session: search, what the visitor''s browser reported, the batches to play them back from, live viewing and deletion. Every recording keeps the visitor''s IP address and f'
  name: Ironfang Analytics Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: Search recordings
    question: Which recordings did a visitor from a given country make?
  - id: getRecording
    intent: Get a recording
    question: What happened in a specific recording?
  - id: deleteRecording
    intent: Delete a recording
    question: How do I delete a recording?
  - id: getPlayback
    intent: List a recording's playable batches
    question: Which batches of a recording can I play?
  - id: watchRecording
    intent: Watch a recording live
    question: How do I watch a recording live?
  - id: getChunk
    intent: Get one batch of events
    question: How do I get the raw events of a recording batch?
  phrasing_ops: 6
  slug: ironfang-analytics-recordings-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: 'One browser''s visit to one site: every tab, from the first page until thirty minutes pass without the visitor doing anything, or twelve hours from its start. A session holds its pages, its events and '
  name: Ironfang Analytics Sessions API
  phrasing_intents:
  - id: listSessions
    intent: Search sessions
    question: Which sessions did a visitor from a given country have?
  - id: getSession
    intent: Get a session's journey and recordings
    question: What pages did a visitor see and how long did they stay on each?
  - id: deleteSession
    intent: Delete a session and its recordings
    question: How do I erase a session's recordings and all its details?
  - id: getSessionEvents
    intent: Get a session's timeline of events
    question: What pages, events and recordings happened in a session, in browser time?
  - id: getSessionHeatmap
    intent: Get a session's heatmap for a page
    question: Where did a visitor scroll and click on a page from their session?
  phrasing_ops: 5
  slug: ironfang-analytics-sessions-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: Instrumented websites and their capture configuration.
  name: Ironfang Analytics Sites API
  phrasing_intents:
  - id: listSites
    intent: List sites
    question: Which sites does my organisation have set up for analytics?
  - id: createSite
    intent: Create a site
    question: How do I set up a new site for analytics?
  - id: getSite
    intent: Get a site's configuration and keys
    question: What configuration and public keys does a site currently use?
  - id: updateSite
    intent: Change a site's configuration
    question: How do I change a site's timezone or retention period?
  - id: listConfigVersions
    intent: List a site's configuration history
    question: What configuration versions has a site had?
  - id: getInstallation
    intent: Get a site's installation status
    question: What do I need to install analytics on a site?
  phrasing_ops: 6
  slug: ironfang-analytics-sites-api
- baseURL: https://api.ironfang.com/analytics
  baseurl_source: declared
  description: This month's recordings as the organisation's billing account counts them, and whether new recordings are being admitted.
  name: Ironfang Analytics Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get this month's recording usage
    question: How many recordings has my organisation used this month?
  phrasing_ops: 1
  slug: ironfang-analytics-usage-api
- baseURL: https://api.ironfang.com/security
  baseurl_source: declared
  description: What happened in the organisation's Security account.
  name: Ironfang Security Activity API
  phrasing_intents:
  - id: listActivity
    intent: List security activity events
    question: What security activity has Ironfang recorded recently?
  phrasing_ops: 1
  slug: ironfang-security-activity-api
- baseURL: https://api.ironfang.com/security
  baseurl_source: declared
  description: Domains the organisation has added, their ownership verification and authorisation.
  name: Ironfang Security Domains API
  phrasing_intents:
  - id: listDomains
    intent: List domains I own
    question: Which domains have I added to Ironfang?
  - id: addDomain
    intent: Add a domain and verify it
    question: How do I add a new domain and get its DNS TXT verification challenge?
  - id: getDomain
    intent: Get a domain's details
    question: What is the current state of a domain I added?
  - id: removeDomain
    intent: Remove a domain
    question: How do I stop checks of a domain I no longer own?
  - id: checkVerification
    intent: Check a domain's TXT record now
    question: Can I check the TXT record for a domain's verification right away?
  - id: renewVerification
    intent: Issue a new verification token
    question: How do I get a new TXT token after the old one expired?
  - id: authoriseDomain
    intent: Confirm authorisation to assess a domain
    question: How do I confirm I agree to the scan policy for a verified domain?
  - id: listDiscoveries
    intent: List names found for a domain
    question: Which names were discovered for a domain in certificate transparency logs?
  phrasing_ops: 8
  slug: ironfang-security-domains-api
- baseURL: https://api.ironfang.com/security
  baseurl_source: declared
  description: Normalised findings, their evidence, status and rechecks.
  name: Ironfang Security Findings API
  phrasing_intents:
  - id: listFindings
    intent: List security findings
    question: What security findings does Ironfang have across the organisation?
  - id: getFinding
    intent: Get a security finding
    question: What does a particular finding say about a vulnerability?
  - id: updateFinding
    intent: Change a finding's status
    question: How do I acknowledge a finding or mark it as a false positive?
  - id: recheckFinding
    intent: Recheck a finding
    question: Did the vulnerability I fixed still show up in the scan?
  phrasing_ops: 4
  slug: ironfang-security-findings-api
- baseURL: https://api.ironfang.com/security
  baseurl_source: declared
  description: External Security Check runs and their results.
  name: Ironfang Security Scans API
  phrasing_intents:
  - id: startScan
    intent: Run an external security check on a domain
    question: How do I kick off a full external security scan of a verified domain?
  - id: listScans
    intent: List security scan history
    question: What security scans has my organisation run?
  - id: getScan
    intent: Get a security scan and its results
    question: What did a specific security scan find?
  - id: cancelScan
    intent: Cancel a queued or running scan
    question: Can I stop a security scan that is still queued or running?
  phrasing_ops: 4
  slug: ironfang-security-scans-api
- baseURL: https://api.ironfang.com/security
  baseurl_source: declared
  description: Whether Security is available, and the limits that apply.
  name: Ironfang Security Service API
  phrasing_intents:
  - id: getStatus
    intent: Check the security service status and limits
    question: Is the External Security Check enabled, paused or switched off?
  - id: getOverview
    intent: Get the security overview
    question: Which domains are in scope for the security check?
  - id: getScanPolicy
    intent: Read the current scan policy
    question: What does the External Security Check include and exclude?
  phrasing_ops: 3
  slug: ironfang-security-service-api
artifact_total: 90
asyncapis:
- description: ''
  name: Ironfang Webhooks
  slug: ironfang-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://ironfang.com/articles
- group: company
  title: ''
  type: BlogRSS
  url: https://ironfang.com/articles/feed.xml
- group: other
  href: https://artifacts.apis.io/ironfang/capabilities/ironfang-capability-edges.yml
  title: Ironfang Business Capability Map
  type: CapabilityMap
  url: capabilities/ironfang-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ironfang/agentic-access/ironfang-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ironfang-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ironfang/rules/ironfang-rules.yml
  title: ''
  type: Spectral
  url: rules/ironfang-rules.yml
- group: design
  href: https://artifacts.apis.io/ironfang/json-ld/ironfang-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ironfang-context.jsonld
- group: design
  href: https://artifacts.apis.io/ironfang/vocabulary/ironfang-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ironfang-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/ironfang/lifecycle/ironfang-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ironfang-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/ironfang/hosts/ironfang-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ironfang-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironfang/vendors/ironfang-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ironfang-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://ironfang.com/audit/webhooks
- group: docs
  title: ''
  type: Documentation
  url: https://ironfang.com/render/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://ironfang.com/changelog
- group: other
  href: https://artifacts.apis.io/ironfang/overlays/ironfang-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ironfang-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ironfang/mcp/ironfang-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ironfang-mcp.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.ironfang.com/mcp
- group: company
  title: ''
  type: Website
  url: https://www.ironfang.com/
- group: auth
  href: https://artifacts.apis.io/ironfang/security/ironfang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironfang-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ironfang/authentication/ironfang-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ironfang-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ironfang/scopes/ironfang-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ironfang-scopes.yml
- group: design
  href: https://artifacts.apis.io/ironfang/conventions/ironfang-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ironfang-conventions.yml
- group: design
  href: https://artifacts.apis.io/ironfang/conventions/ironfang-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ironfang-conventions.yml
- group: build
  href: https://artifacts.apis.io/ironfang/packages/ironfang-packages.yml
  title: ''
  type: Packages
  url: packages/ironfang-packages.yml
- group: build
  href: https://artifacts.apis.io/ironfang/packages/ironfang-packages.yml
  title: ''
  type: SDKs
  url: packages/ironfang-packages.yml
- group: build
  href: https://artifacts.apis.io/ironfang/cli/ironfang-cli.yml
  title: ''
  type: CLI
  url: cli/ironfang-cli.yml
- group: agent
  href: https://artifacts.apis.io/ironfang/well-known/ironfang-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ironfang-well-known.yml
- group: design
  href: https://artifacts.apis.io/ironfang/conformance/ironfang-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ironfang-conformance.yml
- group: design
  href: https://artifacts.apis.io/ironfang/lifecycle/ironfang-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ironfang-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ironfang.com
- group: start
  href: https://artifacts.apis.io/ironfang/sandbox/ironfang-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ironfang-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ironfang/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ironfang/plans/ironfang-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironfang-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ironfang/rate-limits/ironfang-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ironfang-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ironfang.com/render
- group: start
  title: ''
  type: GettingStarted
  url: https://ironfang.com/render/guides
- group: operate
  title: ''
  type: Support
  url: https://ironfang.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ironfang-ltd
- group: commercial
  title: ''
  type: Pricing
  url: https://ironfang.com/render
- group: start
  title: ''
  type: SignUp
  url: https://id.ironfang.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ironfang.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ironfang.com/legal/privacy
- group: other
  href: https://artifacts.apis.io/ironfang/privacy/ironfang-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ironfang-privacy-policy.yml
created: '2026-09-02'
description: Ironfang Render is the rendering API from Ironfang Ltd, a UK software company that builds and operates self-service developer APIs. It turns a URL or a block of raw HTML into screenshots, PDFs, templated images, QR codes, captioned video clips and scrolling site previews over plain HTTPS and JSON, with no browser fleet for the customer to run. The v1 REST API is described by a published OpenAPI 3.1 contract covering 33 operations across synchronous rendering, reusable HTML templates, signed render URLs, durable asynchronous jobs, batches of up to 100, and webhook or S3-compatible delivery destinations. A remote MCP server at mcp.ironfang.com exposes the same core to AI assistants over OAuth 2.1 with a per-connection credit budget, and an llms.txt, a TypeScript and Python SDK, a CLI and an n8n node round out the surface. Plans are hard-capped rather than metered into overage, cache hits are free, and failed renders are refunded. Ironfang's own apis.json lists five more product
  APIs on the same account, portal and key format, each with its own published OpenAPI 3.1 contract under api.ironfang.com, for Audit (website evidence), Finance (e-invoice validation and generation, v1 and v2), Rig (disposable integration test environments), Analytics (session replay) and Security (external security checks).
finops:
- has_sources: true
  method: derived
  name: Ironfang Finops
  primary_unit: 1,000 output seconds
  service_category: ''
  slug: ironfang-finops
  template: false
image: https://ironfang.com/logo-wolf-white.svg
json_schemas:
- name: ClipRequest
  property_count: 8
  slug: ironfang-clip-request
- name: JobDelivery
  property_count: 3
  slug: ironfang-job-delivery
- name: PdfRequest
  property_count: 21
  slug: ironfang-pdf-request
- name: QrRequest
  property_count: 13
  slug: ironfang-qr-request
- name: RenderTemplateRequest
  property_count: 14
  slug: ironfang-render-template-request
- name: ScreenshotRequest
  property_count: 26
  slug: ironfang-screenshot-request
- name: SignRequest
  property_count: 8
  slug: ironfang-sign-request
- name: SignedUrl
  property_count: 2
  slug: ironfang-signed-url
- name: SitePreviewRequest
  property_count: 19
  slug: ironfang-site-preview-request
- name: TemplateInput
  property_count: 4
  slug: ironfang-template-input
- name: Template
  property_count: 7
  slug: ironfang-template
- name: Usage
  property_count: 9
  slug: ironfang-usage
jsonld:
- class_count: 13
  name: Ironfang Context
  property_count: 67
  slug: ironfang-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ironfang.uk over HTTP requiring OAuth; 18 tools listed.
  name: Ironfang MCP Server
  slug: ironfang
- description: ''
  name: Ironfang MCP Server
  slug: mcp
modified: '2026-10-06'
name: Ironfang
nav: Providers
network: true
overview: 'Ironfang publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Account API, Batches API, Destinations API, and 59 more. Tagged areas include Developer Tools, Screenshots, website screenshot, HTML to PDF, and PDF API.


  The Ironfang catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ironfang''s developer surface includes engineering blog, documentation, changelog, authentication, CLI, sandbox, getting-started guide, and 35 more developer resources.'
plans:
- name: Ironfang Plans Pricing
  plan_count: 7
  slug: ironfang-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Ironfang Rate Limits
  slug: ironfang-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Ironfang API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 2
  slug: ironfang-rules
scopes:
- name: Ironfang Scopes
  scope_count: 10
  slug: ironfang-scopes
  summary_line: 10 scopes
score:
  band: exemplar
  composite: 77.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.07
  coverage:
    artifact_dirs: 40
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 83.1
    developer_ergonomics: 85.5
    discoverability: 86.7
    operational_transparency: 76.2
  previous_composite: 77.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.9
      total: 62
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ironfang/ironfang-2026-10-11T105859.png
security:
- kind: authentication
  name: Ironfang Authentication
  slug: ironfang-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Ironfang Domain Security
  slug: ironfang-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: ironfang-clean-authenticated-capture
  slug: ironfang-clean-authenticated-capture
  url: https://artifacts.apis.io/ironfang/skills/ironfang-clean-authenticated-capture.md
- name: ironfang-durable-render-jobs
  slug: ironfang-durable-render-jobs
  url: https://artifacts.apis.io/ironfang/skills/ironfang-durable-render-jobs.md
- name: ironfang-og-image-pipeline
  slug: ironfang-og-image-pipeline
  url: https://artifacts.apis.io/ironfang/skills/ironfang-og-image-pipeline.md
- name: ironfang-signed-webhook-delivery
  slug: ironfang-signed-webhook-delivery
  url: https://artifacts.apis.io/ironfang/skills/ironfang-signed-webhook-delivery.md
slug: ironfang
tags:
- Developer Tools
- Screenshots
- website screenshot
- HTML to PDF
- PDF API
- Image API
- OG Image API
- QR Code API
- Website-to-Video
- Rendering Infrastructure
- MCP
- UK-hosted
website: https://www.ironfang.com/
---
