---
access_model:
  confidence: high
  label: Public, self-service with a free trial
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://kudosity.com/pricing
  - https://kudosity.com/trial
  - https://developers.kudosity.com/docs/getting-started
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Kudosity Agentic Access
  operation_count: 57
  slug: kudosity-agentic-access
  summary_line: 57 operations · 31 acting
api_count: 2
apis:
- baseURL: https://api.transmitsms.com
  baseurl_source: declared
  description: The Account API from Kudosity — 1 operation(s) for account.
  name: Kudosity Account API
  phrasing_intents:
  - id: getGetBalanceJson
    intent: Get my account balance
    question: How much money is left on my Kudosity account?
  phrasing_ops: 1
  slug: kudosity-account-api
- baseURL: https://api.transmitsms.com
  baseurl_source: declared
  description: The Contacts & Lists API from Kudosity — 9 operation(s) for contacts & lists.
  name: Kudosity Contacts & Lists API
  phrasing_intents:
  - id: postAddContactsBulkJson
    intent: Bulk add contacts from a CSV file
    question: How do I upload a CSV of contacts into a list?
  - id: postAddListJson
    intent: Create a contact list
    question: How do I create a new SMS contact list?
  - id: postAddFieldToListJson
    intent: Add custom fields to a list
    question: How do I add more custom fields to an existing contact list?
  - id: postRemoveListJson
    intent: Delete a list and its contacts
    question: How do I delete a list and all the contacts in it?
  - id: postAddToListJson
    intent: Add a contact to a list
    question: How do I add a single mobile number to a list?
  - id: postEditListMemberJson
    intent: Update a contact on a list
    question: How do I change a phone number on a list?
  - id: postDeleteFromListJson
    intent: Remove a contact from a list
    question: How do I remove a contact from one list?
  - id: postOptoutListMemberJson
    intent: Opt a contact out of a list
    question: How do I unsubscribe a contact from marketing messages?
  phrasing_ops: 9
  slug: kudosity-contacts-lists-api
- baseURL: https://api.transmitsms.com
  baseurl_source: declared
  description: The Email SMS API from Kudosity — 2 operation(s) for email sms.
  name: Kudosity Email SMS API
  phrasing_intents:
  - id: postAddEmailJson
    intent: Authorise an email address for SMS
    question: How do I send SMS messages from an email address?
  - id: postDeleteEmailJson
    intent: Remove an email address from SMS
    question: How do I stop an email address from sending SMS?
  phrasing_ops: 2
  slug: kudosity-email-sms-api
- baseURL: https://api.transmitsms.com
  baseurl_source: declared
  description: The Keywords API from Kudosity — 3 operation(s) for keywords.
  name: Kudosity Keywords API
  phrasing_intents:
  - id: postAddKeywordJson
    intent: Add an SMS keyword
    question: How do I start a new keyword for a short code?
  - id: postEditKeywordJson
    intent: Edit an existing keyword
    question: Can I deactivate a keyword without deleting it?
  - id: postGetKeywordsJson
    intent: List keywords on a short code
    question: Which keywords are set up on my short code?
  phrasing_ops: 3
  slug: kudosity-keywords-api
- baseURL: https://api.transmitmessage.com
  baseurl_source: declared
  description: The primary method of sending MMS
  name: Kudosity MMS API
  phrasing_intents:
  - id: postV2Mms
    intent: Send a multimedia message
    question: How do I send a photo or video to a customer by text?
  - id: getV2MmsById
    intent: Get an MMS message
    question: What did a sent MMS contain?
  phrasing_ops: 2
  slug: kudosity-mms-api
- baseURL: https://api.transmitsms.com
  baseurl_source: declared
  description: The Numbers API from Kudosity — 4 operation(s) for numbers.
  name: Kudosity Numbers API
  phrasing_intents:
  - id: postLeaseNumberJson
    intent: Lease a dedicated virtual number
    question: How do I get a dedicated virtual number to send and receive SMS from?
  - id: getGetNumbersJson
    intent: List leased or available numbers
    question: Which dedicated virtual numbers have I leased?
  - id: postGetNumberJson
    intent: Get details of a leased number
    question: What are the details of a number I already leased?
  - id: postEditNumberOptionsJson
    intent: Edit a leased number's inbound options
    question: How do I forward incoming messages from my leased number to an email?
  phrasing_ops: 4
  slug: kudosity-numbers-api
- baseURL: https://api.transmitmessage.com
  baseurl_source: declared
  description: The RCS API from Kudosity — 3 operation(s) for rcs.
  name: Kudosity RCS API
  phrasing_intents:
  - id: getV2RcsMessages
    intent: List RCS messages
    question: How do I see all the RCS messages I've sent?
  - id: postV2RcsMessages
    intent: Send an RCS message
    question: How do I send a text message over RCS?
  - id: postV2RcsCapabilities
    intent: Check whether numbers can receive RCS
    question: Can I check which of my recipients' numbers support RCS before I send?
  - id: getV2RcsMessagesById
    intent: Get an RCS message
    question: What was the content and delivery status of a specific RCS message?
  phrasing_ops: 4
  slug: kudosity-rcs-api
- baseURL: https://api.transmitsms.com
  baseurl_source: declared
  description: The Reporting API from Kudosity — 11 operation(s) for reporting.
  name: Kudosity Reporting API
  phrasing_intents:
  - id: postGetSmsJson
    intent: Get a campaign's message and list info
    question: What does a campaign message contain, like its list and subject?
  - id: postGetSmsDeliveryStatusJson
    intent: Get a recipient's full delivered message
    question: What did a specific recipient actually receive in a message?
  - id: postGetSmsSentCountJson
    intent: Count SMS sent in a timeframe
    question: How many SMS did I send last month?
  - id: postGetUserSmsSentJson
    intent: List messages sent by a number
    question: Which messages did a particular mobile number send?
  - id: getGetContactSmsStatsJson
    intent: List SMS sent to a number
    question: What SMS has been sent to a specific mobile number?
  - id: postGetSmsStatsJson
    intent: Get delivery stats for a message
    question: Did my message get delivered, and how many carriers reported it?
  - id: postGetSmsSentJson
    intent: List recipients of a message
    question: Who received a particular message send?
  - id: postGetMessageReportJson
    intent: List messages sent in a period
    question: Which messages went out between two dates?
  phrasing_ops: 11
  slug: kudosity-reporting-api
- baseURL: https://api.transmitmessage.com
  baseurl_source: declared
  description: The Senders API from Kudosity — 4 operation(s) for senders.
  name: Kudosity Senders API
  phrasing_intents:
  - id: getV2SendersRegistrations
    intent: List sender registrations
    question: Which sender registrations are pending approval on my account?
  - id: postV2SendersRegistrations
    intent: Register a sender number
    question: How do I register a personal mobile number as a sender?
  - id: deleteV2SendersPhoneNumbersByPhoneNumber
    intent: Delete a sender phone number
    question: How do I remove a sender number from my account?
  - id: postV2SendersRegistrationsByRegistrationIdVerifications
    intent: Request a sender verification code
    question: How do I get a verification code for a sender registration?
  - id: postV2SendersRegistrationsByRegistrationIdVerificationsConfirmation
    intent: Confirm a sender verification code
    question: How do I confirm a sender verification code?
  phrasing_ops: 5
  slug: kudosity-senders-api
- baseURL: https://api.transmitmessage.com
  baseurl_source: declared
  description: The primary method of sending SMS. You can elect to pass us the recipient numbers from your database each time you make an API call. In order to send to a local number for a recipient the Sender virtu
  name: Kudosity SMS API
  phrasing_intents:
  - id: getV2SmsById
    intent: Get an SMS message
    question: How do I look up the details of one SMS message by its ID?
  - id: getV2Sms
    intent: List SMS messages
    question: Can I page through all my sent SMS messages?
  - id: postV2Sms
    intent: Send an SMS from a sender number
    question: How do I send a text from my own sender number to a recipient?
  - id: postSendSmsJson
    intent: Send an SMS message
    question: Can I send a text message to a list of phone numbers from my database?
  - id: postCancelSmsJson
    intent: Cancel a scheduled SMS
    question: Can I cancel an SMS that hasn't been sent yet?
  - id: postFormatNumberJson
    intent: Format a phone number to E.164
    question: How do I turn a local phone number into the international E.164 format?
  - id: postGetSmsResponsesJson
    intent: Get replies to an SMS message
    question: How do I collect replies sent to an SMS I sent?
  - id: getGetUserSmsResponsesJson
    intent: Get replies to my SMS
    question: Can I pull back replies to the SMS I sent to a particular number?
  phrasing_ops: 8
  slug: kudosity-sms-api
- baseURL: https://api.transmitmessage.com
  baseurl_source: declared
  description: Our webhooks API allows you to subscribe to events for SMS, MMS, and RCS messages. Using them requires you to have URLs (https) configured on your account that can receive POST requests over the inter
  name: Kudosity Webhook API
  phrasing_intents:
  - id: postV2Webhook
    intent: Create a webhook
    question: How do I get incoming SMS messages pushed to my server?
  - id: getV2Webhook
    intent: List webhooks
    question: Which webhooks are configured to receive events?
  - id: getV2WebhookById
    intent: Get a webhook
    question: What URL and rate limit does a specific webhook use?
  - id: putV2WebhookById
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteV2WebhookById
    intent: Delete a webhook
    question: How do I stop a webhook from sending events?
  phrasing_ops: 5
  slug: kudosity-webhook-api
- baseURL: https://api.transmitmessage.com
  baseurl_source: contract
  description: The Whats App API from Kudosity — 2 operation(s) for whats app.
  name: Kudosity Whats App API
  phrasing_intents:
  - id: getV2WhatsappMessages
    intent: List WhatsApp messages
    question: How do I see all WhatsApp messages sent through my account?
  - id: postV2WhatsappMessages
    intent: Send a WhatsApp message
    question: How do I send a WhatsApp message to a customer?
  - id: getV2WhatsappMessagesById
    intent: Get a WhatsApp message
    question: What was the delivery status of a WhatsApp message I sent?
  phrasing_ops: 3
  slug: kudosity-whats-app-api
artifact_total: 30
asyncapis:
- description: ''
  name: Kudosity Webhooks
  slug: kudosity-webhooks
collections:
- collection_type: postman
  name: Transmit Message API
  slug: postman-kudosity-transmit-message-openapi-original
- collection_type: postman
  name: Transmit SMS API
  slug: postman-kudosity-transmit-sms-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/kudosity/overlays/kudosity-whatsapp-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kudosity-whatsapp-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://kudosity.com
- group: other
  href: https://artifacts.apis.io/kudosity/capabilities/kudosity-capability-edges.yml
  title: Kudosity Business Capability Map
  type: CapabilityMap
  url: capabilities/kudosity-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kudosity/mcp/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kudosity/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kudosity.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kudosity.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kudosity.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.kudosity.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.kudosity.com/s/
- group: company
  title: ''
  type: Blog
  url: https://kudosity.com/resources/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kudosity
- group: commercial
  title: ''
  type: Pricing
  url: https://kudosity.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://kudosity.com/trial
- group: start
  title: ''
  type: Login
  url: https://app.transmitsms.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kudosity.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kudosity.com/legal/privacy-policy
- group: operate
  title: ''
  type: SLA
  url: https://kudosity.com/legal/service-level-agreement
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kudosity.com/
- group: auth
  href: https://artifacts.apis.io/kudosity/security/kudosity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kudosity-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.kudosity.com/
- group: auth
  href: https://artifacts.apis.io/kudosity/security/kudosity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kudosity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kudosity/security/kudosity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kudosity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kudosity/authentication/kudosity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kudosity-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kudosity/agentic-access/kudosity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kudosity-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/kudosity/mcp/kudosity-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kudosity-mcp.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.kudosity.com/mcp
- group: build
  href: https://artifacts.apis.io/kudosity/mcp/kudosity-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kudosity-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kudosity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kudosity/llms/kudosity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kudosity-llms.txt
- group: agent
  href: https://artifacts.apis.io/kudosity/llms/kudosity-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kudosity-website-llms.txt
- group: design
  href: https://artifacts.apis.io/kudosity/asyncapi/kudosity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kudosity-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kudosity/errors/kudosity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kudosity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kudosity/errors/kudosity-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/kudosity-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/kudosity/rate-limits/kudosity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kudosity-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kudosity/conventions/kudosity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kudosity-conventions.yml
- group: build
  href: https://artifacts.apis.io/kudosity/examples/kudosity-examples.yml
  title: ''
  type: Examples
  url: examples/kudosity-examples.yml
- group: design
  href: https://artifacts.apis.io/kudosity/data-model/kudosity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kudosity-data-model.yml
- group: design
  href: https://artifacts.apis.io/kudosity/conformance/kudosity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kudosity-conformance.yml
- group: design
  href: https://artifacts.apis.io/kudosity/lifecycle/kudosity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kudosity-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.kudosity.com/changelog
- group: operate
  href: https://artifacts.apis.io/kudosity/changelog/kudosity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kudosity-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/kudosity/plans/kudosity-plans.yml
  title: ''
  type: Plans
  url: plans/kudosity-plans.yml
- group: build
  href: https://artifacts.apis.io/kudosity/packages/kudosity-packages.yml
  title: ''
  type: Packages
  url: packages/kudosity-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://developers.kudosity.com/reference/postman
- group: build
  title: ''
  type: Integrations
  url: https://kudosity.com/integrations
- group: agent
  title: ''
  type: AgentSkills
  url: https://developers.kudosity.com/docs/claude-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://developers.kudosity.com/docs/copilot-extension
- group: agent
  title: ''
  type: AgentSkills
  url: https://developers.kudosity.com/docs/gemini-extension
- group: agent
  title: ''
  type: AgentSkills
  url: https://developers.kudosity.com/docs/openclaw-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://developers.kudosity.com/docs/sms-action
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/kudosity/ai-agent-examples
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/kudosity/mcp
- group: agent
  href: https://artifacts.apis.io/kudosity/well-known/kudosity-well-known.yml
  title: RFC 9727 api-catalog served at developers.kudosity.com/.well-known/api-catalog
  type: WellKnown
  url: well-known/kudosity-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/kudosity/terms/kudosity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kudosity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kudosity/privacy/kudosity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kudosity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kudosity/eligibility/kudosity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kudosity-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kudosity/data-license/kudosity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kudosity-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kudosity/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kudosity/kudosity-copilot-extension
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kudosity/kudosity-claude-sms-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kudosity/gemini-kudosity-sms-extension
created: '2026-07-11'
description: 'Kudosity is an Australian business messaging platform — formerly Burst SMS / TransmitSMS — running two live public REST APIs on two hosts. The Transmit Message API (v2) covers SMS, MMS, WhatsApp and RCS with API-managed webhooks and sender registration; the Transmit SMS API (v1) carries contacts, lists, dedicated virtual numbers, keywords, email-to-SMS and all reporting. Both share one account, one set of senders and one bill. Both ship public OpenAPI documents. What makes Kudosity unusual for its size is the agent-native surface layered on top: a hosted MCP server whose tools/list answers without credentials, llms.txt on both the docs and marketing hosts with per-section fan-out, and five published agent integrations — a Claude Code plugin, a GitHub Copilot extension, a Gemini CLI extension, an OpenClaw channel plugin and an SMS GitHub Action — all open source in a public GitHub organization. RCS is in beta; there is no voice product, no sandbox and no idempotency key.'
finops:
- has_sources: true
  method: derived
  name: Kudosity Finops
  primary_unit: sms message part
  service_category: ''
  slug: kudosity-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kudosity.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.kudosity.com over HTTP; 6 tools listed.
  name: Kudosity
  slug: kudosity
modified: '2026-09-03'
name: Kudosity
nav: Providers
network: true
overview: 'Kudosity publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Contacts & Lists API, Email SMS API, and 9 more. Tagged areas include Messaging, SMS, MMS, RCS, and WhatsApp.


  The Kudosity catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kudosity''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 55 more developer resources.'
plans:
- name: Kudosity Plans
  plan_count: 2
  slug: kudosity-plans
random_paper: 12
rate_limits:
- limit_count: 2
  name: Kudosity Rate Limits
  slug: kudosity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Kudosity API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 9
  slug: kudosity-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 20.4
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.08
  coverage:
    artifact_dirs: 42
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 64.5
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/kudosity/kudosity-2026-07-27T062805.png
security:
- kind: authentication
  name: Kudosity Authentication
  slug: kudosity-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kudosity Domain Security
  slug: kudosity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kudosity Vulnerability Disclosure
  slug: kudosity-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Kudosity Trust Center
  slug: kudosity-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: Choose between the v1 and v2 Kudosity APIs
  slug: kudosity-choose-v1-or-v2
  url: https://artifacts.apis.io/kudosity/skills/kudosity-choose-v1-or-v2.md
- name: Manage contact lists and bulk imports
  slug: kudosity-manage-contact-lists
  url: https://artifacts.apis.io/kudosity/skills/kudosity-manage-contact-lists.md
- name: Register and verify a sender number
  slug: kudosity-register-and-verify-a-sender
  url: https://artifacts.apis.io/kudosity/skills/kudosity-register-and-verify-a-sender.md
- name: Send an SMS and track its delivery
  slug: kudosity-send-sms-and-track-delivery
  url: https://artifacts.apis.io/kudosity/skills/kudosity-send-sms-and-track-delivery.md
- name: Send a WhatsApp message with SMS fallback
  slug: kudosity-send-whatsapp-with-sms-fallback
  url: https://artifacts.apis.io/kudosity/skills/kudosity-send-whatsapp-with-sms-fallback.md
slug: kudosity
tags:
- Messaging
- SMS
- MMS
- RCS
- WhatsApp
- Communications
- CPaaS
- Webhook
- MCP
- Agent-Native
- Australia
- Notification
- Two-Way Messaging
- Contact Management
website: https://kudosity.com
---
