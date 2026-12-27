---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 1
  name: CloudTalk Agentic Access
  operation_count: 107
  slug: cloudtalk-agentic-access
  summary_line: 107 operations · 60 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: All data you can get about your agents.
  name: CloudTalk Agents API
  phrasing_intents:
  - id: getAgentsIndexJson
    intent: List agents in the company
    question: Which agents are set up on our account?
  - id: putAgentsAddJson
    intent: Add an agent
    question: How do I add a new agent to the company?
  - id: postAgentsEdit{agentId}Json
    intent: Edit an agent
    question: Can I change an agent's email or name?
  - id: deleteAgentsDelete{agentId}Json
    intent: Delete an agent
    question: How do I remove an agent from the company?
  phrasing_ops: 4
  slug: cloudtalk-agents-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: Bulk actions.
  name: CloudTalk Bulks API
  phrasing_intents:
  - id: postBulkContactsJson
    intent: Bulk update contacts
    question: Can I update many contacts in one request?
  phrasing_ops: 1
  slug: cloudtalk-bulks-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: All data you can get about your calls.
  name: CloudTalk Calls API
  phrasing_intents:
  - id: getCallsIndexJson
    intent: List call history
    question: How do I see all the calls made to a particular contact?
  - id: getCallsByCallId
    intent: Get a call's details
    question: What happened during a specific call, including the call flow and agents involved?
  - id: getCallsRecording{callId}Json
    intent: Download a call recording
    question: How do I download the WAV recording of a call?
  - id: deleteRecordingsDelete{callId}Json
    intent: Delete a call recording
    question: How do I permanently delete a call recording?
  - id: postCallsCreateJson
    intent: Make an outbound call
    question: How do I make an outbound call from a specific agent?
  - id: getStatisticsRealtimeGroupsJson
    intent: Get live group call statistics
    question: How many calls are answered versus unanswered in each group right now?
  phrasing_ops: 6
  slug: cloudtalk-calls-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: All data you can get about your campaigns.
  name: CloudTalk Campaigns API
  phrasing_intents:
  - id: getCampaignsIndexJson
    intent: List dialer campaigns
    question: Which campaigns are set up in the original CloudTalk dialer?
  - id: putCampaignsAddJson
    intent: Create a dialer campaign
    question: How do I create a new dialer campaign?
  - id: postCampaignsEdit{id}Json
    intent: Edit a dialer campaign
    question: Can I change the schedule or number of attempts on an existing dialer campaign?
  - id: deleteCampaignsDelete{id}Json
    intent: Delete a dialer campaign
    question: How do I delete a dialer campaign?
  phrasing_ops: 4
  slug: cloudtalk-campaigns-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: All data you can get about your contacts.
  name: CloudTalk Contacts API
  phrasing_intents:
  - id: getContactsIndexJson
    intent: List contacts
    question: How do I find contacts by keyword or tag?
  - id: putContactsAddJson
    intent: Create a contact
    question: How do I add a new contact with a phone number and email?
  - id: postContactsEdit{contactId}Json
    intent: Edit a contact
    question: How do I change an existing contact's company or address?
  - id: deleteContactsDelete{contactId}Json
    intent: Delete a contact
    question: How do I remove a contact from my account?
  - id: getContactsShow{contactId}Json
    intent: Inspect a contact
    question: What phone numbers, emails and tags does a contact have?
  - id: getContactsAttributesJson
    intent: List contact attributes
    question: Which custom attributes can I assign to a contact?
  - id: putContactsAddTags{contactId}Json
    intent: Add tags to a contact
    question: How do I tag an existing contact?
  - id: deleteContactsRemoveTags{contactId}Json
    intent: Remove tags from a contact
    question: How do I untag a contact?
  phrasing_ops: 16
  slug: cloudtalk-contacts-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: Conversation Intelligence data about your calls.
  name: CloudTalk Conversation Intelligence API
  phrasing_intents:
  - id: getAiCallsByCallIdSummary
    intent: Get the AI summary of a call
    question: Can I get an AI-generated summary of a completed call?
  - id: getAiCallsByCallIdOverallSentiment
    intent: Score a call's overall sentiment
    question: Was the caller happy or angry overall on a call?
  - id: getAiCallsByCallIdTalkListenRatio
    intent: Get each caller's talk-to-listen ratio
    question: How much did each caller talk versus listen on a call?
  - id: getAiCallsByCallIdTopics
    intent: List topics detected in a call
    question: What topics were discussed in a call?
  - id: getAiCallsByCallIdTranscription
    intent: Get a call's time-stamped transcript
    question: Can I see a verbatim transcript of a call with timestamps?
  - id: getAiCallsByCallIdSmartNotes
    intent: Get structured smart notes from a call
    question: What action items, decisions and open questions came out of a call?
  - id: getAiCallsByCallIdDetailsLink
    intent: Get a link to a call's analytics page
    question: Where can I see the call details in the analytics dashboard?
  phrasing_ops: 7
  slug: cloudtalk-conversation-intelligence-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: CueCards API ver. 1.0.2
  name: CloudTalk CueCard API
  phrasing_intents:
  - id: postCueCard
    intent: Push a cue card to an agent on a live call
    question: How do I show an agent a guidance card during a live call?
  phrasing_ops: 1
  slug: cloudtalk-cuecard-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: The Groups API from CloudTalk — 3 operation(s) for groups.
  name: CloudTalk Groups API
  phrasing_intents:
  - id: getGroupsIndexJson
    intent: List agent groups
    question: What agent groups exist in my account?
  - id: putGroupsAddJson
    intent: Add an agent to a group
    question: How do I assign an agent to a group?
  - id: deleteGroupsDelete{agentId}Json
    intent: Remove an agent from a group
    question: How do I take an agent out of a group?
  phrasing_ops: 3
  slug: cloudtalk-groups-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: All data you can get about your numbers.
  name: CloudTalk Numbers API
  phrasing_intents:
  - id: getNumbersIndexJson
    intent: List phone numbers
    question: Which phone numbers are assigned to my account?
  - id: postNumbersEdit{id}Json
    intent: Route or rename a phone number
    question: How do I route an inbound number to a group or agent?
  - id: deleteNumbersClear{id}Json
    intent: Unregister a phone number
    question: How do I free up a number by clearing its route?
  phrasing_ops: 3
  slug: cloudtalk-numbers-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: Sms handling.
  name: CloudTalk Sms API
  phrasing_intents:
  - id: postSmsSendJson
    intent: Send an SMS or WhatsApp message
    question: How do I send a text message to a customer's phone number?
  phrasing_ops: 1
  slug: cloudtalk-sms-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: VoiceAgent API ver. 1.0.0
  name: CloudTalk VoiceAgent API
  phrasing_intents:
  - id: createVoiceAgentCall
    intent: Call a number with a VoiceAgent
    question: How do I make a VoiceAgent call to a customer's phone number?
  - id: killVoiceAgentOutbound
    intent: Stop outbound VoiceAgent dialing
    question: How do I stop a VoiceAgent's outbound calls in an emergency?
  - id: public-v1-list-voice-agents
    intent: List VoiceAgents
    question: Which VoiceAgents do I have set up?
  - id: public-v1-create-voice-agent
    intent: Create a VoiceAgent
    question: How do I create a VoiceAgent that answers inbound calls?
  - id: public-v1-get-voice-agent
    intent: Get a VoiceAgent
    question: What settings does one of my VoiceAgents have?
  - id: public-v1-replace-voice-agent
    intent: Replace a VoiceAgent
    question: How do I change the goal prompt of an existing VoiceAgent?
  - id: public-v1-delete-voice-agent
    intent: Delete a VoiceAgent
    question: How do I delete a VoiceAgent I no longer use?
  - id: public-v1-attach-voice-agent-knowledge-base
    intent: Attach a knowledge base to a VoiceAgent
    question: How do I give a VoiceAgent access to a knowledge base?
  phrasing_ops: 13
  slug: cloudtalk-voiceagent-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: The tags you create and assign to your contacts.
  name: CloudTalk Contact tags API
  phrasing_intents:
  - id: getTagsIndexJson
    intent: List contact tags
    question: What contact tags are defined in my account?
  - id: putTagsAddJson
    intent: Create a contact tag
    question: How do I create a new tag for contacts?
  - id: postTagsEdit{id}Json
    intent: Rename a contact tag
    question: Can I rename an existing contact tag?
  - id: deleteTagsDelete{id}Json
    intent: Delete a contact tag
    question: How do I remove a contact tag I no longer use?
  phrasing_ops: 4
  slug: cloudtalk-contact-tags-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: 'Partner API for the CloudTalk sales dialer — campaigns, campaign contacts, call scripts, surveys, disposition buttons, statistics and data exports. The Dialer is a newly released product surface: depe'
  name: CloudTalk Dialer API
  phrasing_intents:
  - id: publicCreateCampaign
    intent: Create a dialer campaign
    question: How do I create a dialer campaign?
  - id: publicListCampaigns
    intent: List dialer campaigns
    question: Which dialer campaigns does my company have?
  - id: publicGetCampaign
    intent: Get a dialer campaign
    question: What is the configuration of one dialer campaign?
  - id: publicPatchCampaign
    intent: Update a dialer campaign
    question: How do I rename a dialer campaign?
  - id: publicDeleteCampaign
    intent: Delete a dialer campaign
    question: How do I delete a dialer campaign?
  - id: publicReplaceCampaignAssociations
    intent: Replace a campaign's associations
    question: How do I change which queue groups a campaign draws from?
  - id: publicGetCampaignAssociations
    intent: Get a campaign's associations
    question: Which target tags, queue groups and agents are attached to a campaign?
  - id: publicReplaceCampaignDispositionButtons
    intent: Replace a campaign's disposition buttons
    question: How do I change the disposition buttons on a campaign?
  phrasing_ops: 27
  slug: cloudtalk-dialer-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: All other helper endpoints.
  name: CloudTalk Utilities API
  phrasing_intents:
  - id: getCountriesIndexJson
    intent: List countries recognised for blacklisting
    question: Which country IDs can I use when blacklisting a number?
  - id: getBlacklistIndexJson
    intent: List blacklisted numbers
    question: Which phone numbers are currently blacklisted?
  - id: putBlacklistAddJson
    intent: Blacklist a phone number
    question: How do I block a spam number from calling my account?
  - id: postBlacklistEdit{id}Json
    intent: Edit a blacklisted number
    question: Can I change the type of calls a blacklisted number is blocked for?
  - id: deleteBlacklistDelete{id}Json
    intent: Remove a number from the blacklist
    question: How do I unblock a number I blacklisted by mistake?
  phrasing_ops: 5
  slug: cloudtalk-utilities-api
- baseURL: https://my.cloudtalk.io/api
  baseurl_source: declared
  description: 'Manage webhook endpoints: subscriptions, signing secrets, test events and the delivery log. Endpoints created here and in the Dashboard are the same endpoints.'
  name: CloudTalk Webhooks API
  phrasing_intents:
  - id: public-v1-list-webhook-event-types
    intent: List webhook event types
    question: Which event types can I subscribe a webhook endpoint to?
  - id: public-v1-list-webhook-endpoints
    intent: List webhook endpoints
    question: What webhook endpoints have I set up?
  - id: public-v1-create-webhook-endpoint
    intent: Create a webhook endpoint
    question: How do I receive webhook events when a call ends?
  - id: public-v1-get-webhook-endpoint
    intent: Get a webhook endpoint
    question: What URL and event types does a given webhook endpoint subscribe to?
  - id: public-v1-update-webhook-endpoint
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: public-v1-delete-webhook-endpoint
    intent: Delete a webhook endpoint
    question: How do I stop webhook events being sent to an endpoint?
  - id: public-v1-get-webhook-endpoint-secret
    intent: Get a webhook endpoint's signing secret
    question: Where do I find the signing secret for a webhook endpoint?
  - id: public-v1-rotate-webhook-endpoint-secret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret of a webhook endpoint?
  phrasing_ops: 12
  slug: cloudtalk-webhooks-api
artifact_total: 42
asyncapis:
- description: ''
  name: Cloudtalk Webhooks
  slug: cloudtalk-webhooks
collections:
- collection_type: open
  name: CloudTalk Agents API
  slug: open-cloudtalk-agents-api
- collection_type: open
  name: CloudTalk Agents Bulks API
  slug: open-cloudtalk-bulks-api
- collection_type: open
  name: CloudTalk Agents Calls API
  slug: open-cloudtalk-calls-api
- collection_type: open
  name: CloudTalk Agents Campaigns API
  slug: open-cloudtalk-campaigns-api
- collection_type: open
  name: CloudTalk Agents Contacts API
  slug: open-cloudtalk-contacts-api
- collection_type: open
  name: CloudTalk Agents Conversation Intelligence API
  slug: open-cloudtalk-conversation-intelligence-api
- collection_type: open
  name: CloudTalk Agents CueCard API
  slug: open-cloudtalk-cuecard-api
- collection_type: open
  name: CloudTalk Agents Groups API
  slug: open-cloudtalk-groups-api
- collection_type: open
  name: CloudTalk Agents Numbers API
  slug: open-cloudtalk-numbers-api
- collection_type: open
  name: CloudTalk Agents Other API
  slug: open-cloudtalk-other-api
- collection_type: open
  name: CloudTalk Agents Sms API
  slug: open-cloudtalk-sms-api
- collection_type: open
  name: CloudTalk Agents Tags API
  slug: open-cloudtalk-tags-api
- collection_type: open
  name: CloudTalk Agents VoiceAgent API
  slug: open-cloudtalk-voiceagent-api
common:
- group: other
  href: https://artifacts.apis.io/cloudtalk/capabilities/cloudtalk-capability-edges.yml
  title: CloudTalk Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudtalk-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cloudtalk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudtalk.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cloudtalk.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cloudtalk.io/en/collections/441737-getting-started-with-cloudtalk
- group: operate
  title: ''
  type: Support
  url: https://help.cloudtalk.io/en/
- group: company
  title: ''
  type: Blog
  url: https://www.cloudtalk.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CloudTalk-io
- group: operate
  title: ''
  type: Roadmap
  url: https://releases.cloudtalk.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudtalk.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudtalk.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.cloudtalk.io/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudtalk.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudtalk.io/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/cloudtalk/authentication/cloudtalk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudtalk-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudtalk/conventions/cloudtalk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudtalk-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cloudtalk/rate-limits/cloudtalk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudtalk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudtalk/plans/cloudtalk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudtalk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudtalk/changelog/cloudtalk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudtalk-changelog.yml
- group: build
  href: https://artifacts.apis.io/cloudtalk/packages/cloudtalk-packages.yml
  title: ''
  type: Packages
  url: packages/cloudtalk-packages.yml
- group: design
  href: https://artifacts.apis.io/cloudtalk/errors/cloudtalk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudtalk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudtalk/lifecycle/cloudtalk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudtalk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudtalk/conformance/cloudtalk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudtalk-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cloudtalk.io/
- group: auth
  href: https://artifacts.apis.io/cloudtalk/security/cloudtalk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudtalk-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.cloudtalk.io/
- group: auth
  href: https://artifacts.apis.io/cloudtalk/security/cloudtalk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudtalk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudtalk/security/cloudtalk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudtalk-domain-security.yml
- group: design
  href: https://artifacts.apis.io/cloudtalk/data-model/cloudtalk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudtalk-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudtalk/asyncapi/cloudtalk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudtalk-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cloudtalk/mcp/cloudtalk-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cloudtalk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudtalk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cloudtalk/llms/cloudtalk-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudtalk-help-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudtalk/llms/cloudtalk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudtalk-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudtalk/overlays/cloudtalk-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudtalk-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloudtalk/agentic-access/cloudtalk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudtalk-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudtalk.io
- group: commercial
  href: https://artifacts.apis.io/cloudtalk/terms/cloudtalk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudtalk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudtalk/privacy/cloudtalk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudtalk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudtalk/compliance/cloudtalk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cloudtalk-compliance.yml
- group: other
  href: https://artifacts.apis.io/cloudtalk/eligibility/cloudtalk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudtalk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudtalk/ai-preferences/cloudtalk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudtalk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudtalk/data-license/cloudtalk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudtalk-data-license.yml
created: '2026-07-17'
description: CloudTalk is an AI-powered cloud call center and business phone system (CCaaS) for sales and customer support teams, backed by Point Nine. Its public REST API (served at https://my.cloudtalk.io/api, published as OpenAPI 3.0.1 version 1.7) lets developers automate calls, contacts, agents, groups, phone numbers, campaigns, tags, SMS, blacklists and notes, and read Conversation Intelligence data — transcription, sentiment, topics, talk-listen ratio and smart notes — plus initiate VoiceAgent calls. Authentication is HTTPS-only HTTP Basic Auth using an API Access Key ID and Secret; responses are JSON, paginated with a Collections Envelope, and rate limited to 60 requests per minute per company. Events are delivered through Workflow Automation triggers (native and virtual webhooks) rather than the REST API.
finops:
- has_sources: true
  method: derived
  name: CloudTalk Finops
  primary_unit: user
  service_category: ''
  slug: cloudtalk-finops
  template: false
image: https://www.cloudtalk.sk/files/social/1/Share-Img.png
layout: provider
modified: '2026-08-14'
name: CloudTalk
nav: Providers
network: true
overview: 'CloudTalk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, Bulks API, Calls API, and 12 more. Tagged areas include Company, Communications, Voice, VoIP, and Call Center.


  The CloudTalk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CloudTalk''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: CloudTalk Plans Pricing
  plan_count: 15
  slug: cloudtalk-plans-pricing
- name: CloudTalk Price Estimates
  plan_count: 0
  slug: cloudtalk-price-estimates
random_paper: 3
rate_limits:
- limit_count: 1
  name: CloudTalk Rate Limits
  slug: cloudtalk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: CloudTalk API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 13
  slug: cloudtalk-rules
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.74
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 70.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 78.6
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudtalk/cloudtalk-2026-07-25T205712.png
security:
- kind: authentication
  name: CloudTalk Authentication
  slug: cloudtalk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CloudTalk Domain Security
  slug: cloudtalk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CloudTalk Vulnerability Disclosure
  slug: cloudtalk-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: CloudTalk Trust Center
  slug: cloudtalk-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: Get CloudTalk Conversation Intelligence for a call
  slug: cloudtalk-conversation-intelligence
  url: https://artifacts.apis.io/cloudtalk/skills/cloudtalk-conversation-intelligence.md
- name: Make an outbound CloudTalk call
  slug: cloudtalk-make-outbound-call
  url: https://artifacts.apis.io/cloudtalk/skills/cloudtalk-make-outbound-call.md
- name: Manage CloudTalk contacts
  slug: cloudtalk-manage-contacts
  url: https://artifacts.apis.io/cloudtalk/skills/cloudtalk-manage-contacts.md
slug: cloudtalk
tags:
- Company
- Communications
- Voice
- VoIP
- Call Center
- Contact Center
- CCaaS
- Telephony
- SMS
- Conversation Intelligence
website: https://www.cloudtalk.io
---
