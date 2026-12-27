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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 251
  human_in_the_loop: 11
  name: Hostinger Agentic Access
  operation_count: 423
  slug: hostinger-agentic-access
  summary_line: 423 operations · 251 acting · 11 human-in-the-loop
api_count: 1
apis:
- description: Hostinger provides a RESTful API for managing hosting services, domains, email, and other resources as documented in their API reference.
  name: Hostinger API
  slug: hostinger-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Cache'
  name: 'Hostinger Agency Hosting: Cache API'
  phrasing_intents:
  - id: agency-hosting_clearWebsiteCacheV1
    intent: Clear all cache for an Agency Plan website
    question: How do I clear the cache for every domain on an Agency Plan website?
  phrasing_ops: 1
  slug: hostinger-agency-hosting-cache-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Cron Jobs'
  name: 'Hostinger Agency Hosting: Cron Jobs API'
  phrasing_intents:
  - id: agency-hosting_listWebsiteCronJobsV1
    intent: List a website's cron jobs
    question: What cron jobs are scheduled on an Agency Plan website?
  - id: agency-hosting_createWebsiteCronJobV1
    intent: Schedule a cron job on a website
    question: How do I run a script on a schedule for an Agency Plan website?
  - id: agency-hosting_deleteWebsiteCronJobV1
    intent: Delete a website cron job
    question: How do I remove a cron job from an Agency Plan website?
  phrasing_ops: 3
  slug: hostinger-agency-hosting-cron-jobs-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Databases'
  name: 'Hostinger Agency Hosting: Databases API'
  phrasing_intents:
  - id: agency-hosting_listWebsiteDatabasesV1
    intent: List MySQL databases on a website
    question: Which MySQL databases exist for one of my Agency Plan websites?
  - id: agency-hosting_createWebsiteDatabaseV1
    intent: Create a MySQL database for a website
    question: How do I create a MySQL database for an Agency Plan website?
  - id: agency-hosting_deleteWebsiteDatabaseV1
    intent: Delete a MySQL database from a website
    question: How do I permanently remove a MySQL database from an Agency Plan website?
  - id: agency-hosting_createWebsiteDatabaseUserV1
    intent: Add a user to an existing website database
    question: How do I grant a new user access to an existing MySQL database on a website?
  - id: agency-hosting_deleteWebsiteDatabaseUserV1
    intent: Revoke a website database user
    question: How do I revoke a user's access to a MySQL database on a website?
  phrasing_ops: 5
  slug: hostinger-agency-hosting-databases-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Datacenters'
  name: 'Hostinger Agency Hosting: Datacenters API'
  phrasing_intents:
  - id: agency-hosting_listAvailableDatacentersV1
    intent: List datacenters available for a hosting order
    question: Which datacenters can I provision a new website in for my Agency Plan order?
  phrasing_ops: 1
  slug: hostinger-agency-hosting-datacenters-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Domains'
  name: 'Hostinger Agency Hosting: Domains API'
  phrasing_intents:
  - id: agency-hosting_changeWebsiteDomainV1
    intent: Change a website's primary domain
    question: How do I point an Agency Plan website at a new primary domain?
  - id: agency-hosting_linkDomainToWebsiteV1
    intent: Link a domain to an Agency Plan website
    question: How do I get a domain to serve traffic for an Agency Plan website?
  - id: agency-hosting_listDomainsV1
    intent: List domains on Agency Plan websites
    question: Which domains are linked to my Agency Plan websites?
  - id: agency-hosting_unlinkDomainFromWebsiteV1
    intent: Unlink a domain from an Agency Plan website
    question: How do I stop a website from serving traffic on a domain?
  phrasing_ops: 4
  slug: hostinger-agency-hosting-domains-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Files'
  name: 'Hostinger Agency Hosting: Files API'
  phrasing_intents:
  - id: agency-hosting_generateUploadURLV1
    intent: Get a TUS upload URL for a website
    question: How do I upload files to an Agency Plan website's file storage?
  - id: agency-hosting_importWebsiteFromArchiveV1
    intent: Import a website from an uploaded archive
    question: How do I restore an Agency Plan website from an archive I already uploaded?
  phrasing_ops: 2
  slug: hostinger-agency-hosting-files-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Metrics'
  name: 'Hostinger Agency Hosting: Metrics API'
  phrasing_intents:
  - id: agency-hosting_listAgencyPlanOrderDiskUsageMetricsV1
    intent: Get disk and inode usage for an Agency Plan order
    question: How much disk space and how many inodes are used by an Agency Plan order?
  - id: agency-hosting_listOrderResourceUsageMetricsV1
    intent: Get CPU, memory and process usage for an Agency Plan order
    question: What is the CPU, memory and process usage for an Agency Plan order?
  phrasing_ops: 2
  slug: hostinger-agency-hosting-metrics-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Orders'
  name: 'Hostinger Agency Hosting: Orders API'
  phrasing_intents:
  - id: agency-hosting_listOrdersV1
    intent: List Agency Plan hosting orders
    question: Which Agency Plan hosting orders have I placed?
  phrasing_ops: 1
  slug: hostinger-agency-hosting-orders-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: PHP'
  name: 'Hostinger Agency Hosting: PHP API'
  phrasing_intents:
  - id: agency-hosting_listPHPExtensionsForAWebsiteV1
    intent: List PHP extensions enabled on a website
    question: Which PHP extensions are enabled on my Agency Plan website?
  - id: agency-hosting_replaceWebsitePHPExtensionsV1
    intent: Replace the PHP extensions on a website
    question: How do I turn off PHP extensions I don't use on a website?
  - id: agency-hosting_listPHPOptionsForAWebsiteV1
    intent: List configurable PHP options for a website
    question: What php.ini settings can I change on my website?
  - id: agency-hosting_replaceWebsitePHPOptionsV1
    intent: Replace the PHP options on a website
    question: How do I reset a website's PHP options to their defaults?
  - id: agency-hosting_listAvailablePHPVersionsForAnOrderV1
    intent: List PHP versions available for new websites
    question: Which PHP versions can I pick when creating a website under an order?
  - id: agency-hosting_listAvailablePHPVersionsForAWebsiteV1
    intent: List PHP versions a website can switch to
    question: What PHP versions can I switch my website to?
  - id: agency-hosting_updateWebsitePHPVersionV1
    intent: Switch a website to a different PHP version
    question: How do I upgrade my website to a newer PHP version?
  phrasing_ops: 7
  slug: hostinger-agency-hosting-php-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: SSL'
  name: 'Hostinger Agency Hosting: SSL API'
  phrasing_intents:
  - id: agency-hosting_reinstallWebsiteSSLV1
    intent: Replace a website's Let's Encrypt certificate
    question: How do I force a Let's Encrypt certificate to be replaced on a domain?
  - id: agency-hosting_installWebsiteSSLV1
    intent: Start a Let's Encrypt setup for a domain
    question: How do I get a free Let's Encrypt certificate for a domain?
  - id: agency-hosting_getWebsiteSSLStatusV1
    intent: Check a domain's SSL certificate status
    question: Is the Let's Encrypt certificate on my domain still valid?
  - id: agency-hosting_uninstallWebsiteSSLV1
    intent: Remove a website's Let's Encrypt certificate
    question: How do I remove the Let's Encrypt certificate from a domain?
  phrasing_ops: 4
  slug: hostinger-agency-hosting-ssl-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Website Setups'
  name: 'Hostinger Agency Hosting: Website Setups API'
  phrasing_intents:
  - id: agency-hosting_createANewWebsiteV1
    intent: Provision a new website on an Agency Plan order
    question: How do I provision a new website on my Agency Plan hosting order?
  - id: agency-hosting_getWebsiteSetupStatusV1
    intent: Check an Agency Plan website setup
    question: Has my Agency Plan website setup finished?
  phrasing_ops: 2
  slug: hostinger-agency-hosting-website-setups-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: Websites'
  name: 'Hostinger Agency Hosting: Websites API'
  phrasing_intents:
  - id: agency-hosting_buildWebsiteNodeJSAssetsV1
    intent: Build and deploy a Node.js site from an archive
    question: How do I deploy a Node.js application to an Agency Plan website from an uploaded archive?
  - id: agency-hosting_getWebsiteDetailsV1
    intent: Get details of an Agency Plan website
    question: What hosting plan and resource quotas does an Agency Plan website have?
  - id: agency-hosting_deleteWebsiteV1
    intent: Delete an Agency Plan website
    question: How do I permanently delete an Agency Plan website?
  - id: agency-hosting_listAgencyPlanWebsitesV1
    intent: List Agency Plan websites
    question: Which Agency Plan websites do I have access to?
  - id: agency-hosting_listWebsiteProcessesV1
    intent: List a website's active and recent processes
    question: What SSL setup, backup or cloning processes are running on a website?
  phrasing_ops: 5
  slug: hostinger-agency-hosting-websites-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Agency Hosting: WordPress'
  name: 'Hostinger Agency Hosting: WordPress API'
  phrasing_intents:
  - id: agency-hosting_changeWordPressVersionV1
    intent: Change a website's WordPress version
    question: How do I upgrade a client's WordPress core version?
  - id: agency-hosting_getWordPressSettingsV1
    intent: Get a website's WordPress settings
    question: Which WordPress version is installed on a website?
  - id: agency-hosting_listAvailableWordPressVersionsV1
    intent: List WordPress versions available for a site
    question: What WordPress versions can I install on a website?
  phrasing_ops: 3
  slug: hostinger-agency-hosting-wordpress-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: List the checks the agent readiness scanner runs, with the category and weight of each, so scan results can be shown with human-readable check names.
  name: 'Hostinger Agent Readiness: Checks API'
  phrasing_intents:
  - id: agent-readiness_listChecksV1
    intent: List agent readiness checks
    question: What checks does an agent readiness scan run?
  phrasing_ops: 1
  slug: hostinger-agent-readiness-checks-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Scan any public website for how ready it is for AI agents to discover, read and act on. A scan scores crawl permission, findability, readability, structured data, commercial legibility, agent-native c
  name: 'Hostinger Agent Readiness: Scans API'
  phrasing_intents:
  - id: agent-readiness_runAgentReadinessScanV1
    intent: Start an AI agent readiness scan
    question: How do I check how ready a website is for AI agents to read and act on it?
  - id: agent-readiness_getAgentReadinessScanV1
    intent: Get an agent readiness scan result
    question: What is the AI agent readiness score for a website?
  phrasing_ops: 2
  slug: hostinger-agent-readiness-scans-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Access a comprehensive catalog of service plans and subscription options, complete with detailed pricing and features.
  name: 'Hostinger Billing: Catalog API'
  phrasing_intents:
  - id: billing_getCatalogItemListV1
    intent: List services and pricing available to order
    question: What web hosting and domain services can I order right now?
  phrasing_ops: 1
  slug: hostinger-billing-catalog-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Initiate and track new service orders seamlessly. This category streamlines the process of purchasing Hostinger services, enabling efficient management of order details.
  name: 'Hostinger Billing: Orders API'
  phrasing_intents:
  - id: billing_createPurchaseOrderV1
    intent: Place an order for Hostinger products
    question: How do I buy a domain, hosting or email package through the API?
  phrasing_ops: 1
  slug: hostinger-billing-orders-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Review and manage the payment methods linked to your Hostinger account. Enjoy a secure and convenient overview for handling billing and transactions.
  name: 'Hostinger Billing: Payment methods API'
  phrasing_intents:
  - id: billing_setDefaultPaymentMethodV1
    intent: Set the default payment method
    question: How do I make a payment method the default for my account?
  - id: billing_deletePaymentMethodV1
    intent: Remove a saved payment method
    question: How do I remove a card I no longer use from my account?
  - id: billing_getPaymentMethodListV1
    intent: List payment methods on my account
    question: Which payment methods are saved on my account?
  phrasing_ops: 3
  slug: hostinger-billing-payment-methods-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage your account's subscriptions by retrieving lists of active and expired plans along with details such as activation and expiration dates.
  name: 'Hostinger Billing: Subscriptions API'
  phrasing_intents:
  - id: billing_getSubscriptionListV1
    intent: List my subscriptions
    question: Which services am I currently subscribed to?
  - id: billing_disableAutoRenewalV1
    intent: Turn off a subscription's auto-renewal
    question: How do I stop a subscription from renewing automatically?
  - id: billing_enableAutoRenewalV1
    intent: Turn on a subscription's auto-renewal
    question: Can I re-enable auto-renewal for a subscription?
  - id: billing_renewSubscriptionV1
    intent: Renew a subscription
    question: How do I renew a subscription that is about to expire?
  phrasing_ops: 4
  slug: hostinger-billing-subscriptions-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Manage DNS snapshots for your domains. This category includes endpoints for viewing and restoring snapshots of your domain DNS zone. Snapshot is a point-in-time copy of your DNS zone, allowing you to '
  name: 'Hostinger DNS: Snapshot API'
  phrasing_intents:
  - id: DNS_getDNSSnapshotV1
    intent: Get a DNS zone snapshot
    question: What did my DNS zone look like in a past snapshot?
  - id: DNS_getDNSSnapshotListV1
    intent: List DNS snapshots for a domain
    question: Which DNS snapshots exist for my domain?
  - id: DNS_restoreDNSSnapshotV1
    intent: Restore a DNS zone to a snapshot
    question: How do I revert my DNS zone to an earlier snapshot?
  phrasing_ops: 3
  slug: hostinger-dns-snapshot-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Manage DNS zones and records for your domains. This category includes endpoints for retrieving, updating, deleting DNS zone and it''s associated records. The DNS zone will be created once you purchase '
  name: 'Hostinger DNS: Zone API'
  phrasing_intents:
  - id: DNS_getDNSRecordsV1
    intent: View a domain's DNS records
    question: What A, MX and CNAME records does my domain currently have?
  - id: DNS_updateDNSRecordsV1
    intent: Update a domain's DNS records
    question: How do I change my domain's A records?
  - id: DNS_deleteDNSRecordsV1
    intent: Delete DNS records from a domain
    question: How do I remove a single MX record from my domain?
  - id: DNS_resetDNSRecordsV1
    intent: Reset a domain's DNS to defaults
    question: How do I restore my domain's DNS to the original configuration?
  - id: DNS_validateDNSRecordsV1
    intent: Validate DNS records before applying
    question: Can I check DNS records for errors before saving them?
  phrasing_ops: 5
  slug: hostinger-dns-zone-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage domain verifications. This category includes endpoints for retrieving active domain verifications, including verification status, records, and attempt dates. Domain verification allows you to p
  name: 'Hostinger Domain Access Verifier: Verifications API'
  phrasing_intents:
  - id: v2_getDomainVerificationsDIRECT
    intent: Get pending and completed domain verifications
    question: Which of my domains are still pending verification?
  phrasing_ops: 1
  slug: hostinger-domain-access-verifier-verifications-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Check the availability of domain names across multiple TLDs. This category allows you to verify if a specific domain name is available for registration, and to get AI generated name suggestions when t
  name: 'Hostinger Domains: Availability API'
  phrasing_intents:
  - id: domains_suggestDomainNamesFromADescriptionV1
    intent: Suggest AI domain names from a project description
    question: Can AI suggest a short, memorable domain name from a project description?
  - id: domains_suggestDomainNamesFromADomainV1
    intent: Suggest domains similar to one you have in mind
    question: What if my preferred domain name is taken, can I get similar alternatives?
  - id: domains_checkDomainAvailabilityV1
    intent: Check domain availability across TLDs
    question: Is a domain name still available across several TLDs?
  phrasing_ops: 3
  slug: hostinger-domains-availability-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Domain forwarding or redirect is an easy way to direct your website visitors to another site or page, making it simple to maintain your brand and keep your visitors engaged.
  name: 'Hostinger Domains: Forwarding API'
  phrasing_intents:
  - id: domains_getDomainForwardingV1
    intent: View a domain's forwarding settings
    question: Where is my domain currently forwarding to?
  - id: domains_updateDomainForwardingV1
    intent: Change a domain's forwarding settings
    question: How do I point a domain at a new URL?
  - id: domains_deleteDomainForwardingV1
    intent: Stop forwarding a domain
    question: How do I stop redirecting a domain?
  - id: domains_createDomainForwardingV1
    intent: Set up forwarding for a domain
    question: How do I make a domain redirect to another URL?
  phrasing_ops: 4
  slug: hostinger-domains-forwarding-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Move domains between Hostinger accounts. This category includes endpoints for initiating and cancelling moves of your own domains to another account, and for accepting or rejecting moves initiated tow
  name: 'Hostinger Domains: Move API'
  phrasing_intents:
  - id: domains_getIncomingDomainMoveV1
    intent: Check an incoming domain move
    question: Is a domain addressed to me still waiting to be accepted?
  - id: domains_acceptIncomingDomainMoveV1
    intent: Accept an incoming domain move
    question: How do I accept a domain move addressed to my account?
  - id: domains_rejectIncomingDomainMoveV1
    intent: Reject an incoming domain move
    question: Can I decline a domain move I don't want?
  - id: domains_getIncomingDomainMoveListV1
    intent: List incoming domain moves
    question: Which domains are other accounts moving to my account?
  - id: domains_getOutgoingDomainMoveV1
    intent: Check an outgoing domain move
    question: Has the domain I moved to another account actually changed hands?
  - id: domains_startOutgoingDomainMoveV1
    intent: Move a domain to another account
    question: How do I hand a domain over to another Hostinger user?
  - id: domains_cancelOutgoingDomainMoveV1
    intent: Cancel an outgoing domain move
    question: Can I withdraw a domain move before the other account accepts it?
  - id: domains_getOutgoingDomainMoveListV1
    intent: List outgoing domain moves
    question: Which domains have I started moving to other accounts?
  phrasing_ops: 8
  slug: hostinger-domains-move-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Retrieve and manage your domain portfolio. This category lets you list all domains linked to your account, including their creation and expiration details.
  name: 'Hostinger Domains: Portfolio API'
  phrasing_intents:
  - id: domains_getDomainAuthorizationCodeV1
    intent: Get a domain's EPP authorization code
    question: How do I get the authorization code needed to transfer a domain away from Hostinger?
  - id: domains_claimFreeDomainV1
    intent: Claim a free domain on my account
    question: How do I claim a free domain that's available on my account?
  - id: domains_enableDomainLockV1
    intent: Lock a domain against unauthorized transfers
    question: How do I prevent a domain from being transferred to another registrar without my permission?
  - id: domains_disableDomainLockV1
    intent: Unlock a domain for transfer
    question: How do I unlock a domain so I can transfer it to another registrar?
  - id: domains_getDomainDetailsV1
    intent: Get detailed information about a domain
    question: What is the current configuration and status of a specific domain?
  - id: domains_getDomainListV1
    intent: List all domains on my account
    question: Which domains are registered on my account?
  - id: domains_purchaseNewDomainV1
    intent: Purchase and register a new domain
    question: How do I buy and register a brand-new domain name?
  - id: domains_enablePrivacyProtectionV1
    intent: Hide my personal info in a domain's WHOIS
    question: How do I keep my personal contact details private in a domain's WHOIS record?
  phrasing_ops: 12
  slug: hostinger-domains-portfolio-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Domains: Transfer'
  name: 'Hostinger Domains: Transfer API'
  phrasing_intents:
  - id: domains_claimFreeDomainTransferV1
    intent: Claim a free domain transfer
    question: How do I start a free domain transfer without paying?
  - id: domains_getTransferV1
    intent: Check a domain transfer
    question: Has my domain transfer finished?
  - id: domains_getTransferListV1
    intent: List domain transfers
    question: Which domains are currently transferring?
  - id: domains_startDomainTransferV1
    intent: Transfer a domain from another registrar
    question: How do I bring a domain from another registrar to my account?
  phrasing_ops: 4
  slug: hostinger-domains-transfer-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage WHOIS contact profiles for your domains. This category includes endpoints for creating, updating, deleting, and retrieving WHOIS profiles. WHOIS profile stores registration data for domain name
  name: 'Hostinger Domains: WHOIS API'
  phrasing_intents:
  - id: domains_getPendingIRTPVerificationV1
    intent: Check a pending WHOIS change
    question: Is a WHOIS change on my domain still waiting on registrant confirmation?
  - id: domains_cancelPendingIRTPVerificationV1
    intent: Cancel a pending WHOIS change
    question: Can I back out of a WHOIS change that's stuck waiting on confirmation?
  - id: domains_changeWHOISProfileForDomainV1
    intent: Change a domain's WHOIS contact profile
    question: How do I move a registered domain onto different contact information?
  - id: domains_setWHOISProfileAsDefaultV1
    intent: Set a WHOIS profile as default for a TLD
    question: How do I pre-select a contact profile when registering new domains?
  - id: domains_unsetDefaultWHOISProfileV1
    intent: Remove a WHOIS profile as default
    question: How do I stop a WHOIS profile from being pre-selected for new domains?
  - id: domains_getWHOISProfileV1
    intent: Get a WHOIS contact profile
    question: What contact information is stored in a WHOIS profile?
  - id: domains_deleteWHOISProfileV1
    intent: Delete a WHOIS contact profile
    question: How do I remove an unused WHOIS profile?
  - id: domains_getWHOISProfileListV1
    intent: List WHOIS contact profiles
    question: Which contact profiles are available for domain registration?
  phrasing_ops: 10
  slug: hostinger-domains-whois-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Ecommerce: Discounts'
  name: 'Hostinger Ecommerce: Discounts API'
  phrasing_intents:
  - id: ecommerce_listDiscountsV1
    intent: List a store's discounts
    question: What discount codes are set up on my store?
  - id: ecommerce_createADiscountV1
    intent: Create a discount for a store
    question: How do I create a discount code for my store?
  phrasing_ops: 2
  slug: hostinger-ecommerce-discounts-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Ecommerce: Miscellaneous'
  name: 'Hostinger Ecommerce: Miscellaneous API'
  phrasing_intents:
  - id: ecommerce_getCustomStorefrontSetupInstructionsV1
    intent: Get custom storefront setup instructions
    question: How do I connect a custom sales channel to my store?
  phrasing_ops: 1
  slug: hostinger-ecommerce-miscellaneous-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Ecommerce: Orders'
  name: 'Hostinger Ecommerce: Orders API'
  phrasing_intents:
  - id: ecommerce_cancelAnOrderV1
    intent: Cancel an order
    question: How do I cancel a customer's order and email them?
  - id: ecommerce_fulfilAnOrderV1
    intent: Fulfil an order with tracking
    question: How do I ship an order and attach a tracking number?
  - id: ecommerce_listStoreOrdersV1
    intent: List a store's orders
    question: Which orders in my store are still pending fulfilment?
  - id: ecommerce_retrieveAnOrderV1
    intent: Get a full order with tracking
    question: What line items and tracking are on a fulfilled order?
  phrasing_ops: 4
  slug: hostinger-ecommerce-orders-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage payment methods for your online store. This category includes endpoints for enabling payment options such as manual (cash on delivery) payment at checkout.
  name: 'Hostinger Ecommerce: Payments API'
  phrasing_intents:
  - id: ecommerce_enableManualPaymentMethodV1
    intent: Enable a manual payment method
    question: How do I let my store accept payments by bank transfer or cash?
  - id: ecommerce_createAPaymentProviderConnectLinkV1
    intent: Create a payment gateway onboarding link
    question: How do I connect Stripe to my store?
  - id: ecommerce_listStorePaymentProvidersV1
    intent: List a store's payment providers
    question: Which payment gateways are connected to my store?
  phrasing_ops: 3
  slug: hostinger-ecommerce-payments-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Ecommerce: Product variants'
  name: 'Hostinger Ecommerce: Product variants API'
  phrasing_intents:
  - id: ecommerce_updateProductVariantsInBatchV1
    intent: Update product variants in bulk
    question: How do I update several product variants' prices and stock at once?
  - id: ecommerce_deleteAProductVariantV1
    intent: Delete a product variant
    question: How do I remove a variant from a product?
  - id: ecommerce_listProductVariantsV1
    intent: List a product's variants
    question: What sizes and colours are available for a product?
  - id: ecommerce_createAProductVariantV1
    intent: Add a variant to a product
    question: How do I add a new size or colour option to a product?
  phrasing_ops: 4
  slug: hostinger-ecommerce-product-variants-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage products in your online store. This category includes endpoints for creating physical and digital products with pricing and optional descriptions.
  name: 'Hostinger Ecommerce: Products API'
  phrasing_intents:
  - id: ecommerce_createAProductImageUploadURLV1
    intent: Get a URL to upload a product image
    question: How do I upload a product image to my store?
  - id: ecommerce_deleteAProductV1
    intent: Delete a product from a store
    question: How do I remove a product from my store?
  - id: ecommerce_updateAProductV1
    intent: Update a product's name, status or SEO
    question: How do I change a product's name or description?
  - id: ecommerce_createDigitalProductV1
    intent: Create a digital product
    question: How do I create a downloadable digital product?
  - id: ecommerce_listProductsV1
    intent: List a store's products
    question: What products are in my store?
  - id: ecommerce_createPhysicalProductV1
    intent: Create a physical product
    question: How do I create a physical product with a single variant?
  - id: ecommerce_uploadAndAttachAProductImageV1
    intent: Upload and attach an image to a product
    question: How do I attach an image to a product from a URL?
  phrasing_ops: 7
  slug: hostinger-ecommerce-products-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Ecommerce: Sales channels'
  name: 'Hostinger Ecommerce: Sales channels API'
  phrasing_intents:
  - id: ecommerce_listSalesChannelsV1
    intent: List a store's sales channels
    question: Which sales channels are active for my store?
  - id: ecommerce_createASalesChannelV1
    intent: Create a sales channel
    question: How do I create a headless sales channel for my store?
  - id: ecommerce_updateSalesChannelV1
    intent: Rename or change a custom sales channel's URL
    question: Can I change the name or public URL of a custom sales channel?
  phrasing_ops: 3
  slug: hostinger-ecommerce-sales-channels-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Configure shipping options for your online store. This category includes endpoints for setting the flat-rate shipping price applied to customer orders.
  name: 'Hostinger Ecommerce: Shipping API'
  phrasing_intents:
  - id: ecommerce_setStoreShippingV1
    intent: Set flat-rate shipping for a store
    question: How do I set a flat shipping price for my store?
  phrasing_ops: 1
  slug: hostinger-ecommerce-shipping-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage your online stores. This category includes endpoints for listing and creating stores associated with your account, and deleting stores you no longer need.
  name: 'Hostinger Ecommerce: Stores API'
  phrasing_intents:
  - id: ecommerce_deleteStoreV1
    intent: Soft-delete an ecommerce store
    question: How do I delete an ecommerce store I no longer use?
  - id: ecommerce_getStoresV1
    intent: List my ecommerce stores
    question: Which ecommerce stores belong to my account?
  - id: ecommerce_createStoreV1
    intent: Create an ecommerce store
    question: How do I create a new ecommerce store?
  - id: ecommerce_getStoreMetadataV1
    intent: Check a store's payment and shipping setup
    question: Are payment methods and shipping configured on my store?
  phrasing_ops: 4
  slug: hostinger-ecommerce-stores-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Create and access Hostinger Horizons websites. This category includes endpoints for creating new AI-generated websites from a text prompt and retrieving links to edit existing websites in the Hostinge
  name: 'Hostinger Horizons: Websites API'
  phrasing_intents:
  - id: horizons_cloneWebsiteV1
    intent: Clone a Horizons website
    question: How do I make a copy of my website to test changes on?
  - id: horizons_getWebsiteListV1
    intent: List my Horizons websites
    question: Which websites do I own in Hostinger Horizons?
  - id: horizons_createWebsiteV1
    intent: Create a Horizons website
    question: Can I have a new website built from a message?
  - id: horizons_editWebsiteV1
    intent: Edit an existing Horizons website
    question: How do I change an existing website?
  - id: horizons_publishWebsiteV1
    intent: Publish a Horizons website
    question: How do I make my website live?
  - id: horizons_getWebsiteV1
    intent: Open a Horizons website in the editor
    question: Where can I open an existing website in the Horizons editor?
  phrasing_ops: 6
  slug: hostinger-horizons-websites-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: Cache'
  name: 'Hostinger Hosting: Cache API'
  phrasing_intents:
  - id: hosting_clearWebsiteCacheV1
    intent: Clear a website's server and CDN cache
    question: How do I force a website to reload cached content immediately after an update?
  - id: hosting_toggleCachelessModeV1
    intent: Turn cacheless mode on or off
    question: How do I stop caching so I can see changes live while developing a site?
  - id: hosting_toggleWebsiteCacheV1
    intent: Turn server-side caching on or off
    question: How do I turn off server-side caching for a production site?
  phrasing_ops: 3
  slug: hostinger-hosting-cache-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: CDN'
  name: 'Hostinger Hosting: CDN API'
  phrasing_intents:
  - id: hosting_disableCDNV1
    intent: Turn off the CDN for a domain
    question: How do I stop the CDN from serving my website?
  - id: hosting_enableCDNV1
    intent: Turn on the CDN for a domain
    question: How do I speed up my website with the CDN?
  - id: hosting_purgeCDNCacheV1
    intent: Purge only the CDN edge cache
    question: How do I clear cached content from the CDN edge nodes?
  - id: hosting_getCDNStatusV1
    intent: Check whether the CDN is enabled
    question: Is the CDN currently enabled for my website?
  phrasing_ops: 4
  slug: hostinger-hosting-cdn-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: Cron Jobs'
  name: 'Hostinger Hosting: Cron Jobs API'
  phrasing_intents:
  - id: hosting_listAccountCronJobsV1
    intent: List an account's cron jobs
    question: Which cron jobs are configured on my account?
  - id: hosting_createAccountCronJobV1
    intent: Create a cron job
    question: How do I run a command on my account on a schedule?
  - id: hosting_deleteAccountCronJobV1
    intent: Delete a cron job
    question: How do I remove a cron job from my account?
  - id: hosting_getCronJobOutputV1
    intent: Get a cron job's output
    question: What did my cron job output the last time it ran?
  phrasing_ops: 4
  slug: hostinger-hosting-cron-jobs-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: Databases'
  name: 'Hostinger Hosting: Databases API'
  phrasing_intents:
  - id: hosting_changeDatabasePasswordV1
    intent: Change a database user's password
    question: How do I rotate the password for a database user?
  - id: hosting_listAccountDatabasesV1
    intent: List an account's databases
    question: Which databases does my account have?
  - id: hosting_createAccountDatabaseV1
    intent: Create a database with a user and password
    question: How do I create a MySQL database for a website?
  - id: hosting_deleteAccountDatabaseV1
    intent: Delete a database and its remote connections
    question: How do I permanently remove a database?
  - id: hosting_createDatabaseRemoteConnectionV1
    intent: Allow a remote host to connect to a database
    question: How do I let an external server connect to my database?
  - id: hosting_deleteDatabaseRemoteConnectionV1
    intent: Revoke a remote host's access to a database
    question: How do I block a remote IP from accessing my database?
  - id: hosting_listDatabaseRemoteConnectionsV1
    intent: List remote-access rules for an account
    question: Which remote hosts are allowed to connect to my databases?
  - id: hosting_repairDatabaseV1
    intent: Repair corrupted database tables
    question: How do I fix a database that crashes or reports corruption?
  phrasing_ops: 10
  slug: hostinger-hosting-databases-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Access information about available datacenters for hosting services. This category provides details about data center locations and capabilities to help you choose the optimal region for your hosting '
  name: 'Hostinger Hosting: Datacenters API'
  phrasing_intents:
  - id: hosting_listAvailableDatacentersV1
    intent: List datacenters available for an order
    question: Which datacenters can I set up hosting on for a given order?
  phrasing_ops: 1
  slug: hostinger-hosting-datacenters-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage domain-related hosting services and configurations. This category includes endpoints for domain management, verification, and domain-specific hosting features.
  name: 'Hostinger Hosting: Domains API'
  phrasing_intents:
  - id: hosting_generateAFreeSubdomainV1
    intent: Generate a free subdomain
    question: Can I get a free subdomain for my website without buying a custom domain?
  - id: hosting_listWebsiteParkedDomainsV1
    intent: List parked domains on a website
    question: Which parked or alias domains are set up on my website?
  - id: hosting_createWebsiteParkedDomainV1
    intent: Park a domain on a website
    question: How do I point a parked domain at my website?
  - id: hosting_deleteWebsiteParkedDomainV1
    intent: Remove a parked domain
    question: How do I stop a parked domain from serving my website?
  - id: hosting_listWebsiteSubdomainsV1
    intent: List subdomains on a website
    question: Which subdomains exist under my website?
  - id: hosting_createWebsiteSubdomainV1
    intent: Create a subdomain
    question: How do I create a subdomain like blog.example.com?
  - id: hosting_deleteWebsiteSubdomainV1
    intent: Delete a subdomain
    question: How do I remove a subdomain I no longer need?
  - id: hosting_verifyDomainOwnershipV1
    intent: Verify domain ownership
    question: How do I check that a domain is accessible before using it for a website?
  phrasing_ops: 8
  slug: hostinger-hosting-domains-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: Files'
  name: 'Hostinger Hosting: Files API'
  phrasing_intents:
  - id: hosting_generateUploadURLV1
    intent: Generate a file upload URL
    question: How do I upload files directly to my website's public_html folder?
  - id: hosting_listWebsiteFilesAndDirectoriesV1
    intent: List a website's files and directories
    question: What files and folders are in my website's document root?
  - id: hosting_getWebsiteFileContentV1
    intent: Get a website file's content
    question: How do I read the contents of a file on my website?
  phrasing_ops: 3
  slug: hostinger-hosting-files-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Work with the Git provider accounts a customer connected in hPanel. This category lists the connected Git installations and the repositories each installation can access, and manages the auto-deployme
  name: 'Hostinger Hosting: Git API'
  phrasing_intents:
  - id: hosting_getGitAutoDeploymentSettingsV1
    intent: Get a website's Git auto-deployment settings
    question: Which Git repository and branch does my website auto-deploy from?
  - id: hosting_updateGitAutoDeploymentSettingsV1
    intent: Set a website's Git auto-deployment settings
    question: How do I auto-deploy a GitHub branch into a subdirectory of my website?
  - id: hosting_deleteGitAutoDeploymentSettingsV1
    intent: Remove a website's Git auto-deployment settings
    question: How do I stop auto-deploying a Git branch from my website?
  - id: hosting_listGitInstallationsV1
    intent: List my connected Git provider installations
    question: Which GitHub and GitLab accounts have I connected to my site?
  - id: hosting_listGitInstallationRepositoriesV1
    intent: List repositories of a Git installation
    question: What repositories can a particular Git installation access?
  - id: hosting_deployWebsiteGitRepositoryV1
    intent: Deploy a Git repository into a website directory
    question: How do I clone a GitHub repository into a subdirectory of my website?
  - id: hosting_listWebsiteGitRepositoriesV1
    intent: List Git repositories linked to a website
    question: Which Git repositories are linked to my website directories?
  - id: hosting_getGitSSHPublicKeyV1
    intent: Get the account's Git SSH public key
    question: Where do I get the public SSH key for deploying private Git repositories?
  phrasing_ops: 9
  slug: hostinger-hosting-git-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Support the headless website build flow. This category includes an endpoint for submitting the build report written by the headless skill at the end of a run.
  name: 'Hostinger Hosting: Headless API'
  phrasing_intents:
  - id: hosting_submitHeadlessBuildReportV1
    intent: Submit a headless build report
    question: How do I send a headless build report so Hostinger can learn where builds get stuck?
  phrasing_ops: 1
  slug: hostinger-hosting-headless-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: NodeJS'
  name: 'Hostinger Hosting: NodeJS API'
  phrasing_intents:
  - id: hosting_listNodeJSBuildsV1
    intent: List Node.js builds for a website
    question: Which Node.js builds have run on my website?
  - id: hosting_startNode.jsBuildV1
    intent: Start a Node.js build
    question: How do I deploy my Node.js app to a website?
  - id: hosting_getNode.jsBuildSettingsV1
    intent: Get a website's Node.js build settings
    question: What Node.js version and build settings does my website use?
  - id: hosting_updateNode.jsBuildSettingsV1
    intent: Update a website's Node.js build settings
    question: How do I fix a wrong framework detected for my Node.js app?
  - id: hosting_getNode.jsBuildSettingsFromArchiveV1
    intent: Detect Node.js settings from an archive
    question: What Node.js version and framework would a build use from my uploaded archive?
  - id: hosting_getNode.jsBuildSettingsFromRepositoryV1
    intent: Detect Node.js settings from a Git branch
    question: What build settings does a Git branch auto-detect for my Node.js app?
  - id: hosting_listNode.jsEnvironmentVariablesV1
    intent: List a website's Node.js environment variables
    question: Which environment variables are set for my Node.js website?
  - id: hosting_replaceNode.jsEnvironmentVariablesV1
    intent: Replace a website's Node.js environment variables
    question: How do I set environment variables for my Node.js app?
  phrasing_ops: 16
  slug: hostinger-hosting-nodejs-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage hosting service orders and subscriptions. This category provides access to order information, status tracking, and order management capabilities for hosting services.
  name: 'Hostinger Hosting: Orders API'
  phrasing_intents:
  - id: hosting_listOrdersV1
    intent: List hosting orders
    question: Which Web and Cloud hosting orders do I have?
  phrasing_ops: 1
  slug: hostinger-hosting-orders-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: PHP'
  name: 'Hostinger Hosting: PHP API'
  phrasing_intents:
  - id: hosting_resetPHPExtensionsV1
    intent: Reset a website's PHP extensions to defaults
    question: How do I fix PHP extension conflicts by resetting them to default?
  - id: hosting_getPHPDetailsV1
    intent: Get a website's PHP version and extensions
    question: Which PHP version is my website running, and what extensions are enabled?
  - id: hosting_getPHPInfoV1
    intent: Get the full phpinfo output for a website
    question: How do I debug PHP issues by viewing the full phpinfo page?
  - id: hosting_updatePHPExtensionsV1
    intent: Enable or disable PHP extensions
    question: How do I turn on a PHP extension for my website?
  - id: hosting_updatePHPOptionsV1
    intent: Change PHP options like memory limit
    question: How do I raise the PHP memory limit for my site?
  - id: hosting_updatePHPVersionV1
    intent: Change a website's PHP version
    question: How do I upgrade my website to a newer PHP version?
  phrasing_ops: 6
  slug: hostinger-hosting-php-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage redirects for hosted websites. This category includes endpoints for listing, creating, and deleting redirects.
  name: 'Hostinger Hosting: Redirects API'
  phrasing_intents:
  - id: hosting_listWebsiteRedirectsV1
    intent: List a website's redirects
    question: What redirects are configured on my website?
  - id: hosting_createWebsiteRedirectV1
    intent: Create a website redirect
    question: How do I point one URL on my site to another?
  - id: hosting_deleteWebsiteRedirectV1
    intent: Delete a website redirect
    question: How do I remove a redirect from my site?
  phrasing_ops: 3
  slug: hostinger-hosting-redirects-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Hosting: SSL'
  name: 'Hostinger Hosting: SSL API'
  phrasing_intents:
  - id: hosting_installSSLV1
    intent: Install a lifetime SSL certificate
    question: How do I get a free lifetime SSL certificate for my website?
  - id: hosting_getSSLStatusV1
    intent: Check a website's SSL status
    question: Is my website's SSL certificate active or expired?
  - id: hosting_toggleHTTPSRedirectV1
    intent: Turn the HTTP to HTTPS redirect on or off
    question: How do I force my site to serve HTTPS?
  - id: hosting_uninstallSSLV1
    intent: Remove a website's SSL certificate
    question: How do I stop serving HTTPS on my site?
  phrasing_ops: 4
  slug: hostinger-hosting-ssl-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage hosted websites and web applications. This category includes endpoints for website deployment, configuration, monitoring, and management of hosting resources.
  name: 'Hostinger Hosting: Websites API'
  phrasing_intents:
  - id: hosting_listWebsiteSetupsV1
    intent: List website setups in progress
    question: Which website setups have I started in the last 24 hours?
  - id: hosting_startWebsiteSetupV1
    intent: Start a website setup
    question: How do I install WordPress on a new website?
  - id: hosting_listWebsitesV1
    intent: List websites
    question: What websites do I have access to?
  - id: hosting_createWebsiteV1
    intent: Create a website (deprecated)
    question: Is the old create-website endpoint still supported?
  - id: hosting_deployStaticSiteArchiveV1
    intent: Deploy a static site from an archive
    question: How do I overwrite a static site's files with an uploaded archive?
  - id: hosting_deleteWebsiteV1
    intent: Delete a website permanently
    question: How do I permanently remove a website and its data?
  phrasing_ops: 6
  slug: hostinger-hosting-websites-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage aliases of your mailboxes. An alias is an additional email address that delivers incoming messages to an existing mailbox. This category includes endpoints for creating, listing, and deleting a
  name: 'Hostinger Mail: Aliases API'
  phrasing_intents:
  - id: mail_createAliasV1
    intent: Create an email alias
    question: How do I forward emails sent to a new address to an existing mailbox?
  - id: mail_deleteAliasV1
    intent: Delete an email alias
    question: How do I stop emails being delivered to an alias I no longer use?
  - id: mail_listAliasesV1
    intent: List aliases across a mail order
    question: Which aliases exist across all mailboxes of a mail order?
  phrasing_ops: 3
  slug: hostinger-mail-aliases-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage API tokens for the Hostinger Email API. Tokens are scoped to mailboxes of a mail order and grant access to mailbox provisioning and management through the Email API.
  name: 'Hostinger Mail: API Tokens API'
  phrasing_intents:
  - id: mail_createAPITokenV1
    intent: Create an API token for email
    question: How do I get an API token for my mail order?
  - id: mail_revokeAPITokenV1
    intent: Revoke an email API token
    question: How do I revoke an email API token?
  - id: mail_listAPITokensV1
    intent: List email API tokens
    question: Which API tokens exist for my mail orders?
  phrasing_ops: 3
  slug: hostinger-mail-api-tokens-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage automatic replies of your mailboxes. This category includes endpoints for creating, updating, listing, and deleting autoreplies such as out-of-office messages. A mailbox can have one autoreply.
  name: 'Hostinger Mail: Autoreplies API'
  phrasing_intents:
  - id: mail_createAutoreplyV1
    intent: Set up an automatic reply for a mailbox
    question: How do I set up an out-of-office auto-reply for a mailbox?
  - id: mail_updateAutoreplyV1
    intent: Replace an existing autoreply
    question: How do I change the message of an autoreply that already exists?
  - id: mail_deleteAutoreplyV1
    intent: Delete an autoreply
    question: How do I stop a mailbox from sending automatic replies?
  - id: mail_listAutorepliesV1
    intent: List autoreplies across a mail order
    question: Which mailboxes on my order have autoreplies set up?
  phrasing_ops: 4
  slug: hostinger-mail-autoreplies-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage catch-alls of your domains. A catch-all routes all messages sent to unknown addresses of a domain to a designated mailbox. The mailbox address must confirm the catch-all before it becomes activ
  name: 'Hostinger Mail: Catchalls API'
  phrasing_intents:
  - id: mail_createCatchAllV1
    intent: Catch all unknown addresses to a mailbox
    question: How do I catch all mail sent to addresses that don't exist on my domain?
  - id: mail_deleteCatchAllV1
    intent: Remove a catch-all
    question: How do I stop a catch-all from receiving mail for non-existent addresses?
  - id: mail_listCatchAllsV1
    intent: List catch-alls on a mail order
    question: Which catch-alls exist across all mailboxes of a mail order?
  - id: mail_resendCatchAllConfirmationV1
    intent: Resend a catch-all confirmation email
    question: My catch-all is still unconfirmed; how do I resend the confirmation email?
  phrasing_ops: 4
  slug: hostinger-mail-catchalls-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage forwarders of your mailboxes. This category includes endpoints for creating, listing, and deleting forwarders that redirect incoming messages to another email address. The destination address m
  name: 'Hostinger Mail: Forwarders API'
  phrasing_intents:
  - id: mail_createForwarderV1
    intent: Create a mail forwarder
    question: How do I forward all mail from a mailbox to another address?
  - id: mail_deleteForwarderV1
    intent: Delete a mail forwarder
    question: How do I stop forwarding mail from a mailbox?
  - id: mail_listForwardersV1
    intent: List mail forwarders for an order
    question: Which mailboxes on my order have forwarders set up?
  - id: mail_resendForwarderConfirmationV1
    intent: Resend a forwarder confirmation email
    question: The destination never got the forwarder confirmation email, can I resend it?
  - id: mail_updateForwarderKeepCopySettingV1
    intent: Turn keep-a-copy on or off for a forwarder
    question: Can I keep a copy of forwarded messages in the mailbox?
  phrasing_ops: 5
  slug: hostinger-mail-forwarders-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Inspect activity logs of your mail orders. This category includes endpoints for access logs, inbound and outbound delivery logs, mailbox action logs, and account action logs.
  name: 'Hostinger Mail: Logs API'
  phrasing_intents:
  - id: mail_listAccessLogsV1
    intent: List access logs for a mail order
    question: Who logged in to which mailboxes on a given day?
  - id: mail_listActionLogsV1
    intent: List administrative and user action logs
    question: What administrative actions were taken on a mail order?
  - id: mail_listInboundLogsV1
    intent: List inbound mail delivery logs
    question: Which inbound emails were delivered to a mail order?
  - id: mail_listMailboxActionLogsV1
    intent: List mailbox message and mailbox events
    question: What happened to a specific mailbox on a mail order?
  - id: mail_listOutboundLogsV1
    intent: List outbound mail delivery logs
    question: Which outbound emails were sent from a mail order?
  phrasing_ops: 5
  slug: hostinger-mail-logs-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage mailboxes of your mail orders. This category includes endpoints for listing mailboxes with their status, enabled protocols, attached resource counts, and usage numbers.
  name: 'Hostinger Mail: Mailboxes API'
  phrasing_intents:
  - id: mail_listMailboxesV1
    intent: List mailboxes on a mail order
    question: Which mailboxes are on my mail order?
  - id: mail_createMailboxV1
    intent: Create a mailbox on a mail order
    question: How do I add a new mailbox to my mail order?
  - id: mail_deleteMailboxV1
    intent: Delete a mailbox
    question: Can I permanently remove a mailbox?
  - id: mail_changeMailboxPasswordV1
    intent: Change a mailbox password
    question: How do I reset a mailbox password?
  phrasing_ops: 4
  slug: hostinger-mail-mailboxes-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage your mail service orders. This category includes endpoints for listing mail orders associated with your account, along with their status, plan, domain, and expiration details.
  name: 'Hostinger Mail: Orders API'
  phrasing_intents:
  - id: mail_listOrdersV1
    intent: List mail orders
    question: Which email plans have I ordered?
  - id: mail_getOrderPlanV1
    intent: Get a mail order's plan
    question: What mailbox quotas and limits does a mail order have?
  phrasing_ops: 2
  slug: hostinger-mail-orders-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage webhooks of your mailboxes. This category includes endpoints for creating webhooks that notify your systems about mailbox events such as received messages.
  name: 'Hostinger Mail: Webhooks API'
  phrasing_intents:
  - id: mail_createWebhookV1
    intent: Create a mailbox webhook
    question: How do I get mailbox events delivered to my server as webhooks?
  - id: mail_listWebhookDeliveryLogsV1
    intent: List webhook delivery logs for a mail order
    question: Did my mail order webhooks actually deliver?
  - id: mail_getWebhookV1
    intent: Get a single mailbox webhook
    question: What URL and events does a specific mailbox webhook use?
  - id: mail_deleteWebhookV1
    intent: Delete a mailbox webhook
    question: How do I stop a mailbox webhook from sending events?
  - id: mail_updateWebhookV1
    intent: Update a mailbox webhook
    question: Can I change the URL a mailbox webhook posts to?
  - id: mail_listWebhooksV1
    intent: List webhooks for a mail order
    question: Which webhooks exist for my mail order?
  - id: mail_regenerateWebhookSecretV1
    intent: Regenerate a webhook's bearer token
    question: How do I rotate the bearer token of a webhook?
  - id: mail_testWebhookV1
    intent: Send a test delivery to a webhook
    question: Can I check that my webhook URL is reachable before relying on it?
  phrasing_ops: 8
  slug: hostinger-mail-webhooks-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Reach: Automations'
  name: 'Hostinger Reach: Automations API'
  phrasing_intents:
  - id: reach_getAutomationDetailsV1
    intent: Get an automation and its contact counts
    question: How many contacts entered, finished or failed in a specific automation?
  - id: reach_listAutomationsV1
    intent: List automations in a profile
    question: Which automations exist in my profile?
  - id: reach_listAutomationStepsV1
    intent: List the steps of an automation
    question: What steps make up a particular automation?
  phrasing_ops: 3
  slug: hostinger-reach-automations-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Reach: Campaigns'
  name: 'Hostinger Reach: Campaigns API'
  phrasing_intents:
  - id: reach_getCampaignDetailsV1
    intent: Get a campaign's setup and progress
    question: How do I see who a campaign was sent to and how many opened it?
  - id: reach_listCampaignsV1
    intent: List a profile's campaigns
    question: Which campaigns are still in progress in my profile?
  - id: reach_createADraftCampaignV1
    intent: Create a draft campaign
    question: How do I start a new email campaign without sending it yet?
  - id: reach_getCampaignPerformanceV1
    intent: Get a campaign's delivery and engagement
    question: How many contacts opened my campaign, and what were the rates?
  phrasing_ops: 4
  slug: hostinger-reach-campaigns-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Reach: Contact Fields'
  name: 'Hostinger Reach: Contact Fields API'
  phrasing_intents:
  - id: reach_deleteAContactFieldV1
    intent: Delete a custom contact field
    question: How do I remove a custom field from my contact profile?
  - id: reach_updateAContactFieldV1
    intent: Rename a contact field or change its options
    question: Can I rename a custom contact field?
  - id: reach_listContactFieldsV1
    intent: List custom contact fields
    question: What custom fields are defined in my contact profile?
  - id: reach_createAContactFieldV1
    intent: Create a custom contact field
    question: How do I add a custom attribute to my contacts?
  phrasing_ops: 4
  slug: hostinger-reach-contact-fields-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage your email contacts and contact groups. This category includes endpoints for creating, deleting, and listing contacts, as well as managing contact groups.
  name: 'Hostinger Reach: Contacts API'
  phrasing_intents:
  - id: reach_deleteAContactV1
    intent: Delete a contact (deprecated)
    question: How do I delete a contact using the older deprecated endpoint?
  - id: reach_listContactGroupsV1
    intent: List contact groups
    question: What contact groups exist to organize my subscribers?
  - id: reach_listContactsV1
    intent: List contacts (deprecated)
    question: How do I list contacts with the older deprecated endpoint?
  - id: reach_createANewContactV1
    intent: Add an email subscriber to Reach
    question: How do I import a new email address into my Reach contact list?
  - id: reach_getContactDetailsV1
    intent: Get a contact's details
    question: How do I see a contact's full details including tags and custom fields?
  - id: reach_deleteAProfileContactV1
    intent: Delete a contact from a profile
    question: How do I permanently remove a contact from a specific profile?
  - id: reach_updateAContactV1
    intent: Update a contact's attributes
    question: How do I change a contact's email or phone number?
  - id: reach_createContactsInBulkV1
    intent: Import contacts in bulk
    question: How do I import many contacts into a profile at once?
  phrasing_ops: 10
  slug: hostinger-reach-contacts-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Reach: Forms'
  name: 'Hostinger Reach: Forms API'
  phrasing_intents:
  - id: reach_getFormDetailsV1
    intent: Get a signup form's template URL and tags
    question: Where can I get the hosted template URL for a signup form?
  - id: reach_deleteFormV1
    intent: Permanently delete a signup form
    question: Can I delete a signup form that already has submissions?
  - id: reach_updateFormV1
    intent: Rename or pause a signup form
    question: How do I rename a signup form?
  - id: reach_duplicateFormV1
    intent: Copy a signup form into a new draft
    question: Can I make a copy of an existing signup form?
  - id: reach_listFormsV1
    intent: List signup forms in a profile
    question: Which signup forms exist in my profile?
  - id: reach_createFormV1
    intent: Create an empty signup form
    question: How do I create a new signup form?
  - id: reach_addFormSubmitterTagsV1
    intent: Add tags to a signup form
    question: How do I tag every contact that submits a form?
  - id: reach_removeFormSubmitterTagV1
    intent: Stop a form tagging its submitters
    question: How do I stop a form from applying a tag to every new submitter?
  phrasing_ops: 9
  slug: hostinger-reach-forms-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Reach: Profiles'
  name: 'Hostinger Reach: Profiles API'
  phrasing_intents:
  - id: reach_getConnectedSendingDomainV1
    intent: Check the sending domain on a profile
    question: Which sending domain is connected to my Reach profile?
  - id: reach_connectSendingDomainV1
    intent: Connect a sending domain to a profile
    question: How do I send emails from my own domain in Reach?
  - id: reach_deleteSendingDomainV1
    intent: Disconnect a sending domain from a profile
    question: How do I stop sending emails from a domain on a profile?
  - id: reach_getProfileDomainDNSStatusV1
    intent: Check MX, SPF, DKIM and DMARC records for a profile
    question: Are my MX, SPF, DKIM and DMARC records set up correctly?
  - id: reach_listPlanFeatureAccessV1
    intent: List which plan features a profile can use
    question: Which features are locked on my Reach plan?
  - id: reach_getRemainingPlanLimitsV1
    intent: Get remaining plan limits for a profile
    question: How many emails and recipients are left on my plan?
  - id: reach_listProfilesV1
    intent: List all Reach profiles
    question: Which profiles can I access in Reach?
  - id: reach_getProfileSettingsV1
    intent: Get a profile's sender identity and brand
    question: What default sender and brand details are saved on a profile?
  phrasing_ops: 9
  slug: hostinger-reach-profiles-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Filter and segment your email contacts using various criteria. This category includes endpoints for filtering contacts by attributes, tags, and email addresses, as well as listing all available segmen
  name: 'Hostinger Reach: Segments API'
  phrasing_intents:
  - id: reach_listSegmentsV1
    intent: List all contact segments (deprecated)
    question: How do I list all my contact segments with the older deprecated endpoint?
  - id: reach_createANewContactSegmentV1
    intent: Create a contact segment (deprecated)
    question: How do I create a new contact segment with the older deprecated endpoint?
  - id: reach_countProfileSegmentContactsV1
    intent: Count contacts in a profile segment
    question: How many contacts match a segment in one of my profiles?
  - id: reach_listProfileSegmentContactsV1
    intent: List contacts in a profile segment
    question: How do I fetch the contacts in a segment of one of my profiles?
  - id: reach_getProfileSegmentDetailsV1
    intent: Get a profile segment's conditions
    question: What conditions define a segment in one of my profiles?
  - id: reach_updateAProfileSegmentV1
    intent: Rename or change a profile segment
    question: How do I rename a segment in one of my profiles?
  - id: reach_deleteAProfileSegmentV1
    intent: Delete a profile segment
    question: How do I delete a segment from one of my profiles?
  - id: reach_listSegmentFilterAttributesV1
    intent: List attributes a segment can filter on
    question: Which attributes and operators can I use when building a segment?
  phrasing_ops: 13
  slug: hostinger-reach-segments-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Reach: Tags'
  name: 'Hostinger Reach: Tags API'
  phrasing_intents:
  - id: reach_assignAContactToATagV1
    intent: Assign a tag to one contact
    question: How do I tag a single contact in Reach?
  - id: reach_removeAContactFromATagV1
    intent: Remove a tag from one contact
    question: How do I untag a single contact?
  - id: reach_assignContactsToATagV1
    intent: Assign a tag to many contacts
    question: How do I tag all contacts in a profile at once?
  - id: reach_removeContactsFromATagV1
    intent: Remove a tag from many contacts
    question: How do I untag every contact in a profile?
  - id: reach_deleteATagV1
    intent: Delete a tag from a profile
    question: How do I delete a tag and remove it from all contacts?
  - id: reach_renameATagV1
    intent: Rename a tag
    question: How do I rename a tag in a profile?
  - id: reach_listProfileTagsV1
    intent: List tags in a profile
    question: What tags exist in my profile?
  - id: reach_createOrFindTagsV1
    intent: Create tags that don't exist
    question: How do I create tags in a profile without duplicating existing ones?
  phrasing_ops: 8
  slug: hostinger-reach-tags-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Reach: Templates'
  name: 'Hostinger Reach: Templates API'
  phrasing_intents:
  - id: reach_listEmailTemplatesV1
    intent: List email templates in a profile
    question: Which email templates are available in my Reach profile?
  - id: reach_createAnEmailTemplateV1
    intent: Create an email template
    question: How do I save a reusable email body as a template?
  phrasing_ops: 2
  slug: hostinger-reach-templates-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Track and review operations performed on your virtual machines. These endpoints provide details about specific actions—such as start, stop, or restart—including timestamps and statuses.
  name: 'Hostinger VPS: Actions API'
  phrasing_intents:
  - id: VPS_getActionDetailsV1
    intent: Get details of one VPS action
    question: What status is a particular action on my VPS showing?
  - id: VPS_getActionsV1
    intent: List actions on a VPS
    question: What actions have been performed on my virtual machine?
  phrasing_ops: 2
  slug: hostinger-vps-actions-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Safeguard your data by managing backups. You can list available backups or restore a virtual machine from a backup.
  name: 'Hostinger VPS: Backups API'
  phrasing_intents:
  - id: VPS_getBackupsV1
    intent: List backups of a VPS
    question: Which backup points exist for my VPS?
  - id: VPS_restoreBackupV1
    intent: Restore a VPS from a backup
    question: How do I recover my VPS from a backup?
  phrasing_ops: 2
  slug: hostinger-vps-backups-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Access information on available data centers, including location details, so you can choose the optimal region for deploying your virtual machines.
  name: 'Hostinger VPS: Data centers API'
  phrasing_intents:
  - id: VPS_getDataCenterListV1
    intent: List VPS data centers
    question: Which data centers can I deploy a VPS into?
  phrasing_ops: 1
  slug: hostinger-vps-data-centers-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'Manage Docker Compose projects directly on your VPS instances. This feature is only available for VPS instances using Docker OS templates and is currently experimental - breaking changes may occur in '
  name: 'Hostinger VPS: Docker Manager API'
  phrasing_intents:
  - id: VPS_getProjectContainersV1
    intent: List containers in a Docker Compose project
    question: Which containers are running in my Docker Compose project on the VPS?
  - id: VPS_getProjectContentsV1
    intent: Get a Docker Compose project's config and status
    question: What does the docker-compose.yml file of my project contain?
  - id: VPS_deleteProjectV1
    intent: Delete a Docker Compose project
    question: How do I permanently remove a Docker Compose project from my VPS?
  - id: VPS_getProjectListV1
    intent: List Docker Compose projects on a VPS
    question: Which Docker Compose projects are deployed on my VPS?
  - id: VPS_createNewProjectV1
    intent: Deploy a Docker Compose project from a URL or YAML
    question: How do I deploy a new Docker Compose project from a GitHub repo URL?
  - id: VPS_getProjectLogsV1
    intent: Get aggregated logs from a Docker Compose project
    question: Where can I see the combined log output from all services in my project?
  - id: VPS_restartProjectV1
    intent: Restart all services in a Docker Compose project
    question: How do I restart every service in my Docker Compose project?
  - id: VPS_startProjectV1
    intent: Start a stopped Docker Compose project
    question: How do I bring up a Docker Compose project that was stopped?
  phrasing_ops: 10
  slug: hostinger-vps-docker-manager-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Enhance network security with endpoints for creating, activating, deactivating, syncing, updating, and deleting firewalls and firewall rules for your virtual machines. This firewall applies rules at t
  name: 'Hostinger VPS: Firewall API'
  phrasing_intents:
  - id: VPS_activateFirewallV1
    intent: Activate a firewall on a VPS
    question: How do I turn on firewall protection for a VPS?
  - id: VPS_deactivateFirewallV1
    intent: Deactivate a firewall on a VPS
    question: How do I remove firewall protection from a VPS?
  - id: VPS_getFirewallDetailsV1
    intent: Get a firewall's configuration
    question: What rules are in a particular firewall?
  - id: VPS_deleteFirewallV1
    intent: Delete a firewall
    question: How do I remove a firewall I no longer use?
  - id: VPS_getFirewallListV1
    intent: List all firewalls
    question: Which firewalls do I have configured?
  - id: VPS_createNewFirewallV1
    intent: Create a firewall
    question: How do I create a new firewall for my VPS?
  - id: VPS_updateFirewallRuleV1
    intent: Update a firewall rule
    question: How do I change an existing firewall rule?
  - id: VPS_deleteFirewallRuleV1
    intent: Delete a firewall rule
    question: How do I remove one rule from a firewall?
  phrasing_ops: 12
  slug: hostinger-vps-firewall-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Monitor your virtual machines' security using the Monarx malware scanner. Retrieve scan metrics or install/uninstall the scanner to help protect against malware threats.
  name: 'Hostinger VPS: Malware scanner API'
  phrasing_intents:
  - id: VPS_getScanMetricsV1
    intent: Get Monarx malware scan metrics
    question: How many malware threats has Monarx detected on my VPS?
  - id: VPS_installMonarxV1
    intent: Install Monarx malware scanner
    question: How do I install the Monarx malware scanner on a VPS?
  - id: VPS_uninstallMonarxV1
    intent: Uninstall Monarx malware scanner
    question: How do I remove the Monarx malware scanner from a VPS?
  phrasing_ops: 3
  slug: hostinger-vps-malware-scanner-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Retrieve details of operating system templates or list all available templates to choose the right configuration when deploying or recreating virtual machines.
  name: 'Hostinger VPS: OS Templates API'
  phrasing_intents:
  - id: VPS_getTemplateDetailsV1
    intent: Get a VPS OS template's specs
    question: What specifications does a particular VPS OS template have?
  - id: VPS_getTemplatesV1
    intent: List VPS OS templates
    question: Which operating system templates can I use for a VPS?
  phrasing_ops: 2
  slug: hostinger-vps-os-templates-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: This category allows you to create, update, delete, and retrieve scripts that can be used for automated tasks after the operating system installation. Use case includes setting up software, configurin
  name: 'Hostinger VPS: Post-install scripts API'
  phrasing_intents:
  - id: VPS_getPostInstallScriptV1
    intent: Get a post-install script
    question: How do I view the content of one post-install script?
  - id: VPS_updatePostInstallScriptV1
    intent: Update a post-install script
    question: How do I change the name or content of an existing post-install script?
  - id: VPS_deletePostInstallScriptV1
    intent: Delete a post-install script
    question: How do I remove a post-install script I no longer use?
  - id: VPS_getPostInstallScriptsV1
    intent: List post-install scripts
    question: What post-install scripts are available for my VPS deployments?
  - id: VPS_createPostInstallScriptV1
    intent: Create a post-install script
    question: How do I add a script that runs automatically after a VPS is installed?
  phrasing_ops: 5
  slug: hostinger-vps-post-install-scripts-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage reverse DNS settings by creating or deleting PTR records for your virtual machines, ensuring that IP addresses correctly resolve to hostnames.
  name: 'Hostinger VPS: PTR records API'
  phrasing_intents:
  - id: VPS_createPTRRecordV1
    intent: Set a reverse DNS record for a VPS IP
    question: How do I make a VPS IP resolve to a hostname when someone reverse-looks it up?
  - id: VPS_deletePTRRecordV1
    intent: Remove a reverse DNS record from a VPS IP
    question: How do I stop a VPS IP from resolving to a hostname?
  phrasing_ops: 2
  slug: hostinger-vps-ptr-records-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage SSH keys for secure access. This category covers adding new public keys, attaching them to virtual machines, retrieving key lists, and deleting keys.
  name: 'Hostinger VPS: Public Keys API'
  phrasing_intents:
  - id: VPS_attachPublicKeyV1
    intent: Attach an SSH key to a VPS
    question: How do I enable SSH key login on a VPS?
  - id: VPS_deletePublicKeyV1
    intent: Delete an SSH key from the account
    question: How do I remove an old SSH key from my account?
  - id: VPS_getPublicKeysV1
    intent: List SSH keys in the account
    question: Which SSH keys do I have registered for VPS access?
  - id: VPS_createPublicKeyV1
    intent: Add an SSH key to the account
    question: How do I register a new SSH key for my VPS?
  phrasing_ops: 4
  slug: hostinger-vps-public-keys-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Initiate or stop recovery mode to perform system rescue operations. This category enables you to boot a virtual machine into a state suitable for repairing file systems or recovering data.
  name: 'Hostinger VPS: Recovery API'
  phrasing_intents:
  - id: VPS_startRecoveryModeV1
    intent: Start recovery mode on a VPS
    question: How do I boot a VPS into recovery mode to fix a broken system?
  - id: VPS_stopRecoveryModeV1
    intent: Stop recovery mode on a VPS
    question: How do I exit recovery mode and return a VPS to normal operation?
  phrasing_ops: 2
  slug: hostinger-vps-recovery-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Create, restore, or delete snapshots that capture the state of your virtual machines at a given point, allowing you to quickly recover or test changes without affecting current operations.
  name: 'Hostinger VPS: Snapshots API'
  phrasing_intents:
  - id: VPS_getSnapshotV1
    intent: Get a VPS snapshot
    question: What does my VPS currently have as a snapshot?
  - id: VPS_createSnapshotV1
    intent: Take a snapshot of a VPS
    question: How do I back up my virtual machine's current state?
  - id: VPS_deleteSnapshotV1
    intent: Delete a VPS snapshot
    question: Can I remove the snapshot from a virtual machine?
  - id: VPS_restoreSnapshotV1
    intent: Restore a VPS from a snapshot
    question: How do I roll my virtual machine back to a previous state?
  phrasing_ops: 4
  slug: hostinger-vps-snapshots-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage SSH keys configured directly on virtual machines. This category covers listing, adding and removing keys used for SSH authentication as the root user.
  name: 'Hostinger VPS: SSH Keys API'
  phrasing_intents:
  - id: VPS_listVirtualMachineSSHKeysV1
    intent: List SSH keys on a VPS
    question: Which SSH public keys are configured on my VPS?
  - id: VPS_addVirtualMachineSSHKeysV1
    intent: Add SSH keys to a VPS
    question: How do I enable SSH key login on my VPS?
  - id: VPS_removeVirtualMachineSSHKeysV1
    intent: Remove SSH keys from a VPS
    question: How do I revoke SSH access for a user on my VPS?
  phrasing_ops: 3
  slug: hostinger-vps-ssh-keys-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Core virtual machine management functionality. Endpoints in this category let you retrieve machine details, configure settings (hostname, nameservers, passwords), and perform operations like start, st
  name: 'Hostinger VPS: Virtual machine API'
  phrasing_intents:
  - id: VPS_getAttachedPublicKeysV1
    intent: List SSH public keys on a VPS
    question: Which SSH keys are attached to my VPS?
  - id: VPS_setHostnameV1
    intent: Set a custom hostname on a VPS
    question: How do I give my VPS a custom hostname?
  - id: VPS_resetHostnameV1
    intent: Reset a VPS hostname to default
    question: How do I restore a VPS's hostname to its default value?
  - id: VPS_getVirtualMachineDetailsV1
    intent: Get details of a VPS
    question: What is the configuration and status of a specific VPS?
  - id: VPS_getVirtualMachinesV1
    intent: List all VPS instances
    question: Which virtual machines do I have access to?
  - id: VPS_purchaseNewVirtualMachineV1
    intent: Purchase a new VPS
    question: How do I buy a new virtual machine?
  - id: VPS_getMetricsV1
    intent: Get historical metrics for a VPS
    question: How has my VPS performed over a date range?
  - id: VPS_setNameserversV1
    intent: Set DNS nameservers on a VPS
    question: How do I point my VPS at custom DNS servers?
  phrasing_ops: 15
  slug: hostinger-vps-virtual-machine-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'WordPress: AI Content'
  name: 'Hostinger WordPress: AI Content API'
  phrasing_intents:
  - id: hosting_generateImagesV1
    intent: Generate images for a WordPress site
    question: How do I generate a logo or hero image for a WordPress site with AI?
  - id: hosting_getGenerationResultV1
    intent: Get a WordPress image generation result
    question: Has my WordPress image generation finished yet?
  phrasing_ops: 2
  slug: hostinger-wordpress-ai-content-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'WordPress: AI Tools'
  name: 'Hostinger WordPress: AI Tools API'
  phrasing_intents:
  - id: hosting_showAIOptionStatusV1
    intent: Check the status of an AI option
    question: Is the AI writing assistant enabled on my WordPress site?
  - id: hosting_setAIOptionStatusV1
    intent: Enable or disable an AI option
    question: How do I turn on the AI writing assistant for my WordPress site?
  phrasing_ops: 2
  slug: hostinger-wordpress-ai-tools-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage WordPress installations on your hosting websites. This category includes endpoints for installing WordPress, listing existing installations along with their validation status, and importing a W
  name: 'Hostinger WordPress: Installations API'
  phrasing_intents:
  - id: hosting_checkIfWordPressInstallationsAreValidV1
    intent: Check WordPress installations for issues
    question: Why is my WordPress site broken, and can I check several installations for problems at once?
  - id: hosting_deleteWordPressInstallationV1
    intent: Delete a WordPress installation
    question: How do I remove a WordPress site from my account?
  - id: hosting_detectWordPressInstallationsV1
    intent: Scan for WordPress installations
    question: How do I trigger a scan for WordPress sites on my account?
  - id: hosting_importWordPressWebsiteV1
    intent: Import a WordPress site from files
    question: How do I import an existing WordPress site from a compressed archive and SQL dump?
  - id: hosting_installWordPressV1
    intent: Install WordPress on an existing website
    question: How do I install WordPress on a website I already have?
  - id: hosting_listWordPressInstallationsV1
    intent: List WordPress installations
    question: Which WordPress installations do I have on my account?
  - id: hosting_listAvailableWordPressCoreUpdatesV1
    intent: List available WordPress core updates
    question: What WordPress core updates are available for my installation?
  - id: hosting_getInstallationJWTTokenV1
    intent: Get a JWT token for a WordPress installation
    question: How do I get a JWT token to authenticate against a WordPress installation?
  phrasing_ops: 10
  slug: hostinger-wordpress-installations-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'WordPress: LiteSpeed Cache'
  name: 'Hostinger WordPress: LiteSpeed Cache API'
  phrasing_intents:
  - id: hosting_purgeLiteSpeedCacheV1
    intent: Purge LiteSpeed cache on a WordPress site
    question: How do I clear the LiteSpeed cache for a WordPress site?
  - id: hosting_showLiteSpeedCacheStatusV1
    intent: Check LiteSpeed cache status on a WordPress site
    question: Is LiteSpeed caching on for my WordPress site?
  phrasing_ops: 2
  slug: hostinger-wordpress-litespeed-cache-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'WordPress: Login'
  name: 'Hostinger WordPress: Login API'
  phrasing_intents:
  - id: hosting_createLoginLinksV1
    intent: Create temporary WordPress login links
    question: How do I generate a temporary login link for a WordPress site?
  phrasing_ops: 1
  slug: hostinger-wordpress-login-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'WordPress: Maintenance'
  name: 'Hostinger WordPress: Maintenance API'
  phrasing_intents:
  - id: hosting_showMaintenanceStatusV1
    intent: Check a WordPress site's maintenance mode
    question: Is my WordPress site currently in maintenance mode?
  - id: hosting_toggleMaintenanceModeV1
    intent: Turn WordPress maintenance mode on or off
    question: How do I put my WordPress site into maintenance mode?
  phrasing_ops: 2
  slug: hostinger-wordpress-maintenance-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: 'WordPress: Object Cache'
  name: 'Hostinger WordPress: Object Cache API'
  phrasing_intents:
  - id: hosting_showMemcachedObjectCacheStatusV1
    intent: Check Memcached object cache status
    question: Is Memcached object caching turned on for my WordPress site?
  - id: hosting_toggleMemcachedObjectCacheV1
    intent: Turn Memcached object caching on or off
    question: How do I turn Memcached object caching on or off for WordPress?
  phrasing_ops: 2
  slug: hostinger-wordpress-object-cache-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage WordPress plugins on your installations. This category includes endpoints for installing, activating, updating, listing, and deleting plugins.
  name: 'Hostinger WordPress: Plugins API'
  phrasing_intents:
  - id: hosting_activateWordPressPluginV1
    intent: Activate a WordPress plugin
    question: How do I turn on a plugin that's already installed on my WordPress site?
  - id: hosting_deactivateWordPressPluginV1
    intent: Deactivate a WordPress plugin
    question: How do I temporarily turn off a plugin without uninstalling it?
  - id: hosting_deployWordPressPluginV1
    intent: Deploy a WordPress plugin from a directory
    question: How do I make a plugin I uploaded to my website directory available in WordPress?
  - id: hosting_installWordPressPluginsV1
    intent: Install WordPress plugins
    question: How do I install new plugins on an existing WordPress site?
  - id: hosting_listAvailableWordPressPluginsV1
    intent: List plugins recommended for a WordPress site
    question: Which plugins are recommended for my WordPress site but not installed yet?
  - id: hosting_listInstalledWordPressPluginsV1
    intent: List installed WordPress plugins
    question: Which plugins are installed on my WordPress site, and are any vulnerable?
  - id: hosting_searchWordPressPluginsV1
    intent: Search WordPress.org plugins
    question: How do I find a WordPress plugin by keyword?
  - id: hosting_listSuggestedWordPressPluginsV1
    intent: List curated plugin suggestions
    question: What plugins are suggested for my website type?
  phrasing_ops: 12
  slug: hostinger-wordpress-plugins-api
- baseURL: https://developers.hostinger.com
  baseurl_source: declared
  description: Manage WordPress themes on your installations. This category includes endpoints for installing, activating, updating, listing, and deleting themes.
  name: 'Hostinger WordPress: Themes API'
  phrasing_intents:
  - id: hosting_activateWordPressThemeV1
    intent: Activate an installed WordPress theme
    question: How do I switch an existing WordPress site to a different theme?
  - id: hosting_deployWordPressThemeV1
    intent: Deploy a WordPress theme from an uploaded directory
    question: How do I upload my own theme folder and deploy it on a website?
  - id: hosting_installWordPressThemeV1
    intent: Install a WordPress theme
    question: How do I install a new theme on my WordPress site?
  - id: hosting_listInstalledWordPressThemesV1
    intent: List installed WordPress themes
    question: Which themes are installed on my WordPress site?
  - id: hosting_listWordPressThemesV1
    intent: List WordPress themes available to install
    question: What WordPress themes can I install on my site?
  - id: hosting_uninstallWordPressThemesV1
    intent: Uninstall WordPress themes
    question: How do I remove a theme I no longer use from my WordPress site?
  - id: hosting_updateWordPressThemesV1
    intent: Update installed WordPress themes
    question: How do I update my installed WordPress themes to the latest version?
  phrasing_ops: 7
  slug: hostinger-wordpress-themes-api
artifact_total: 165
asyncapis:
- description: ''
  name: Hostinger Webhooks
  slug: hostinger-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hostinger/capabilities/hostinger-capability-edges.yml
  title: Hostinger Business Capability Map
  type: CapabilityMap
  url: capabilities/hostinger-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hostinger/mcp/hostinger-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/hostinger-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hostinger/agentic-access/hostinger-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hostinger-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hostinger/rules/hostinger-rules.yml
  title: ''
  type: Spectral
  url: rules/hostinger-rules.yml
- group: design
  href: https://artifacts.apis.io/hostinger/json-ld/hostinger-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hostinger-context.jsonld
- group: design
  href: https://artifacts.apis.io/hostinger/vocabulary/hostinger-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hostinger-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hostinger/asyncapi/hostinger-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hostinger-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hostinger/data-model/hostinger-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hostinger-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hostinger/authentication/hostinger-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hostinger-authentication.yml
- group: design
  href: https://artifacts.apis.io/hostinger/errors/hostinger-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hostinger-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hostinger/conformance/hostinger-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hostinger-conformance.yml
- group: other
  href: https://artifacts.apis.io/hostinger/overlays/hostinger-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hostinger-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/hostinger/well-known/hostinger-statuspage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hostinger-statuspage-security.txt
- group: commercial
  href: https://artifacts.apis.io/hostinger/plans/hostinger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostinger-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hostinger/conventions/hostinger-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hostinger-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hostinger.com/
- group: auth
  title: ''
  type: Security
  url: https://www.hostinger.com/legal/responsible-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/hostinger/llms/hostinger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hostinger-llms.txt
- group: auth
  href: https://artifacts.apis.io/hostinger/well-known/hostinger-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hostinger-security.txt
- group: agent
  href: https://artifacts.apis.io/hostinger/well-known/hostinger-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hostinger-well-known.yml
- group: other
  href: https://artifacts.apis.io/hostinger/hosts/hostinger-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hostinger-hosts.yml
- group: other
  href: https://artifacts.apis.io/hostinger/vendors/hostinger-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hostinger-vendors.yml
- group: build
  href: https://artifacts.apis.io/hostinger/packages/hostinger-packages.yml
  title: ''
  type: SDKs
  url: packages/hostinger-packages.yml
- group: build
  href: https://artifacts.apis.io/hostinger/packages/hostinger-packages.yml
  title: ''
  type: Packages
  url: packages/hostinger-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.hostinger.com/templates/ai-coding/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hostinger.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hostinger.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://auth.hostinger.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hostinger
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hostinger.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hostinger.com/getting-started/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hostinger.com/api-reference/endpoints.md
- group: auth
  href: https://artifacts.apis.io/hostinger/security/hostinger-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hostinger-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hostinger/security/hostinger-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hostinger-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hostinger/security/hostinger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostinger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hostinger.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hostinger.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.hostinger.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://statuspage.hostinger.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hostinger.com/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.hostinger.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hostinger.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.hostinger.com/contact
- group: other
  href: https://artifacts.apis.io/hostinger/privacy/hostinger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hostinger-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hostinger/hostinger-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hostinger/api-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hostinger/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hostinger/hostinger-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hostinger/antigravity-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hostinger.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hostinger.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-27'
  detail: Documentation is available as HTML pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specification.
  evidence:
  - status: 200
    url: https://docs.hostinger.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Hostinger is a global web hosting provider offering shared hosting, cloud VPS, domain registration, and a suite of developer tools including an API, CLI, SDKs, and AI-driven services. It serves millions of customers worldwide, providing a control panel (hPanel) for managing websites, email, databases, and cloud resources, with 24/7 support and a 30‑day money‑back guarantee.
finops:
- has_sources: true
  method: derived
  name: Hostinger Finops
  primary_unit: subscription
  service_category: ''
  slug: hostinger-finops
  template: false
image: https://www.hostinger.com/og-image.png
json_schemas:
- name: AgencyHosting.V1.Datacenters.DatacenterCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-datacenters-datacenter-collection
- name: AgencyHosting.V1.Domains.ChangeDomainRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-domains-change-domain-request
- name: AgencyHosting.V1.Domains.DomainCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-domains-domain-collection
- name: AgencyHosting.V1.Domains.LinkDomainRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-domains-link-domain-request
- name: AgencyHosting.V1.Files.ImportArchiveRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-files-import-archive-request
- name: AgencyHosting.V1.Files.UploadUrlResource
  property_count: 3
  slug: hostinger-agency-hosting-v1-files-upload-url-resource
- name: AgencyHosting.V1.Orders.DiskUsageMetrics.MetricsResource
  property_count: 2
  slug: hostinger-agency-hosting-v1-orders-disk-usage-metrics-metrics-resource
- name: AgencyHosting.V1.Orders.OrderCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-orders-order-collection
- name: AgencyHosting.V1.Orders.ResourceUsageMetrics.MetricsResource
  property_count: 3
  slug: hostinger-agency-hosting-v1-orders-resource-usage-metrics-metrics-resource
- name: AgencyHosting.V1.Php.ExtensionCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-php-extension-collection
- name: AgencyHosting.V1.Php.OptionCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-php-option-collection
- name: AgencyHosting.V1.Php.UpdateExtensionsRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-php-update-extensions-request
- name: AgencyHosting.V1.Php.UpdateOptionsRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-php-update-options-request
- name: AgencyHosting.V1.Php.UpdateVersionRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-php-update-version-request
- name: AgencyHosting.V1.Php.VersionCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-php-version-collection
- name: AgencyHosting.V1.Setups.CreateSetupRequest
  property_count: 6
  slug: hostinger-agency-hosting-v1-setups-create-setup-request
- name: AgencyHosting.V1.Setups.WebsiteSetupResource
  property_count: 1
  slug: hostinger-agency-hosting-v1-setups-website-setup-resource
- name: AgencyHosting.V1.Setups.WebsiteSetupStatusResource
  property_count: 2
  slug: hostinger-agency-hosting-v1-setups-website-setup-status-resource
- name: AgencyHosting.V1.Ssl.SslStatusResource
  property_count: 3
  slug: hostinger-agency-hosting-v1-ssl-ssl-status-resource
- name: AgencyHosting.V1.Websites.BuildAssetsRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-websites-build-assets-request
- name: AgencyHosting.V1.Websites.CronJobs.CreateCronJobRequest
  property_count: 2
  slug: hostinger-agency-hosting-v1-websites-cron-jobs-create-cron-job-request
- name: AgencyHosting.V1.Websites.CronJobs.CronJobCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-websites-cron-jobs-cron-job-collection
- name: AgencyHosting.V1.Websites.CronJobs.CronJobResource
  property_count: 4
  slug: hostinger-agency-hosting-v1-websites-cron-jobs-cron-job-resource
- name: AgencyHosting.V1.Websites.Databases.CreateDatabaseRequest
  property_count: 3
  slug: hostinger-agency-hosting-v1-websites-databases-create-database-request
- name: AgencyHosting.V1.Websites.Databases.DatabaseCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-websites-databases-database-collection
- name: AgencyHosting.V1.Websites.Databases.DatabaseResource
  property_count: 3
  slug: hostinger-agency-hosting-v1-websites-databases-database-resource
- name: AgencyHosting.V1.Websites.Databases.DatabaseUserResource
  property_count: 3
  slug: hostinger-agency-hosting-v1-websites-databases-database-user-resource
- name: AgencyHosting.V1.Websites.Databases.Users.CreateDatabaseUserRequest
  property_count: 3
  slug: hostinger-agency-hosting-v1-websites-databases-users-create-database-user-request
- name: AgencyHosting.V1.Websites.WebsiteCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-websites-website-collection
- name: AgencyHosting.V1.Websites.WebsiteProcessCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-websites-website-process-collection
- name: AgencyHosting.V1.Websites.WebsiteResource
  property_count: 16
  slug: hostinger-agency-hosting-v1-websites-website-resource
- name: AgencyHosting.V1.WordPress.ChangeVersionRequest
  property_count: 1
  slug: hostinger-agency-hosting-v1-word-press-change-version-request
- name: AgencyHosting.V1.WordPress.SettingsResource
  property_count: 4
  slug: hostinger-agency-hosting-v1-word-press-settings-resource
- name: AgencyHosting.V1.WordPress.VersionCollection
  property_count: 0
  slug: hostinger-agency-hosting-v1-word-press-version-collection
- name: AgentReadiness.V1.Checks.CheckCollection
  property_count: 0
  slug: hostinger-agent-readiness-v1-checks-check-collection
- name: AgentReadiness.V1.Scans.RunScanRequest
  property_count: 1
  slug: hostinger-agent-readiness-v1-scans-run-scan-request
- name: AgentReadiness.V1.Scans.ScanResource
  property_count: 11
  slug: hostinger-agent-readiness-v1-scans-scan-resource
- name: Billing.V1.Catalog.CatalogItemCollection
  property_count: 0
  slug: hostinger-billing-v1-catalog-catalog-item-collection
- name: Billing.V1.Order.OrderResource
  property_count: 9
  slug: hostinger-billing-v1-order-order-resource
- name: Billing.V1.Order.PaymentProcessingResource
  property_count: 4
  slug: hostinger-billing-v1-order-payment-processing-resource
- name: Billing.V1.Order.PurchaseRequest
  property_count: 3
  slug: hostinger-billing-v1-order-purchase-request
- name: Billing.V1.PaymentMethod.PaymentMethodCollection
  property_count: 0
  slug: hostinger-billing-v1-payment-method-payment-method-collection
- name: Billing.V1.Subscription.Renewal.RenewRequest
  property_count: 2
  slug: hostinger-billing-v1-subscription-renewal-renew-request
- name: Billing.V1.Subscription.SubscriptionCollection
  property_count: 0
  slug: hostinger-billing-v1-subscription-subscription-collection
- name: Billing.V1.Subscription.SubscriptionResource
  property_count: 12
  slug: hostinger-billing-v1-subscription-subscription-resource
- name: Common.Schema.PaginationMetaSchema
  property_count: 3
  slug: hostinger-common-schema-pagination-meta-schema
- name: Common.SuccessEmptyResource
  property_count: 1
  slug: hostinger-common-success-empty-resource
- name: DNS.V1.Snapshot.SnapshotCollection
  property_count: 0
  slug: hostinger-dns-v1-snapshot-snapshot-collection
- name: DNS.V1.Snapshot.SnapshotWithContentResource
  property_count: 4
  slug: hostinger-dns-v1-snapshot-snapshot-with-content-resource
- name: DNS.V1.Zone.DestroyRequest
  property_count: 1
  slug: hostinger-dns-v1-zone-destroy-request
- name: DNS.V1.Zone.RecordCollection
  property_count: 0
  slug: hostinger-dns-v1-zone-record-collection
- name: DNS.V1.Zone.ResetRequest
  property_count: 3
  slug: hostinger-dns-v1-zone-reset-request
- name: DNS.V1.Zone.UpdateRequest
  property_count: 2
  slug: hostinger-dns-v1-zone-update-request
- name: DomainAccessVerifier.V2.Verifications.ActiveVerificationsCollection
  property_count: 1
  slug: hostinger-domain-access-verifier-v2-verifications-active-verifications-collection
- name: DomainAccessVerifier.V2.Verifications.ListRequest
  property_count: 1
  slug: hostinger-domain-access-verifier-v2-verifications-list-request
- name: Domains.V1.Availability.AlternativeCollection
  property_count: 0
  slug: hostinger-domains-v1-availability-alternative-collection
- name: Domains.V1.Availability.AlternativesFromDescriptionRequest
  property_count: 2
  slug: hostinger-domains-v1-availability-alternatives-from-description-request
- name: Domains.V1.Availability.AlternativesFromDomainRequest
  property_count: 2
  slug: hostinger-domains-v1-availability-alternatives-from-domain-request
- name: Domains.V1.Availability.AvailabilityCollection
  property_count: 0
  slug: hostinger-domains-v1-availability-availability-collection
- name: Domains.V1.Availability.AvailabilityRequest
  property_count: 3
  slug: hostinger-domains-v1-availability-availability-request
jsonld:
- class_count: 120
  name: Hostinger Context
  property_count: 236
  slug: hostinger-context
layout: provider
modified: '2026-10-26'
name: Hostinger
nav: Providers
network: true
overview: 'Hostinger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 95 APIs, including Agency Hosting: Cache API, Agency Hosting: Cron Jobs API, Agency Hosting: Databases API, and 92 more. Tagged areas include Company, Hosting, Cloud, and Domains.


  The Hostinger catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hostinger''s developer surface includes authentication, sandbox, changelog, getting-started guide, API reference, documentation, engineering blog, and 44 more developer resources.'
plans:
- name: Hostinger Plans Pricing
  plan_count: 3
  slug: hostinger-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Hostinger API Rules
  rule_count: 64
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 9
  slug: hostinger-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.86
  coverage:
    artifact_dirs: 36
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 76.0
    discoverability: 70.0
    operational_transparency: 54.8
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 94
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/hostinger/hostinger-2026-11-03T133456.png
security:
- kind: authentication
  name: Hostinger Authentication
  slug: hostinger-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hostinger Domain Security
  slug: hostinger-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hostinger Vulnerability Disclosure
  slug: hostinger-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Hostinger Trust Center
  slug: hostinger-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: hostinger
tags:
- Company
- Hosting
- Cloud
- Domains
website: https://www.hostinger.com/
---
