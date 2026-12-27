---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 13
apis:
- description: CallFire API provides voice calls, SMS, and related communication services.
  name: CallFire API
  slug: callfire-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Callfire API API from Callfire — 2 operation(s) for callfire api.
  name: Callfire Callfire API
  phrasing_intents:
  - id: get_v2
    intent: List call campaigns
    question: What call campaigns do I have?
  - id: get_v2_v2id
    intent: Get a call campaign
    question: How do I look up one calling campaign by ID?
  - id: post_v2_v2id
    intent: Start a call campaign
    question: How do I start a new outbound calling campaign?
  phrasing_ops: 3
  slug: callfire-callfire-api-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Callfirexml API from Callfire — 2 operation(s) for callfirexml.
  name: Callfire Callfirexml API
  phrasing_intents:
  - id: post_callfirexml_campaign
    intent: Create a campaign via XML
    question: How do I create a campaign using the XML format?
  - id: put_callfirexml_campaign_id
    intent: Update a campaign via XML
    question: How do I update an existing campaign with XML?
  phrasing_ops: 2
  slug: callfire-callfirexml-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Calls API from Callfire — 6 operation(s) for calls.
  name: Callfire Calls API
  phrasing_intents:
  - id: get_calls
    intent: Search call logs
    question: Which calls did I send or receive?
  - id: post_calls
    intent: Send a quick outbound call
    question: How do I send a single outbound call to a number?
  - id: get_calls_broadcasts
    intent: Search voice broadcasts
    question: What voice broadcasts have I created?
  - id: get_v2_calls_broadcasts
    intent: Search voice broadcasts (v2)
    question: Can I search voice broadcasts by name with the v2 API?
  - id: post_v2_calls_broadcasts
    intent: Start a phone broadcast
    question: How do I call many contacts by phone in a single broadcast?
  - id: put_v2_calls_broadcasts_broadcastid
    intent: Update a voice broadcast (v2)
    question: Can I edit an existing voice broadcast with v2?
  - id: post_v2_calls_broadcasts_broadcastid_id
    intent: Archive a v2 broadcast (v2)
    question: How do I archive a voice broadcast using the v2 endpoint?
  - id: get_v2_calls_broadcasts_id_recipients
    intent: List recipients of a v2 broadcast
    question: Who received a particular voice broadcast?
  phrasing_ops: 8
  slug: callfire-calls-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Campaign API from Callfire — 1 operation(s) for campaign.
  name: Callfire Campaign API
  phrasing_intents:
  - id: post_campaign_campaignid_call
    intent: Call a phone number in a campaign
    question: How do I make a phone call to a number that is part of a campaign?
  phrasing_ops: 1
  slug: callfire-campaign-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Contacts API from Callfire — 3 operation(s) for contacts.
  name: Callfire Contacts API
  phrasing_intents:
  - id: post_v2_contacts_lists
    intent: Create a contact list
    question: How do I create a new list to store contacts?
  - id: post_v2_contacts_lists_upload
    intent: Upload contacts into a list
    question: How do I bulk add contacts to a list by uploading a file?
  - id: post_v2_contacts_lists_listid_items
    intent: Add contacts to a list
    question: How do I add individual contacts to a list by their IDs?
  phrasing_ops: 3
  slug: callfire-contacts-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Files API from Callfire — 4 operation(s) for files.
  name: Callfire Files API
  phrasing_intents:
  - id: get_files_recording_dynamic_hash_year_month_campaign_filename
    intent: Get a dynamic recording file by hash
    question: Can I fetch a dynamic recording file using its hash, year, month and campaign?
  - id: get_files_recording_dynamic_hash_year_month_campaign_filename_mp3
    intent: Get a dynamic recording as MP3 by hash
    question: Can I download a dynamic recording as an MP3 using its hash?
  - id: get_files_recording_list_campid_callid
    intent: List recordings for a call
    question: Which recordings were made during a specific call?
  - id: get_files_recording_fileid
    intent: Get a recording file
    question: Can I fetch a recording file by its file ID?
  phrasing_ops: 4
  slug: callfire-files-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Inbound API from Callfire — 1 operation(s) for inbound.
  name: Callfire Inbound API
  phrasing_intents:
  - id: get_inbound_numbers
    intent: List inbound phone numbers
    question: Which phone numbers are set up for inbound calls?
  - id: post_inbound_numbers
    intent: Buy an inbound phone number
    question: How do I buy a new phone number for inbound calls?
  phrasing_ops: 2
  slug: callfire-inbound-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Me API from Callfire — 2 operation(s) for me.
  name: Callfire Me API
  phrasing_intents:
  - id: post_v2_me_callerids_calleridid
    intent: Verify a caller ID
    question: How do I confirm a phone number I want to use as my caller ID?
  - id: post_v2_me_callerids_calleridid_verification_code
    intent: Send a caller ID verification code
    question: How do I get a verification code for a caller ID?
  phrasing_ops: 2
  slug: callfire-me-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Reports API from Callfire — 5 operation(s) for reports.
  name: Callfire Reports API
  phrasing_intents:
  - id: get_reports_call_callid
    intent: Get a call report
    question: What happened during a specific call?
  - id: post_reports_callback_callfinish_campaignid
    intent: Report a call as finished
    question: How do I tell Callfire a call finished?
  - id: post_reports_callback_callbackid
    intent: Respond to a call callback
    question: How do I reply to a callback about a call?
  - id: get_reports_calls_finished_campaignid
    intent: List finished calls in a campaign
    question: Which calls in a campaign were completed?
  - id: get_reports_calls_campaignid
    intent: List all calls in a campaign
    question: What calls were made in a campaign?
  phrasing_ops: 5
  slug: callfire-reports-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Service API from Callfire — 1 operation(s) for service.
  name: Callfire Service API
  phrasing_intents:
  - id: get_service_clicktocall_sendconnect
    intent: Send a connect code for click-to-call
    question: How do I get a connect code for a click-to-call setup?
  phrasing_ops: 1
  slug: callfire-service-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Sms API from Callfire — 1 operation(s) for sms.
  name: Callfire Sms API
  phrasing_intents:
  - id: post_sms_send
    intent: Send an SMS message
    question: How do I send a text message to a phone number?
  phrasing_ops: 1
  slug: callfire-sms-api
- baseURL: https://api.callfire.com/v2
  baseurl_source: declared
  description: The Utils API from Callfire — 1 operation(s) for utils.
  name: Callfire Utils API
  phrasing_intents:
  - id: get_utils_getNumberDetails
    intent: Look up a phone number's area code details
    question: What area code does a given phone number belong to?
  phrasing_ops: 1
  slug: callfire-utils-api
artifact_total: 28
asyncapis:
- description: ''
  name: Callfire Webhooks
  slug: callfire-webhooks
common:
- group: design
  href: https://artifacts.apis.io/callfire/rules/callfire-rules.yml
  title: ''
  type: Spectral
  url: rules/callfire-rules.yml
- group: design
  href: https://artifacts.apis.io/callfire/json-ld/callfire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callfire-context.jsonld
- group: design
  href: https://artifacts.apis.io/callfire/vocabulary/callfire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callfire-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/callfire/data-model/callfire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callfire-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/callfire/plans/callfire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callfire-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callfire/asyncapi/callfire-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/callfire-webhooks.yml
- group: design
  href: https://artifacts.apis.io/callfire/conformance/callfire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callfire-conformance.yml
- group: auth
  href: https://artifacts.apis.io/callfire/well-known/callfire-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callfire-status-security.txt
- group: agent
  href: https://artifacts.apis.io/callfire/well-known/callfire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callfire-well-known.yml
- group: other
  href: https://artifacts.apis.io/callfire/hosts/callfire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callfire-hosts.yml
- group: other
  href: https://artifacts.apis.io/callfire/vendors/callfire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callfire-vendors.yml
- group: build
  href: https://artifacts.apis.io/callfire/packages/callfire-packages.yml
  title: ''
  type: SDKs
  url: packages/callfire-packages.yml
- group: build
  href: https://artifacts.apis.io/callfire/packages/callfire-packages.yml
  title: ''
  type: Packages
  url: packages/callfire-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: http://status.callfire.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.callfire.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CallFire
- group: auth
  href: https://artifacts.apis.io/callfire/security/callfire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callfire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.callfire.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.callfire.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.callfire.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://developers.callfire.com/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.callfire.com/learn.html
- group: operate
  title: ''
  type: Support
  url: https://www.callfire.com/help/docs/faq
- group: company
  title: ''
  type: Blog
  url: https://www.callfire.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.callfire.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.callfire.com/ui/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.callfire.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.callfire.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.callfire.com/legal/compliance
- group: commercial
  href: https://artifacts.apis.io/callfire/terms/callfire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callfire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callfire/privacy/callfire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callfire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callfire/eligibility/callfire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callfire-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/callfire/data-license/callfire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callfire-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.callfire.com
  - status: 403
    url: https://equityzen.com/company/callfire
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Callfire provides cloud-based communication solutions that enable businesses to engage customers via voice calls, text messaging, and IVR. Their platform offers tools for call tracking, voice broadcasting, and automated messaging, helping companies improve outreach, increase revenue, and streamline customer interactions. With over 4 billion messages delivered, Callfire serves a wide range of industries and integrates with popular CRMs and marketing platforms.
finops:
- has_sources: true
  method: derived
  name: Callfire Finops
  primary_unit: ''
  service_category: ''
  slug: callfire-finops
  template: true
image: https://www.callfire.com/sites/default/files/OpenGraph/callfire-social-post.png
json_schemas:
- name: GetV2CallsBroadcastsIdRecipientsResponse
  property_count: 1
  slug: callfire-get-v2-calls-broadcasts-id-recipients-response
- name: GetV2CallsBroadcastsResponse
  property_count: 2
  slug: callfire-get-v2-calls-broadcasts-response
- name: GetV2V2IdResponse
  property_count: 15
  slug: callfire-get-v2-v2-id-response
- name: PostCallsRequest
  property_count: 14
  slug: callfire-post-calls-request
- name: PostV2CallsBroadcastsBroadcastidIdResponse
  property_count: 1
  slug: callfire-post-v2-calls-broadcasts-broadcastid-id-response
- name: PostV2ContactsListsResponse
  property_count: 1
  slug: callfire-post-v2-contacts-lists-response
- name: PostV2ContactsListsUploadResponse
  property_count: 1
  slug: callfire-post-v2-contacts-lists-upload-response
- name: PostV2V2IdResponse
  property_count: 1
  slug: callfire-post-v2-v2-id-response
jsonld:
- class_count: 12
  name: Callfire Context
  property_count: 31
  slug: callfire-context
layout: provider
modified: '2026-10-06'
name: Callfire
nav: Providers
network: true
overview: 'Callfire is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Callfire API, Callfirexml API, Calls API, and 10 more. Tagged areas include Company, Communications, Cloud, Messaging, and Voice.


  The Callfire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Callfire''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Callfire Plans Pricing
  plan_count: 5
  slug: callfire-plans-pricing
- name: Callfire Price Estimates
  plan_count: 0
  slug: callfire-price-estimates
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Callfire API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: callfire-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.89
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 75.5
    contract_governance: 22.0
    contract_quality: 33.4
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 49.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/callfire/callfire-2026-11-03T123029.png
security:
- kind: domain-security
  name: Callfire Domain Security
  slug: callfire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: callfire
tags:
- Company
- Communications
- Cloud
- Messaging
- Voice
website: https://www.callfire.com
---
