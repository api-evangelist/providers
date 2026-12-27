---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: print-one Agentic Access
  operation_count: 49
  slug: print-one-agentic-access
  summary_line: 49 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Address API from print-one — 2 operation(s) for address.
  name: print-one Address API
  phrasing_intents:
  - id: Address/validateAddress
    intent: Validate an address
    question: Is this postal code valid for a given country?
  - id: Address/autoCompleteAddress
    intent: Autocomplete an address
    question: Can I get the rest of an address from just the street and postal code?
  phrasing_ops: 2
  slug: print-one-address-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Campaigns API from print-one — 4 operation(s) for campaigns.
  name: print-one Campaigns API
  phrasing_intents:
  - id: Campaign/getCampaigns
    intent: List campaigns
    question: Which campaigns are running in my account?
  - id: Campaign/getCampaign
    intent: Get a campaign
    question: What are the settings of one campaign?
  - id: Campaign/updateCampaign
    intent: Rename or edit a campaign
    question: How do I change the sender address on a campaign?
  - id: Campaign/pauseCampaign
    intent: Pause a campaign
    question: How do I stop a campaign from sending items without deleting it?
  - id: Campaign/resumeCampaign
    intent: Resume a paused campaign
    question: How do I start sending items again on a campaign I paused?
  phrasing_ops: 5
  slug: print-one-campaigns-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Coupons API from print-one — 3 operation(s) for coupons.
  name: print-one Coupons API
  phrasing_intents:
  - id: Coupons/addCoupon
    intent: Create a coupon
    question: How do I create a new discount coupon?
  - id: Coupons/getCouponsList
    intent: List coupons
    question: Which discount coupons have I created?
  - id: Coupons/getCoupon
    intent: Get a coupon
    question: What are the details of one coupon?
  - id: Coupons/deleteCoupon
    intent: Delete a coupon
    question: How do I delete a coupon I no longer offer?
  - id: Coupons/importCouponCodes
    intent: Import codes into a coupon
    question: How do I bulk load redemption codes into a coupon?
  - id: Coupons/getCouponCodesList
    intent: List a coupon's codes
    question: Which codes have been issued for a coupon?
  phrasing_ops: 6
  slug: print-one-coupons-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Design Previews API from print-one — 4 operation(s) for design previews.
  name: print-one Design Previews API
  phrasing_intents:
  - id: CampaignDesignPreviews/createDesignPreview
    intent: Preview a campaign's default design
    question: Can I preview the default design of a campaign for a recipient?
  - id: CampaignDesignPreviews/createDesignDestinationPreview
    intent: Preview a specific design destination
    question: How do I preview a specific design destination for a recipient?
  - id: CampaignDesignPreviews/getDesignPreview
    intent: Get the rendered preview of a design
    question: Can I see how a campaign flyer design looks rendered as PDF?
  - id: CampaignDesignPreviews/getDesignPreviewDetails
    intent: Get metadata about a design preview
    question: What does a design preview contain, such as pages and files?
  phrasing_ops: 4
  slug: print-one-design-previews-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Designs API from print-one — 3 operation(s) for designs.
  name: print-one Designs API
  phrasing_intents:
  - id: CampaignDesigns/createDesign
    intent: Add a design to a campaign
    question: How do I add a new design to a campaign?
  - id: CampaignDesigns/getDesign
    intent: Get a campaign design
    question: What pages and labels does one design of a campaign have?
  - id: CampaignDesigns/updateDesign
    intent: Update a campaign design
    question: Can I change the pages or labels of an existing design?
  - id: CampaignDesigns/deleteDesign
    intent: Delete a campaign design
    question: How do I delete a design from a campaign?
  - id: CampaignDesigns/getDesigns
    intent: List a campaign's designs
    question: Which designs exist for a campaign?
  phrasing_ops: 5
  slug: print-one-designs-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Imports API from print-one — 8 operation(s) for imports.
  name: print-one Imports API
  phrasing_intents:
  - id: CampaignImports/createImport
    intent: Import a CSV file into a campaign
    question: How do I upload a CSV of recipients into a campaign?
  - id: CampaignImports/getImports
    intent: List CSV imports into a campaign
    question: Which CSV files have been imported into a campaign?
  - id: CampaignImports/getImportDetails
    intent: Get a CSV import's details
    question: What are the details of one import in a campaign?
  - id: CampaignImports/downloadImportCsv
    intent: Download a campaign import's CSV
    question: Can I download the original CSV a campaign import was built from?
  - id: CampaignImports/getImportItems
    intent: List items in a campaign import
    question: What recipients are in a campaign import?
  - id: CampaignImports/cancelImport
    intent: Cancel a campaign import
    question: How do I stop a campaign import that is still processing?
  - id: CampaignImports/previewImportItem
    intent: Preview a row in a campaign import
    question: Can I see how one row of my CSV import will be processed?
  - id: CampaignImports/processImport
    intent: Start processing a campaign import
    question: How do I kick off processing for a CSV import?
  phrasing_ops: 9
  slug: print-one-imports-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Items API from print-one — 5 operation(s) for items.
  name: print-one Items API
  phrasing_intents:
  - id: CampaignItems/addItem
    intent: Add an item to a campaign
    question: How do I add a new recipient to a campaign?
  - id: CampaignItems/getItems
    intent: List items in a campaign
    question: Which items are in a given campaign?
  - id: CampaignItems/getItem
    intent: Get one item in a campaign
    question: What are the details of a single item in a campaign?
  - id: CampaignItems/updateItem
    intent: Update a campaign item
    question: Can I change the recipient address of an existing campaign item?
  - id: CampaignItems/cancelItem
    intent: Cancel a campaign item
    question: How do I cancel an item that hasn't been sent yet?
  - id: CampaignItems/markItemDeliverable
    intent: Mark a draft item as deliverable
    question: How do I turn a draft item into something that can be sent?
  - id: CampaignItems/getItemPreview
    intent: Get a PDF preview of a campaign item
    question: Can I preview a campaign item as a PDF before sending?
  phrasing_ops: 7
  slug: print-one-items-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: The Mailings API from print-one — 5 operation(s) for mailings.
  name: print-one Mailings API
  phrasing_intents:
  - id: CampaignMailings/getMailings
    intent: List a campaign's mailings
    question: Which mailings were sent in a campaign?
  - id: CampaignMailings/getMailing
    intent: Get a campaign mailing
    question: What is the status of one mailing in a campaign?
  - id: CampaignMailings/getMailingItems
    intent: List a mailing's items
    question: What items make up a mailing?
  - id: CampaignMailings/getMailingItem
    intent: Get a mailing item
    question: What is the status of one item in a mailing?
  - id: CampaignMailings/getMailingItemPreview
    intent: Preview a mailing item
    question: Can I see a PDF preview of a mailing item?
  phrasing_ops: 5
  slug: print-one-mailings-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: Webhooks report system updates to your own systems.
  name: print-one Webhooks API
  phrasing_intents:
  - id: Webhook/createWebhook
    intent: Create a webhook
    question: How do I get notified when a print job is finished?
  - id: Webhook/getWebhooks
    intent: List webhooks
    question: Which webhooks have I set up to receive print events?
  - id: Webhook/getWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: Webhook/updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: Webhook/deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending events?
  - id: Webhook/getWebhookLogs
    intent: List a webhook's delivery logs
    question: Did my webhook actually receive the events I subscribed to?
  phrasing_ops: 6
  slug: print-one-webhooks-api
- baseURL: https://api.print.one
  baseurl_source: declared
  description: 'You can find more information about webhooks in our help center. Below you can find a list of supported webhook events: order_status_update template_preview_rendered coupon_code_used qr_code_scanned m'
  name: print-one Webhook Events API
  slug: print-one-webhook-events-api
artifact_total: 42
asyncapis:
- description: ''
  name: Print One Webhooks
  slug: print-one-webhooks
common:
- group: other
  href: https://artifacts.apis.io/print-one/capabilities/print-one-capability-edges.yml
  title: print-one Business Capability Map
  type: CapabilityMap
  url: capabilities/print-one-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/print-one/agentic-access/print-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/print-one-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/print-one/rules/print-one-rules.yml
  title: ''
  type: Spectral
  url: rules/print-one-rules.yml
- group: design
  href: https://artifacts.apis.io/print-one/json-ld/print-one-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/print-one-context.jsonld
- group: design
  href: https://artifacts.apis.io/print-one/vocabulary/print-one-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/print-one-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/print-one/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/print-one/asyncapi/print-one-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/print-one-webhooks.yml
- group: design
  href: https://artifacts.apis.io/print-one/data-model/print-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/print-one-data-model.yml
- group: design
  href: https://artifacts.apis.io/print-one/errors/print-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/print-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/print-one/conformance/print-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/print-one-conformance.yml
- group: agent
  href: https://artifacts.apis.io/print-one/llms/print-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/print-one-llms.txt
- group: auth
  href: https://artifacts.apis.io/print-one/well-known/print-one-printone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/print-one-printone-security.txt
- group: agent
  href: https://artifacts.apis.io/print-one/well-known/print-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/print-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/print-one/hosts/print-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/print-one-hosts.yml
- group: build
  href: https://artifacts.apis.io/print-one/packages/print-one-packages.yml
  title: ''
  type: SDKs
  url: packages/print-one-packages.yml
- group: build
  href: https://artifacts.apis.io/print-one/packages/print-one-packages.yml
  title: ''
  type: Packages
  url: packages/print-one-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.print.one/api/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://print.one/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.print.one
- group: docs
  title: ''
  type: Documentation
  url: https://docs.print.one/
- group: auth
  href: https://artifacts.apis.io/print-one/scopes/print-one-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/print-one-scopes.yml
- group: auth
  href: https://artifacts.apis.io/print-one/authentication/print-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/print-one-authentication.yml
- group: auth
  href: https://artifacts.apis.io/print-one/security/print-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/print-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://print.one/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.print.one
- group: docs
  title: ''
  type: APIReference
  url: https://portal.print.one
- group: start
  title: ''
  type: GettingStarted
  url: https://print.one/pricing/
- group: company
  title: ''
  type: Blog
  url: https://print.one/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://print.one/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://print.one/register/
- group: commercial
  href: https://artifacts.apis.io/print-one/terms/print-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/print-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/print-one/eligibility/print-one-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/print-one-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/print-one/data-license/print-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/print-one-data-license.yml
created: '2026-10-31'
description: Print.one provides a Postcards API that enables businesses to send real, personalized postcards worldwide via a simple HTTP API. Users can upload address lists, customize designs, choose finishes, and schedule deliveries. The service offers pay‑as‑you‑go pricing with no minimum spend, supports batch orders, and integrates with popular tools like Zapier. It aims to boost direct‑mail marketing effectiveness with fast turnaround and high engagement.
image: https://print.one/favicon.ico?84548c17643e802c
json_schemas:
- name: AddCampaignItemResponseDto
  property_count: 29
  slug: print-one-add-campaign-item-response-dto
- name: AutoCompleteAddressRequestDto
  property_count: 6
  slug: print-one-auto-complete-address-request-dto
- name: CampaignImportDetailsResponseDto
  property_count: 18
  slug: print-one-campaign-import-details-response-dto
- name: CreateCampaignDesignPreviewRequestV3Dto
  property_count: 2
  slug: print-one-create-campaign-design-preview-request-v3-dto
- name: CreateDesignPreviewRequestV3Dto
  property_count: 2
  slug: print-one-create-design-preview-request-v3-dto
- name: CreateV3CouponRequestDto
  property_count: 1
  slug: print-one-create-v3-coupon-request-dto
- name: CreateV3WebhookRequestDto
  property_count: 7
  slug: print-one-create-v3-webhook-request-dto
- name: DesignPreviewPdfResponseV3Dto
  property_count: 3
  slug: print-one-design-preview-pdf-response-v3-dto
- name: GenericDesignV3Dto
  property_count: 13
  slug: print-one-generic-design-v3-dto
- name: GetCampaignResponseDto
  property_count: 16
  slug: print-one-get-campaign-response-dto
- name: GetDesignPreviewDetailsPdfDto
  property_count: 4
  slug: print-one-get-design-preview-details-pdf-dto
- name: GetV3CouponCodeResponseDto
  property_count: 9
  slug: print-one-get-v3-coupon-code-response-dto
- name: GetV3CouponResponseDto
  property_count: 4
  slug: print-one-get-v3-coupon-response-dto
- name: GetV3WebhookLogsResponseDto
  property_count: 6
  slug: print-one-get-v3-webhook-logs-response-dto
- name: GetV3WebhookResponseDto
  property_count: 9
  slug: print-one-get-v3-webhook-response-dto
- name: MailingResponseDto
  property_count: 13
  slug: print-one-mailing-response-dto
- name: PaginatedDocumented
  property_count: 3
  slug: print-one-paginated-documented
- name: SimpleCampaignImportDetailsResponseDto
  property_count: 13
  slug: print-one-simple-campaign-import-details-response-dto
- name: UpdateV3WebhookRequestDto
  property_count: 7
  slug: print-one-update-v3-webhook-request-dto
- name: V3ResponseDto
  property_count: 1
  slug: print-one-v3-response-dto
- name: ValidateAddressRequestDto
  property_count: 4
  slug: print-one-validate-address-request-dto
- name: ValidateAddressResponseDto
  property_count: 3
  slug: print-one-validate-address-response-dto
jsonld:
- class_count: 120
  name: Print One Context
  property_count: 182
  slug: print-one-context
layout: provider
modified: '2026-10-31'
name: print-one
nav: Providers
network: true
overview: 'print-one publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Address API, Campaigns API, Coupons API, and 7 more. Tagged areas include Postcards, Direct Mail, Marketing, and Automation.


  The print-one catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  print-one''s developer surface includes support, documentation, authentication, API reference, getting-started guide, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: print-one Plans Pricing
  plan_count: 0
  slug: print-one-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: print-one Rate Limits
  slug: print-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: print-one API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: print-one-rules
scopes:
- name: print-one Scopes
  scope_count: 30
  slug: print-one-scopes
  summary_line: 30 scopes · authorizationCode
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.71
  coverage:
    artifact_dirs: 38
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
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
    score: 0.0
screenshot: https://apis.io/screenshots/print-one/print-one-2026-11-03T141505.png
security:
- kind: authentication
  name: print-one Authentication
  slug: print-one-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: print-one Domain Security
  slug: print-one-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-campaigns
  slug: print-one-get-campaigns
  url: https://artifacts.apis.io/print-one/skills/print-one-get-campaigns.md
slug: print-one
tags:
- Postcards
- Direct Mail
- Marketing
- Automation
website: https://print.one/
---
