---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 0
  name: Lob Agentic Access
  operation_count: 127
  slug: lob-agentic-access
  summary_line: 127 operations · 75 acting
api_count: 2
apis:
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Accounts API from Lob — 1 operation(s) for accounts.
  name: Lob Accounts API
  phrasing_intents:
  - id: get_lob_credits_balance
    intent: Check my Lob Credits balance
    question: How many Lob Credits do I have left on my account?
  phrasing_ops: 1
  slug: lob-accounts-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: To add an address to your address book, you create a new address object. You can retrieve and delete individual addresses as well as get a list of addresses. Addresses are identified by a unique rando
  name: Lob Addresses API
  phrasing_intents:
  - id: addresses_list
    intent: List my saved mailing addresses
    question: Where can I see all the addresses I've saved in my address book?
  - id: address_create
    intent: Save a new mailing address
    question: How do I add a customer's address to my address book?
  - id: address_retrieve
    intent: Look up a saved address
    question: How do I pull up the details of one address I saved?
  - id: address_delete
    intent: Delete a saved address
    question: How do I remove an old address from my address book?
  phrasing_ops: 4
  slug: lob-addresses-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Bank Accounts API from Lob — 1 operation(s) for bank accounts.
  name: Lob Bank  Accounts API
  phrasing_intents:
  - id: bank_accounts_list
    intent: List my bank accounts for checks
    question: Which bank accounts have I set up for mailing checks?
  - id: bank_account_create
    intent: Add a bank account for sending checks
    question: How do I add a business bank account so I can mail checks?
  phrasing_ops: 2
  slug: lob-bank-accounts-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Bank_id API from Lob — 2 operation(s) for bank_id.
  name: Lob Bank_id API
  phrasing_intents:
  - id: bank_account_verify
    intent: Verify a bank account with micro-deposits
    question: How do I confirm my bank account so I can start sending checks?
  - id: bank_account_retrieve
    intent: View a bank account's details
    question: How do I check whether a specific bank account has been verified?
  - id: bank_account_delete
    intent: Permanently remove a bank account
    question: How do I remove a bank account I no longer use for checks?
  phrasing_ops: 3
  slug: lob-bank-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Bg_id API from Lob — 1 operation(s) for bg_id.
  name: Lob Bg_id API
  phrasing_intents:
  - id: billing_group_retrieve
    intent: View a billing group
    question: How do I see the details of one billing group?
  - id: billing_group_update
    intent: Rename or redescribe a billing group
    question: How do I rename an existing billing group?
  phrasing_ops: 2
  slug: lob-bg-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Billing Groups API from Lob — 1 operation(s) for billing groups.
  name: Lob Billing  Groups API
  phrasing_intents:
  - id: billing_groups_list
    intent: List my billing groups
    question: Which billing groups have I set up to split mailing costs?
  - id: billing_group_create
    intent: Create a billing group
    question: How do I set up a billing group so each department's mail is billed separately?
  phrasing_ops: 2
  slug: lob-billing-groups-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Booklet_id API from Lob — 1 operation(s) for booklet_id.
  name: Lob Booklet_id API
  phrasing_intents:
  - id: booklet_retrieve
    intent: Check on a booklet mailing
    question: How do I see the status of a booklet I sent?
  - id: booklet_delete
    intent: Cancel a booklet before it mails
    question: Can I stop a booklet from being printed and mailed?
  phrasing_ops: 2
  slug: lob-booklet-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Booklets API from Lob — 1 operation(s) for booklets.
  name: Lob Booklets API
  phrasing_intents:
  - id: booklets_list
    intent: List my booklet mailings
    question: Where can I see all the booklets I've sent?
  - id: booklet_create
    intent: Mail a booklet
    question: How do I print and mail a multi-page booklet to a customer?
  phrasing_ops: 2
  slug: lob-booklets-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Buckslip_id API from Lob — 2 operation(s) for buckslip_id.
  name: Lob Buckslip_id API
  phrasing_intents:
  - id: buckslip_retrieve
    intent: View a buckslip insert
    question: How do I look up one of my buckslip inserts?
  - id: buckslip_update
    intent: Change a buckslip's reorder settings
    question: Can I turn on automatic reordering for a buckslip?
  - id: buckslip_delete
    intent: Delete a buckslip insert
    question: How do I get rid of a buckslip design I no longer use?
  - id: buckslip_orders_retrieve
    intent: See print orders for a buckslip
    question: How do I see how many of a buckslip I've ordered?
  - id: buckslip_order_create
    intent: Order more buckslip prints
    question: How do I order a new print run of a buckslip?
  phrasing_ops: 5
  slug: lob-buckslip-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: 'The Buckslips endpoint allows you to easily create buckslips that can later be used as add-ons for Letters Campaigns. Note that a Letter Campaign with Buckslip add-on requires a minimum send quantity '
  name: Lob Buckslips API
  phrasing_intents:
  - id: buckslips_list
    intent: List my buckslip inserts
    question: Which buckslip inserts do I have set up?
  - id: buckslip_create
    intent: Create a buckslip insert
    question: How do I create a promotional insert to tuck into my letters?
  phrasing_ops: 2
  slug: lob-buckslips-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Bulk API from Lob — 2 operation(s) for bulk.
  name: Lob Bulk API
  phrasing_intents:
  - id: bulk_us_verifications
    intent: Verify a batch of US addresses
    question: How do I clean up a whole list of US addresses at once?
  - id: bulk_intl_verifications
    intent: Verify a batch of international addresses
    question: How do I check a list of overseas addresses all at once?
  phrasing_ops: 2
  slug: lob-bulk-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The campaigns endpoint allows you to create and view campaigns that can be used to send multiple letters or postcards. The API provides endpoints for creating campaigns, updating campaigns, retrieving
  name: Lob Campaigns API
  phrasing_intents:
  - id: campaigns_list
    intent: List my mail campaigns
    question: Where can I see all the direct mail campaigns I've created?
  - id: campaign_create
    intent: Create a direct mail campaign
    question: How do I set up a new direct mail campaign?
  - id: campaign_retrieve
    intent: View a campaign's details
    question: How do I look at the settings of one campaign?
  - id: campaign_update
    intent: Change a campaign's settings
    question: Can I change the send date of a campaign I already created?
  - id: campaign_delete
    intent: Delete a campaign
    question: How do I delete a campaign I don't need anymore?
  - id: campaign_send
    intent: Send a campaign out
    question: How do I launch a campaign once it's ready?
  phrasing_ops: 6
  slug: lob-campaigns-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The cards endpoint allows you to easily create cards that can later be affixed to Letters. The API provides endpoints for creating cards, retrieving individual cards, creating card orders, and retriev
  name: Lob Cards API
  phrasing_intents:
  - id: cards_list
    intent: List my card inserts
    question: Which printed cards do I have set up to include with letters?
  - id: card_create
    intent: Create a card insert
    question: How do I design a card to attach to my letters?
  - id: card_retrieve
    intent: View a card insert
    question: How do I look up one of my cards?
  - id: card_update
    intent: Change a card's reorder settings
    question: Can I turn on automatic reordering for a card?
  - id: card_delete
    intent: Delete a card insert
    question: How do I get rid of a card design I no longer use?
  - id: card_orders_retrieve
    intent: See print orders for a card
    question: How do I see how many of a card I've ordered?
  - id: card_order_create
    intent: Order more card prints
    question: How do I order a new print run of a card?
  phrasing_ops: 7
  slug: lob-cards-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: Checks allow you to send payments via physical checks. The API provides endpoints for creating checks, retrieving individual checks, canceling checks, and retrieving a list of checks. <div class="back
  name: Lob Checks API
  phrasing_intents:
  - id: checks_list
    intent: List the checks I've mailed
    question: Where can I see all the checks I've sent?
  - id: check_create
    intent: Mail a paper check
    question: How do I print and mail a check to a vendor?
  - id: check_retrieve
    intent: Check on a mailed check
    question: How do I see the status of a check I sent?
  - id: check_cancel
    intent: Cancel a check before it mails
    question: Can I stop a check from being printed and mailed?
  phrasing_ops: 4
  slug: lob-checks-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The creatives endpoint allows you to create and view creatives. Creatives are used to create reusable letter and postcard templates. The API provides endpoints for creating creatives, updating creativ
  name: Lob Creatives API
  phrasing_intents:
  - id: creative_create
    intent: Create a campaign creative
    question: How do I add the mail piece design for my campaign?
  phrasing_ops: 1
  slug: lob-creatives-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Crv_id API from Lob — 1 operation(s) for crv_id.
  name: Lob Crv_id API
  phrasing_intents:
  - id: creative_retrieve
    intent: View a campaign creative
    question: How do I look at a creative I made for a campaign?
  - id: creative_update
    intent: Change a campaign creative
    question: Can I change the return address on a creative?
  phrasing_ops: 2
  slug: lob-crv-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Domains API from Lob — 2 operation(s) for domains.
  name: Lob Domains API
  phrasing_intents:
  - id: domain_get
    intent: View a custom short-link domain
    question: How do I see the details of one of my short-link domains?
  - id: domain_delete
    intent: Delete a custom short-link domain
    question: How do I remove a custom domain I used for short links?
  - id: domain_create
    intent: Add a custom domain for short links
    question: How do I use my own domain for the short links on my mail?
  - id: domain_list
    intent: List my custom short-link domains
    question: Which custom domains have I set up for short links?
  phrasing_ops: 4
  slug: lob-domains-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Exports API from Lob — 2 operation(s) for exports.
  name: Lob Exports API
  phrasing_intents:
  - id: upload_export_create
    intent: Export failed records from an upload
    question: How do I find out which rows in my mailing list could not be created?
  - id: export_retrieve
    intent: Check on an upload export
    question: How do I get the results of an export I started?
  phrasing_ops: 2
  slug: lob-exports-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Files API from Lob — 1 operation(s) for files.
  name: Lob Files API
  phrasing_intents:
  - id: upload_file
    intent: Attach an audience file to an upload
    question: How do I upload my mailing list spreadsheet for a campaign?
  phrasing_ops: 1
  slug: lob-files-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Identity Validation API from Lob — 1 operation(s) for identity validation.
  name: Lob Identity  Validation API
  phrasing_intents:
  - id: identity_validation
    intent: Check a name matches an address
    question: How can I tell if a person's name actually belongs at an address?
  phrasing_ops: 1
  slug: lob-identity-validation-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Informed Delivery Campaign API from Lob — 1 operation(s) for informed delivery campaign.
  name: Lob Informed  Delivery  Campaign API
  phrasing_intents:
  - id: informed_delivery_campaign_list
    intent: List my Informed Delivery campaigns
    question: Which USPS Informed Delivery campaigns have I set up?
  - id: informed_delivery_campaign_create
    intent: Create an Informed Delivery campaign
    question: How do I start a USPS Informed Delivery campaign?
  phrasing_ops: 2
  slug: lob-informed-delivery-campaign-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Intl Verifications API from Lob — 2 operation(s) for intl verifications.
  name: Lob Intl  Verifications API
  phrasing_intents:
  - id: bulk_intl_verifications
    intent: Verify a batch of international addresses
    question: How do I check a list of overseas addresses all at once?
  - id: intl_verification
    intent: Verify one international address
    question: How do I check if a single overseas address is valid?
  phrasing_ops: 2
  slug: lob-intl-verifications-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The letters endpoint allows you to easily print and mail letters. The API provides endpoints for creating letters, retrieving individual letters, canceling letters, and retrieving a list of letters. <
  name: Lob Letters API
  phrasing_intents:
  - id: letters_list
    intent: List the letters I've mailed
    question: Where can I see all the letters I've sent?
  - id: letter_create
    intent: Mail a letter
    question: How do I print and mail a letter to a customer?
  phrasing_ops: 2
  slug: lob-letters-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Links API from Lob — 2 operation(s) for links.
  name: Lob Links API
  phrasing_intents:
  - id: links_get
    intent: View a short link
    question: How do I see where one of my short links points?
  - id: link_update
    intent: Change where a short link goes
    question: Can I point an existing short link to a new web page?
  - id: links_delete
    intent: Delete a short link
    question: How do I remove a short link I no longer need?
  - id: link_create
    intent: Shorten a web address
    question: How do I turn a long URL into a short link for my mailers?
  - id: links_list
    intent: List my short links
    question: Where can I see all the short links I've made?
  phrasing_ops: 5
  slug: lob-links-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Ltr_id API from Lob — 1 operation(s) for ltr_id.
  name: Lob Ltr_id API
  phrasing_intents:
  - id: letter_retrieve
    intent: Check on a mailed letter
    question: How do I see the status of a letter I sent?
  - id: letter_cancel
    intent: Cancel a letter before it mails
    question: Can I stop a letter from being printed and mailed?
  phrasing_ops: 2
  slug: lob-ltr-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Orders API from Lob — 2 operation(s) for orders.
  name: Lob Orders API
  phrasing_intents:
  - id: buckslip_orders_retrieve
    intent: See print orders for a buckslip
    question: How do I see how many of a buckslip I've ordered?
  - id: buckslip_order_create
    intent: Order more buckslip prints
    question: How do I order a new print run of a buckslip?
  - id: card_orders_retrieve
    intent: See print orders for a card
    question: How do I see how many of a card I've ordered?
  - id: card_order_create
    intent: Order more card prints
    question: How do I order a new print run of a card?
  phrasing_ops: 4
  slug: lob-orders-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: 'The postcards endpoint allows you to easily print and mail postcards. The API provides endpoints for creating postcards, retrieving individual postcards, canceling postcards, and retrieving a list of '
  name: Lob Postcards API
  phrasing_intents:
  - id: postcards_list
    intent: List the postcards I've mailed
    question: Where can I see all the postcards I've sent?
  - id: postcard_create
    intent: Mail a postcard
    question: How do I send a postcard to a customer?
  phrasing_ops: 2
  slug: lob-postcards-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Psc_id API from Lob — 1 operation(s) for psc_id.
  name: Lob Psc_id API
  phrasing_intents:
  - id: postcard_retrieve
    intent: Check on a mailed postcard
    question: How do I see the status of a postcard I sent?
  - id: postcard_delete
    intent: Cancel a postcard before it mails
    question: Can I stop a postcard from being printed and mailed?
  phrasing_ops: 2
  slug: lob-psc-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Reports API from Lob — 1 operation(s) for reports.
  name: Lob Reports API
  phrasing_intents:
  - id: report_retrieve
    intent: See row-by-row results of an upload
    question: How do I see which rows of my mailing list succeeded or failed?
  phrasing_ops: 1
  slug: lob-reports-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Reverse Geocode Lookups API from Lob — 1 operation(s) for reverse geocode lookups.
  name: Lob Reverse  Geocode  Lookups API
  phrasing_intents:
  - id: reverse_geocode_lookup
    intent: Find addresses near a map location
    question: How do I find the nearest US addresses to a GPS coordinate?
  phrasing_ops: 1
  slug: lob-reverse-geocode-lookups-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Self Mailers API from Lob — 1 operation(s) for self mailers.
  name: Lob Self  Mailers API
  phrasing_intents:
  - id: self_mailers_list
    intent: List the self-mailers I've sent
    question: Where can I see all the self-mailers I've sent?
  - id: self_mailer_create
    intent: Mail a folded self-mailer
    question: How do I send a folded self-mailer to a customer?
  phrasing_ops: 2
  slug: lob-self-mailers-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Send API from Lob — 1 operation(s) for send.
  name: Lob Send API
  phrasing_intents:
  - id: campaign_send
    intent: Send a campaign out
    question: How do I launch a campaign once it's ready?
  phrasing_ops: 1
  slug: lob-send-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Sfm_id API from Lob — 1 operation(s) for sfm_id.
  name: Lob Sfm_id API
  phrasing_intents:
  - id: self_mailer_retrieve
    intent: Check on a mailed self-mailer
    question: How do I see the status of a self-mailer I sent?
  - id: self_mailer_delete
    intent: Cancel a self-mailer before it mails
    question: Can I stop a self-mailer from being printed and mailed?
  phrasing_ops: 2
  slug: lob-sfm-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Snap_pack_id API from Lob — 1 operation(s) for snap_pack_id.
  name: Lob Snap_pack_id API
  phrasing_intents:
  - id: snap_pack_retrieve
    intent: Check on a snap pack mailing
    question: How do I see the status of a snap pack I sent?
  - id: snap_pack_delete
    intent: Cancel a snap pack before it mails
    question: Can I stop a snap pack from being printed and mailed?
  phrasing_ops: 2
  slug: lob-snap-pack-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Snap Packs API from Lob — 1 operation(s) for snap packs.
  name: Lob Snap  Packs API
  phrasing_intents:
  - id: snap_packs_list
    intent: List the snap packs I've sent
    question: Where can I see all the snap packs I've sent?
  - id: snap_pack_create
    intent: Mail a snap pack
    question: How do I send a sealed snap pack mailer to a customer?
  phrasing_ops: 2
  slug: lob-snap-packs-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Template Versions API from Lob — 1 operation(s) for template versions.
  name: Lob Template  Versions API
  phrasing_intents:
  - id: template_version_retrieve
    intent: View one version of a template
    question: How do I look at an older version of a mail template?
  - id: template_version_update
    intent: Edit a template version's details
    question: Can I change the description of one template version?
  - id: template_version_delete
    intent: Delete a template version
    question: How do I delete an old version of a template?
  phrasing_ops: 3
  slug: lob-template-versions-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: These API endpoints allow you to create, retrieve, update and delete reusable HTML templates for use with the Print & Mail API. <div class="back-to-top" ><a href="#" onclick="toTopLink()">back to top<
  name: Lob Templates API
  phrasing_intents:
  - id: template_version_retrieve
    intent: View one version of a template
    question: How do I look at an older version of a mail template?
  - id: template_version_update
    intent: Edit a template version's details
    question: Can I change the description of one template version?
  - id: template_version_delete
    intent: Delete a template version
    question: How do I delete an old version of a template?
  - id: template_versions_list
    intent: List a template's versions
    question: How do I see every version saved for a template?
  - id: create_template_version
    intent: Save a new version of a template
    question: How do I update the HTML design of an existing template?
  - id: template_retrieve
    intent: View a mail template
    question: How do I look up one of my saved mail templates?
  - id: template_update
    intent: Switch a template's published version
    question: How do I make a different version the live one for a template?
  - id: template_delete
    intent: Delete a mail template
    question: How do I delete a template and all its versions?
  phrasing_ops: 10
  slug: lob-templates-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The U S Autocompletions API from Lob — 1 operation(s) for u s autocompletions.
  name: Lob U S  Autocompletions API
  phrasing_intents:
  - id: autocompletion
    intent: Suggest US addresses as I type
    question: How do I get address suggestions from a partial street address?
  phrasing_ops: 1
  slug: lob-u-s-autocompletions-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The U S Verifications API from Lob — 2 operation(s) for u s verifications.
  name: Lob U S  Verifications API
  phrasing_intents:
  - id: bulk_us_verifications
    intent: Verify a batch of US addresses
    question: How do I clean up a whole list of US addresses at once?
  - id: us_verification
    intent: Verify one US address
    question: How do I check if a single US address is deliverable?
  phrasing_ops: 2
  slug: lob-u-s-verifications-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The uploads endpoint allows you to upload audience files that are then associated with a given campaign. At this time, only CSV files are allowed. The API provides endpoints for creating uploads, uplo
  name: Lob Uploads API
  phrasing_intents:
  - id: uploads_list
    intent: List my campaign audience uploads
    question: Where can I see the mailing lists I've uploaded?
  - id: upload_create
    intent: Start an audience upload for a campaign
    question: How do I start adding a mailing list to a campaign?
  - id: upload_retrieve
    intent: Check on an audience upload
    question: How do I see the status of a mailing list I uploaded?
  - id: upload_update
    intent: Change an upload's column mapping
    question: Can I fix how my spreadsheet columns map to address fields after uploading?
  - id: upload_delete
    intent: Delete an audience upload
    question: How do I remove a mailing list upload I made by mistake?
  - id: upload_file
    intent: Attach an audience file to an upload
    question: How do I upload my mailing list spreadsheet for a campaign?
  - id: upload_export_create
    intent: Export failed records from an upload
    question: How do I find out which rows in my mailing list could not be created?
  - id: report_retrieve
    intent: See row-by-row results of an upload
    question: How do I see which rows of my mailing list succeeded or failed?
  phrasing_ops: 9
  slug: lob-uploads-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Usps_campaign_id API from Lob — 1 operation(s) for usps_campaign_id.
  name: Lob Usps_campaign_id API
  phrasing_intents:
  - id: informed_delivery_campaign_retrieve
    intent: View an Informed Delivery campaign
    question: How do I check on one of my Informed Delivery campaigns?
  - id: informed_delivery_campaign_update
    intent: Change an Informed Delivery campaign's status
    question: Can I change the status of an Informed Delivery campaign?
  phrasing_ops: 2
  slug: lob-usps-campaign-id-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Verify API from Lob — 1 operation(s) for verify.
  name: Lob Verify API
  phrasing_intents:
  - id: bank_account_verify
    intent: Verify a bank account with micro-deposits
    question: How do I confirm my bank account so I can start sending checks?
  phrasing_ops: 1
  slug: lob-verify-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Versions API from Lob — 2 operation(s) for versions.
  name: Lob Versions API
  phrasing_intents:
  - id: template_version_retrieve
    intent: View one version of a template
    question: How do I look at an older version of a mail template?
  - id: template_version_update
    intent: Edit a template version's details
    question: Can I change the description of one template version?
  - id: template_version_delete
    intent: Delete a template version
    question: How do I delete an old version of a template?
  - id: template_versions_list
    intent: List a template's versions
    question: How do I see every version saved for a template?
  - id: create_template_version
    intent: Save a new version of a template
    question: How do I update the HTML design of an existing template?
  phrasing_ops: 5
  slug: lob-versions-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Zip Lookups API from Lob — 1 operation(s) for zip lookups.
  name: Lob Zip  Lookups API
  phrasing_intents:
  - id: zip_lookup
    intent: Look up a ZIP code
    question: Which cities and state does a ZIP code belong to?
  phrasing_ops: 1
  slug: lob-zip-lookups-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Events API from Lob — 0 operation(s) for events.
  name: Lob Events API
  slug: lob-events-api
- baseURL: https://api.lob.com/v1
  baseurl_source: spec
  description: The Tracking Events API from Lob — 0 operation(s) for tracking events.
  name: Lob Tracking Events API
  slug: lob-tracking-events-api
- baseURL: https://api.lob.com/v1
  baseurl_source: declared
  description: The QR Codes API from Lob, for qr codes.
  name: Lob QR Codes API
  phrasing_intents:
  - id: qr_codes_list
    intent: See QR code scan activity
    question: How do I see which QR codes on my mail have been scanned?
  phrasing_ops: 1
  slug: lob-qr-codes-api
- baseURL: https://api.lob.com/v1
  baseurl_source: declared
  description: The URL Shortener API from Lob, for url shortener.
  name: Lob URL Shortener API
  phrasing_intents:
  - id: domain_get
    intent: View a custom short-link domain
    question: How do I see the details of one of my short-link domains?
  - id: domain_delete
    intent: Delete a custom short-link domain
    question: How do I remove a custom domain I used for short links?
  - id: links_get
    intent: View a short link
    question: How do I see where one of my short links points?
  - id: link_update
    intent: Change where a short link goes
    question: Can I point an existing short link to a new web page?
  - id: links_delete
    intent: Delete a short link
    question: How do I remove a short link I no longer need?
  phrasing_ops: 5
  slug: lob-url-shortener-api
artifact_total: 180
asyncapis:
- description: ''
  name: Lob Webhooks
  slug: lob-webhooks
collections:
- collection_type: open
  name: Lob Accounts API
  slug: open-lob-accounts-api
- collection_type: open
  name: Lob Addresses API
  slug: open-lob-addresses-api
- collection_type: open
  name: Lob Bank  Accounts API
  slug: open-lob-bank-accounts-api
- collection_type: open
  name: Lob Bank_id API
  slug: open-lob-bank-id-api
- collection_type: open
  name: Lob Bg_id API
  slug: open-lob-bg-id-api
- collection_type: open
  name: Lob Billing  Groups API
  slug: open-lob-billing-groups-api
- collection_type: open
  name: Lob Booklet_id API
  slug: open-lob-booklet-id-api
- collection_type: open
  name: Lob Booklets API
  slug: open-lob-booklets-api
- collection_type: open
  name: Lob Buckslip_id API
  slug: open-lob-buckslip-id-api
- collection_type: open
  name: Lob Buckslips API
  slug: open-lob-buckslips-api
- collection_type: open
  name: Lob Bulk API
  slug: open-lob-bulk-api
- collection_type: open
  name: Lob Campaigns API
  slug: open-lob-campaigns-api
- collection_type: open
  name: Lob Cards API
  slug: open-lob-cards-api
- collection_type: open
  name: Lob Checks API
  slug: open-lob-checks-api
- collection_type: open
  name: Lob Creatives API
  slug: open-lob-creatives-api
- collection_type: open
  name: Lob Crv_id API
  slug: open-lob-crv-id-api
- collection_type: open
  name: Lob Domains API
  slug: open-lob-domains-api
- collection_type: open
  name: Lob Exports API
  slug: open-lob-exports-api
- collection_type: open
  name: Lob Files API
  slug: open-lob-files-api
- collection_type: open
  name: Lob Identity  Validation API
  slug: open-lob-identity-validation-api
- collection_type: open
  name: Lob Informed  Delivery  Campaign API
  slug: open-lob-informed-delivery-campaign-api
- collection_type: open
  name: Lob Intl  Verifications API
  slug: open-lob-intl-verifications-api
- collection_type: open
  name: Lob Letters API
  slug: open-lob-letters-api
- collection_type: open
  name: Lob Links API
  slug: open-lob-links-api
- collection_type: open
  name: Lob Ltr_id API
  slug: open-lob-ltr-id-api
- collection_type: open
  name: Lob Orders API
  slug: open-lob-orders-api
- collection_type: open
  name: Lob Postcards API
  slug: open-lob-postcards-api
- collection_type: open
  name: Lob Psc_id API
  slug: open-lob-psc-id-api
- collection_type: open
  name: Lob Q R  Codes API
  slug: open-lob-q-r-codes-api
- collection_type: open
  name: Lob Reports API
  slug: open-lob-reports-api
- collection_type: open
  name: Lob Reverse  Geocode  Lookups API
  slug: open-lob-reverse-geocode-lookups-api
- collection_type: open
  name: Lob Self  Mailers API
  slug: open-lob-self-mailers-api
- collection_type: open
  name: Lob Send API
  slug: open-lob-send-api
- collection_type: open
  name: Lob Sfm_id API
  slug: open-lob-sfm-id-api
- collection_type: open
  name: Lob Snap_pack_id API
  slug: open-lob-snap-pack-id-api
- collection_type: open
  name: Lob Snap  Packs API
  slug: open-lob-snap-packs-api
- collection_type: open
  name: Lob Template  Versions API
  slug: open-lob-template-versions-api
- collection_type: open
  name: Lob Templates API
  slug: open-lob-templates-api
- collection_type: open
  name: Lob U R L  Shortener API
  slug: open-lob-u-r-l-shortener-api
- collection_type: open
  name: Lob U S  Autocompletions API
  slug: open-lob-u-s-autocompletions-api
- collection_type: open
  name: Lob U S  Verifications API
  slug: open-lob-u-s-verifications-api
- collection_type: open
  name: Lob Uploads API
  slug: open-lob-uploads-api
- collection_type: open
  name: Lob Usps_campaign_id API
  slug: open-lob-usps-campaign-id-api
- collection_type: open
  name: Lob Verify API
  slug: open-lob-verify-api
- collection_type: open
  name: Lob Versions API
  slug: open-lob-versions-api
- collection_type: open
  name: Lob Zip  Lookups API
  slug: open-lob-zip-lookups-api
common:
- group: agent
  href: https://artifacts.apis.io/lob/agentic-access/lob-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lob-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lob/rate-limits/lob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lob-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lob/rules/lob-lob-openapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lob-lob-openapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lob/json-ld/lob-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lob-context.jsonld
- group: design
  href: https://artifacts.apis.io/lob/vocabulary/lob-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lob-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lob/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lob/asyncapi/lob-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lob-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lob/data-model/lob-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lob-data-model.yml
- group: design
  href: https://artifacts.apis.io/lob/conventions/lob-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lob-conventions.yml
- group: design
  href: https://artifacts.apis.io/lob/conventions/lob-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lob-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.lob.com/security
- group: auth
  href: https://artifacts.apis.io/lob/authentication/lob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lob-authentication.yml
- group: design
  href: https://artifacts.apis.io/lob/errors/lob-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lob-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lob/conformance/lob-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lob-conformance.yml
- group: other
  href: https://artifacts.apis.io/lob/overlays/lob-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lob-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lob/llms/lob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lob-llms.txt
- group: agent
  href: https://artifacts.apis.io/lob/well-known/lob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lob-well-known.yml
- group: other
  href: https://artifacts.apis.io/lob/hosts/lob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lob-hosts.yml
- group: build
  href: https://artifacts.apis.io/lob/integrations/lob-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lob-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lob/vendors/lob-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lob-vendors.yml
- group: build
  href: https://artifacts.apis.io/lob/packages/lob-packages.yml
  title: ''
  type: Packages
  url: packages/lob-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lob.com
- group: auth
  title: ''
  type: Security
  url: https://www.lob.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.lob.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.lob.com/log-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lob.com/developers
- group: commercial
  href: https://artifacts.apis.io/lob/plans/lob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lob-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/lob/finops/lob-finops.yml
  title: ''
  type: FinOps
  url: finops/lob-finops.yml
- group: other
  href: https://artifacts.apis.io/lob/capabilities/lob-capability-edges.yml
  title: Lob Business Capability Map
  type: CapabilityMap
  url: capabilities/lob-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lob/security/lob-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lob-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lob/security/lob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lob-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lob
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lob
- group: auth
  title: ''
  type: Authentication
  url: https://docs.lob.com/#tag/Authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lob.com/#tag/Getting-Started
- group: build
  title: ''
  type: SDKs
  url: https://docs.lob.com/#tag/SDKs-and-Tools
- group: design
  title: ''
  type: Webhooks
  url: https://docs.lob.com/#tag/Webhooks
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.lob.com/#tag/Errors
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.lob.com/#tag/Rate-Limiting
- group: other
  title: ''
  type: BetaProgram
  url: https://docs.lob.com/#tag/Beta-Program
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lob.com/#tag/Versioning-and-Changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lob.com/pricing
- group: other
  title: ''
  type: CaseStudies
  url: https://www.lob.com/case-studies
- group: operate
  title: ''
  type: Support
  url: https://help.lob.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lob.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lob.com/terms
- group: company
  title: ''
  type: Blog
  url: https://www.lob.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.lob.com
- group: build
  title: ''
  type: Integrations
  url: https://www.lob.com/integrations
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/lob/lob-openapi/blob/3d9baefb710ae474cae38d6d5b3a28bea5859944/.spectral.yml
- group: commercial
  href: https://artifacts.apis.io/lob/terms/lob-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lob-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lob/privacy/lob-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lob-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lob/compliance/lob-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lob-compliance.yml
- group: other
  href: https://artifacts.apis.io/lob/eligibility/lob-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lob-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lob/ai-preferences/lob-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lob-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lob/data-license/lob-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lob-data-license.yml
created: '2024-07-02'
description: Lob is a comprehensive direct‑mail automation platform that enables businesses to design, personalize, and dispatch physical mail pieces at scale. Through a robust API and web interface, Lob integrates with CRM and marketing systems, handling address verification, printing, postage, and tracking. It offers analytics, template management, and compliance tools, helping enterprises replace manual mailing processes with a programmable, cost‑effective solution for letters, postcards, checks, and more. The company’s website highlights its focus on secure, HIPAA‑compliant direct mail solutions for healthcare, financial services, and retail, emphasizing modern postal IQ, production tracking, and a no‑code design suite for marketers. Lob’s platform also provides detailed security features, privacy policies, and modern slavery statements, reflecting a commitment to regulatory compliance and data protection.
finops:
- has_sources: true
  method: derived
  name: Lob Finops
  primary_unit: platform subscription
  service_category: ''
  slug: lob-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lob.png
json_schemas:
- name: address_editable
  property_count: 0
  slug: lob-address-editable
- name: bank_account_base
  property_count: 11
  slug: lob-bank-account-base
- name: bank_account
  property_count: 19
  slug: lob-bank-account
- name: bank_account_verify
  property_count: 1
  slug: lob-bank-account-verify
- name: billing_group_base
  property_count: 2
  slug: lob-billing-group-base
- name: billing_group_editable
  property_count: 2
  slug: lob-billing-group-editable
- name: billing_group
  property_count: 6
  slug: lob-billing-group
- name: booklet_editable
  property_count: 15
  slug: lob-booklet-editable
- name: booklet
  property_count: 27
  slug: lob-booklet
- name: buckslip_editable
  property_count: 4
  slug: lob-buckslip-editable
- name: buckslip_order_editable
  property_count: 1
  slug: lob-buckslip-order-editable
- name: buckslip_order
  property_count: 13
  slug: lob-buckslip-order
- name: buckslip
  property_count: 25
  slug: lob-buckslip
- name: buckslip_updatable
  property_count: 3
  slug: lob-buckslip-updatable
- name: campaign
  property_count: 18
  slug: lob-campaign
- name: campaign_updatable
  property_count: 10
  slug: lob-campaign-updatable
- name: campaign_writable
  property_count: 10
  slug: lob-campaign-writable
- name: card_editable
  property_count: 4
  slug: lob-card-editable
- name: card_order_editable
  property_count: 1
  slug: lob-card-order-editable
- name: card_order
  property_count: 13
  slug: lob-card-order
- name: card
  property_count: 19
  slug: lob-card
- name: card_updatable
  property_count: 3
  slug: lob-card-updatable
- name: check_editable
  property_count: 0
  slug: lob-check-editable
- name: check
  property_count: 29
  slug: lob-check
- name: count
  property_count: 0
  slug: lob-count
- name: create
  property_count: 9
  slug: lob-create
- name: creative_base
  property_count: 3
  slug: lob-creative-base
- name: creative
  property_count: 8
  slug: lob-creative
- name: creative_writable
  property_count: 0
  slug: lob-creative-writable
- name: domain_delete
  property_count: 2
  slug: lob-domain-delete
- name: domain_response
  property_count: 6
  slug: lob-domain-response
- name: domains_response
  property_count: 6
  slug: lob-domains-response
- name: domains
  property_count: 2
  slug: lob-domains
- name: ex_id
  property_count: 0
  slug: lob-ex-id
- name: identity_validation_writable
  property_count: 0
  slug: lob-identity-validation-writable
- name: intl_verification_writable
  property_count: 0
  slug: lob-intl-verification-writable
- name: intl_verifications_payload
  property_count: 1
  slug: lob-intl-verifications-payload
- name: letter_editable
  property_count: 21
  slug: lob-letter-editable
- name: letter
  property_count: 0
  slug: lob-letter
- name: link_delete_response
  property_count: 2
  slug: lob-link-delete-response
- name: link_response
  property_count: 8
  slug: lob-link-response
- name: link_single
  property_count: 5
  slug: lob-link-single
- name: link_update
  property_count: 3
  slug: lob-link-update
- name: links_response
  property_count: 6
  slug: lob-links-response
- name: list
  property_count: 5
  slug: lob-list
- name: lob_credits_balance
  property_count: 1
  slug: lob-lob-credits-balance
- name: location
  property_count: 2
  slug: lob-location
- name: multiple_components_list
  property_count: 1
  slug: lob-multiple-components-list
- name: object
  property_count: 0
  slug: lob-object
- name: postcard_editable
  property_count: 14
  slug: lob-postcard-editable
- name: postcard
  property_count: 27
  slug: lob-postcard
- name: qr_code_scans
  property_count: 4
  slug: lob-qr-code-scans
- name: response
  property_count: 22
  slug: lob-response
- name: self_mailer_editable
  property_count: 14
  slug: lob-self-mailer-editable
- name: self_mailer
  property_count: 27
  slug: lob-self-mailer
- name: snap_pack_editable
  property_count: 14
  slug: lob-snap-pack-editable
- name: snap_pack
  property_count: 28
  slug: lob-snap-pack
- name: template
  property_count: 9
  slug: lob-template
- name: template_update
  property_count: 2
  slug: lob-template-update
- name: template_version
  property_count: 11
  slug: lob-template-version
- name: template_version_updatable
  property_count: 3
  slug: lob-template-version-updatable
- name: template_version_writable
  property_count: 4
  slug: lob-template-version-writable
- name: template_writable
  property_count: 5
  slug: lob-template-writable
- name: update
  property_count: 9
  slug: lob-update
- name: upl_id
  property_count: 0
  slug: lob-upl-id
- name: upload_create_export
  property_count: 2
  slug: lob-upload-create-export
- name: upload_file
  property_count: 2
  slug: lob-upload-file
- name: upload
  property_count: 17
  slug: lob-upload
- name: upload_updatable
  property_count: 5
  slug: lob-upload-updatable
- name: upload_writable
  property_count: 5
  slug: lob-upload-writable
- name: us_autocompletions_writable
  property_count: 5
  slug: lob-us-autocompletions-writable
- name: us_verifications_writable
  property_count: 0
  slug: lob-us-verifications-writable
- name: zip5
  property_count: 1
  slug: lob-zip5
jsonld:
- class_count: 120
  name: Lob Context
  property_count: 158
  slug: lob-context
layout: provider
modified: '2026-08-08'
name: Lob
nav: Providers
network: true
overview: 'Lob publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Accounts API, Addresses API, Bank  Accounts API, and 45 more. Tagged areas include Direct Mail, Print, Address Verification, Automation, and Print Delivery.


  The Lob catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lob''s developer surface includes authentication, getting-started guide, changelog, pricing, support, engineering blog, and 51 more developer resources.'
plans:
- name: Lob Plans Pricing
  plan_count: 4
  slug: lob-plans-pricing
- name: Lob Price Estimates
  plan_count: 0
  slug: lob-price-estimates
random_paper: 37
rate_limits:
- limit_count: 5
  name: Lob Rate Limits
  slug: lob-rate-limits
rules:
- authorship: provider
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Lob — lob openapi rules
  rule_count: 4
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 2
  slug: lob-lob-openapi-spectral-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.61
  coverage:
    artifact_dirs: 45
    catalog_earned: 86.3
    catalog_earned_first_party: 27.0
    catalog_gap: 28.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 53.8
    contract_quality: 75.2
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 46.4
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lob/lob-2026-06-20T184627.png
security:
- kind: authentication
  name: Lob Authentication
  slug: lob-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lob Domain Security
  slug: lob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lob Trust Center
  slug: lob-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: lob-checks-create-and-retrieve
  slug: lob-checks-create-and-retrieve
  url: https://artifacts.apis.io/lob/skills/lob-checks-create-and-retrieve.md
- name: lob-create-buckslip-order
  slug: lob-create-buckslip-order
  url: https://artifacts.apis.io/lob/skills/lob-create-buckslip-order.md
slug: lob
tags:
- Direct Mail
- Print
- Address Verification
- Automation
- Print Delivery
- Postal Routing
- Marketing
- Compliance
website: https://www.lob.com
---
