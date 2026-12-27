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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Events API from seven.io — 1 operation(s) for events.
  name: seven.io Events API
  phrasing_intents:
  - id: post_api_apiid_events
    intent: Send a read receipt, typing indicator or reaction
    question: How do I send a read receipt for a WhatsApp message?
  phrasing_ops: 1
  slug: seven-io-events-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Journal API from seven.io — 1 operation(s) for journal.
  name: seven.io Journal API
  phrasing_intents:
  - id: get_api_journal_journalid
    intent: Get an inbound journal
    question: How do I read the inbound journal?
  phrasing_ops: 1
  slug: seven-io-journal-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Lookup API from seven.io — 1 operation(s) for lookup.
  name: seven.io Lookup API
  phrasing_intents:
  - id: get_api_lookup_lookupid
    intent: Look up the caller ID name for a number
    question: What name does a number show on caller ID?
  phrasing_ops: 1
  slug: seven-io-lookup-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Messages API from seven.io — 1 operation(s) for messages.
  name: seven.io Messages API
  phrasing_intents:
  - id: post_api_apiid_messages
    intent: Send an RCS message
    question: How do I send a message over RCS with seven.io?
  phrasing_ops: 1
  slug: seven-io-messages-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Numbers API from seven.io — 2 operation(s) for numbers.
  name: seven.io Numbers API
  phrasing_intents:
  - id: delete_api_numbers_active_number
    intent: Delete an active phone number
    question: How do I get rid of a phone number I no longer need?
  - id: patch_api_numbers_active_number
    intent: Update an active phone number
    question: How do I change the name or forwarding settings of an active number?
  - id: get_api_numbers_numberid
    intent: Look up an active number
    question: What country is a particular active number registered in?
  - id: post_api_numbers_numberid
    intent: Order a new phone number
    question: How do I order a new phone number for my account?
  phrasing_ops: 4
  slug: seven-io-numbers-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Rcs API from seven.io — 2 operation(s) for rcs.
  name: seven.io Rcs API
  phrasing_intents:
  - id: get_api_rcs_agents
    intent: List RCS agents
    question: Which RCS agents are available in my account?
  - id: post_api_rcs_rcid
    intent: Send an RCS typing or read event
    question: How do I tell an RCS user I'm typing a reply?
  phrasing_ops: 2
  slug: seven-io-rcs-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Revoke API from seven.io — 1 operation(s) for revoke.
  name: seven.io Revoke API
  phrasing_intents:
  - id: post_revoke
    intent: Revoke an access or refresh token
    question: How do I invalidate a leaked access token?
  phrasing_ops: 1
  slug: seven-io-revoke-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Seven.io API API from seven.io — 2 operation(s) for seven.io api.
  name: seven.io Seven.io API
  phrasing_intents:
  - id: delete_api_apiid
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: get_api_apiid
    intent: Get detailed statistics for an API
    question: How do I see detailed usage statistics for my API?
  - id: patch_api_apiid
    intent: Update an existing contact
    question: How do I change an existing contact's name?
  - id: post_api_apiid
    intent: Create a contact on a contact API
    question: How do I add a new person to a contact API?
  - id: delete_api_apiid_id
    intent: Delete a contact
    question: How do I remove a contact?
  - id: get_api_apiid_id
    intent: Retrieve a contact
    question: How do I look up one contact by ID?
  - id: patch_api_apiid_id
    intent: Update a contact's name
    question: How do I change a contact's first or last name?
  phrasing_ops: 7
  slug: seven-io-seven-io-api-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Token API from seven.io — 1 operation(s) for token.
  name: seven.io Token API
  phrasing_intents:
  - id: get_token
    intent: Get a fresh access token
    question: How do I get a new access token after my old one expired?
  - id: post_token
    intent: Exchange a code or refresh token for an access token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 2
  slug: seven-io-token-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Voice API from seven.io — 1 operation(s) for voice.
  name: seven.io Voice API
  phrasing_intents:
  - id: post_api_voice_callId_hangup
    intent: End an active voice call
    question: How do I hang up a phone call that is still ringing?
  phrasing_ops: 1
  slug: seven-io-voice-api
- baseURL: https://gateway.seven.io
  baseurl_source: declared
  description: The Waba API from seven.io — 2 operation(s) for waba.
  name: seven.io Waba API
  phrasing_intents:
  - id: delete_api_waba_messages_id
    intent: Cancel a scheduled WhatsApp message
    question: How do I stop a WhatsApp message from being sent before it goes out?
  - id: get_api_waba_templates
    intent: List WhatsApp message templates
    question: Which WhatsApp message templates are approved on my WhatsApp Business Account?
  phrasing_ops: 2
  slug: seven-io-waba-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/seven-io/capabilities/seven-io-capability-edges.yml
  title: seven.io Business Capability Map
  type: CapabilityMap
  url: capabilities/seven-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/seven-io/plans/seven-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seven-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seven-io/rules/seven-io-rules.yml
  title: ''
  type: Spectral
  url: rules/seven-io-rules.yml
- group: design
  href: https://artifacts.apis.io/seven-io/json-ld/seven-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seven-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/seven-io/vocabulary/seven-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seven-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seven-io/data-model/seven-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seven-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/seven-io/conformance/seven-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seven-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/seven-io/hosts/seven-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seven-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/seven-io/integrations/seven-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/seven-io-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seven.io/en/company/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.seven.io/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seven.io/en/company/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seven.io/prices/
- group: company
  title: ''
  type: Newsroom
  url: https://www.seven.io/en/company/press/
- group: start
  title: ''
  type: Login
  url: https://app.seven.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seven-io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.seven.io/en/developer/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.seven.io/en/rcs/rcs-quickstart
- group: auth
  href: https://artifacts.apis.io/seven-io/security/seven-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seven-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seven.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seven.io/en
- group: auth
  title: ''
  type: Authentication
  url: https://docs.seven.io/en/rest-api/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://docs.seven.io/en/rest-api/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://docs.seven.io/en/rest-api/sdks
- group: company
  title: ''
  type: Blog
  url: https://www.seven.io/en/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.seven.io/en/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seven.io
- group: commercial
  href: https://artifacts.apis.io/seven-io/terms/seven-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seven-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seven-io/privacy/seven-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seven-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seven-io/eligibility/seven-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seven-io-eligibility.yml
created: '2026-10-13'
description: seven.io (formerly sms77) is a German CPaaS provider in Kiel offering a REST API for SMS, voice calls, RCS, WhatsApp, number lookup (HLR/MNP/CNAM), contacts and webhooks.
finops:
- has_sources: true
  method: derived
  name: seven.io Finops
  primary_unit: request
  service_category: ''
  slug: seven-io-finops
  template: false
image: https://www.seven.io/wp-content/uploads/Logo_Prev-1024x220.png
json_schemas:
- name: DeleteApiNumbersActiveNumberResponse
  property_count: 1
  slug: seven-io-delete-api-numbers-active-number-response
- name: GetApiApiidIdResponse
  property_count: 7
  slug: seven-io-get-api-apiid-id-response
- name: GetApiApiidResponse
  property_count: 3
  slug: seven-io-get-api-apiid-response
- name: GetApiLookupLookupidResponse
  property_count: 9
  slug: seven-io-get-api-lookup-lookupid-response
- name: GetApiNumbersNumberidResponse
  property_count: 1
  slug: seven-io-get-api-numbers-numberid-response
- name: GetApiRcsAgentsResponse
  property_count: 7
  slug: seven-io-get-api-rcs-agents-response
- name: GetApiWabaTemplatesResponse
  property_count: 10
  slug: seven-io-get-api-waba-templates-response
- name: GetTokenResponse
  property_count: 5
  slug: seven-io-get-token-response
- name: PatchApiApiidResponse
  property_count: 7
  slug: seven-io-patch-api-apiid-response
- name: PatchApiNumbersActiveNumberResponse
  property_count: 8
  slug: seven-io-patch-api-numbers-active-number-response
- name: PostApiApiidEventsRequest
  property_count: 6
  slug: seven-io-post-api-apiid-events-request
- name: PostApiApiidMessagesRequest
  property_count: 5
  slug: seven-io-post-api-apiid-messages-request
- name: PostApiApiidMessagesResponse
  property_count: 1
  slug: seven-io-post-api-apiid-messages-response
- name: PostApiVoiceCallidHangupResponse
  property_count: 2
  slug: seven-io-post-api-voice-callid-hangup-response
- name: PostRevokeRequest
  property_count: 2
  slug: seven-io-post-revoke-request
- name: PostRevokeResponse
  property_count: 1
  slug: seven-io-post-revoke-response
- name: PostTokenRequest
  property_count: 3
  slug: seven-io-post-token-request
- name: PostTokenResponse
  property_count: 5
  slug: seven-io-post-token-response
jsonld:
- class_count: 26
  name: Seven Io Context
  property_count: 64
  slug: seven-io-context
layout: provider
modified: '2026-10-13'
name: seven.io
nav: Providers
network: true
overview: 'seven.io is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Events API, Journal API, Lookup API, and 8 more. Tagged areas include Company, SMS, Voice, Messaging, and CPaaS.


  The seven.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  seven.io''s developer surface includes support, pricing, getting-started guide, documentation, authentication, engineering blog, changelog, and 23 more developer resources.'
plans:
- name: seven.io Plans Pricing
  plan_count: 9
  slug: seven-io-plans-pricing
- name: seven.io Price Estimates
  plan_count: 0
  slug: seven-io-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: seven.io API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: seven-io-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 20.4
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.25
  coverage:
    artifact_dirs: 26
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 26.6
    developer_ergonomics: 55.8
    discoverability: 71.4
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 48.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seven-io/seven-io-2026-11-03T143100.png
security:
- kind: domain-security
  name: seven.io Domain Security
  slug: seven-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seven-io
tags:
- Company
- SMS
- Voice
- Messaging
- CPaaS
- Germany
website: https://www.seven.io
---
