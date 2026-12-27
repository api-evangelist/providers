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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 4
  name: Ozonetel Agentic Access
  operation_count: 50
  slug: ozonetel-agentic-access
  summary_line: 50 operations · 34 acting · 4 human-in-the-loop
api_count: 93
apis:
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The Agent API from Ozonetel — 3 operation(s) for agent.
  name: Ozonetel Agent API
  phrasing_intents:
  - id: postCAServicesAgentAuthenticationV2IndexPhp
    intent: Log an agent in or out
    question: How do I log an agent into CloudAgent?
  - id: postCaApisChangeAgentState
    intent: Change an agent's state
    question: How do I put an agent on pause?
  - id: postCaApisReleaseFwpNumber
    intent: Release an agent's phone number
    question: How do I release a phone number assigned to an agent?
  phrasing_ops: 3
  slug: ozonetel-agent-api
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The AHT API from Ozonetel — 1 operation(s) for aht.
  name: Ozonetel AHT API
  phrasing_intents:
  - id: getCaApisAht
    intent: Get average handling time for an agent or campaign
    question: What is the average handling time for a specific agent?
  phrasing_ops: 1
  slug: ozonetel-aht-api
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The Campaign API from Ozonetel — 4 operation(s) for campaign.
  name: Ozonetel Campaign API
  phrasing_intents:
  - id: postCaApisAddCampaignData
    intent: Add a phone number to a campaign
    question: How do I add a single phone number to an outbound campaign?
  - id: addCampaignDataBulkV4
    intent: Add many phone numbers to a campaign
    question: Can I bulk add a list of phone numbers to a campaign?
  - id: postCaApisCampaignsLookupPhoneNumber
    intent: Find which campaigns a phone number is in
    question: Which campaigns does a given phone number belong to?
  - id: postAPIServicesCampaignControlOutbound
    intent: Create an outbound dialing campaign
    question: How do I create a new outbound dialing campaign?
  phrasing_ops: 4
  slug: ozonetel-campaign-api
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The Campaign Reports API from Ozonetel — 1 operation(s) for campaign reports.
  name: Ozonetel Campaign Reports API
  phrasing_intents:
  - id: getCaApisAbandonCalls
    intent: Get abandoned calls for a campaign
    question: Which callers hung up before the agent answered?
  phrasing_ops: 1
  slug: ozonetel-campaign-reports-api
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The Chat Campaign API from Ozonetel — 1 operation(s) for chat campaign.
  name: Ozonetel Chat Campaign API
  phrasing_intents:
  - id: postAPIServicesCampaignControlChat
    intent: Create a chat campaign
    question: How do I set up a chat campaign with IVR and skills?
  phrasing_ops: 1
  slug: ozonetel-chat-campaign-api
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The default API from Ozonetel — 36 operation(s) for default.
  name: Ozonetel Default API
  phrasing_intents:
  - id: postCloudAgentRestAPIIndexPhpAddCampaignBulkDataV4AddBulkDataFormatJson
    intent: Add bulk data to a campaign
    question: How do I upload a batch of contacts into a campaign?
  - id: postCaApisCATokenGenerateToken
    intent: Generate a call control token
    question: How do I get a token to control calls from my app?
  - id: postCaApisAgentDetails
    intent: Get an agent's details
    question: What are the details of a specific agent?
  - id: postCaApisAgentManualDial
    intent: Dial a number from the agent interface
    question: How does an agent manually dial a customer number?
  - id: getCaApisGetAvailableCampaigns
    intent: List campaigns available to dial
    question: Which campaigns can I dial from the agent interface?
  - id: postCaApisCallControlV4
    intent: Control a call in a conference
    question: How do I mute or transfer a call during a conference?
  - id: getCAServicesCallRecordPhp
    intent: Pause or resume a call recording
    question: How do I pause a call recording?
  - id: postCaApisCreateAgent
    intent: Create an agent
    question: How do I add a new agent to the system?
  phrasing_ops: 37
  slug: ozonetel-default-api
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The Disposition API from Ozonetel — 1 operation(s) for disposition.
  name: Ozonetel Disposition API
  phrasing_intents:
  - id: postCaApisDispositionAPIV2
    intent: Get a campaign's dispositions
    question: What dispositions are set up for a campaign?
  phrasing_ops: 1
  slug: ozonetel-disposition-api
- baseURL_template: https://{domainname}/
  baseurl_source: spec_template
  description: The Reports API from Ozonetel — 1 operation(s) for reports.
  name: Ozonetel Reports API
  phrasing_intents:
  - id: postCaReportsSummaryReport
    intent: Summarize agent states over a date range
    question: How do I get a summary of an agent's state over a date range?
  phrasing_ops: 1
  slug: ozonetel-reports-api
- baseURL: https://smsapi1.ozonetel.com/
  baseurl_source: declared
  description: The SMS API from Ozonetel — 1 operation(s) for sms.
  name: Ozonetel SMS API
  phrasing_intents:
  - id: postOzonetelSMSApiPhp?action=sendBulkSMS
    intent: Send a bulk SMS
    question: How do I send the same text to many mobile numbers at once?
  phrasing_ops: 1
  slug: ozonetel-sms-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/ozonetel/capabilities/ozonetel-capability-edges.yml
  title: Ozonetel Business Capability Map
  type: CapabilityMap
  url: capabilities/ozonetel-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ozonetel/vendors/ozonetel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ozonetel-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ozonetel/agentic-access/ozonetel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ozonetel-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ozonetel/rules/ozonetel-rules.yml
  title: ''
  type: Spectral
  url: rules/ozonetel-rules.yml
- group: design
  href: https://artifacts.apis.io/ozonetel/vocabulary/ozonetel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ozonetel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ozonetel/errors/ozonetel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ozonetel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ozonetel/conformance/ozonetel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ozonetel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ozonetel/llms/ozonetel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ozonetel-llms.txt
- group: other
  href: https://artifacts.apis.io/ozonetel/hosts/ozonetel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ozonetel-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://ozonetel.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ozonetel.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://ozonetel.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ozonetel.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ozonetel.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://ozonetel.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ozonetel.com/
- group: auth
  href: https://artifacts.apis.io/ozonetel/authentication/ozonetel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ozonetel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ozonetel/security/ozonetel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ozonetel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ozonetel.com/
- group: commercial
  href: https://artifacts.apis.io/ozonetel/terms/ozonetel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ozonetel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ozonetel/privacy/ozonetel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ozonetel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ozonetel/compliance/ozonetel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ozonetel-compliance.yml
coverage:
  checked: '2026-10-28'
  detail: Provider documentation does not expose a machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://docs.ozonetel.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Ozonetel provides a unified customer experience (CX) platform that powers over 300,000 agents to handle more than 7 billion customer interactions each year across voice, messaging, email, and social channels. Trusted by 3,500+ customers, the cloud‑based solution offers omnichannel routing, AI‑driven analytics, and scalable contact‑center capabilities for enterprises worldwide.
image: https://ozonetel.com/wp-content/uploads/2025/05/Picture8.png
layout: provider
modified: '2026-10-28'
name: Ozonetel
nav: Providers
network: true
overview: 'Ozonetel publishes 93 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API, AHT API, Campaign API, and 6 more. Tagged areas include Company, CX Platform, Cloud Communications, and Contact Center.


  The Ozonetel catalog on APIs.io includes 1 Spectral governance ruleset.


  Ozonetel''s developer surface includes support, engineering blog, documentation, authentication, and 18 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Ozonetel API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: ozonetel-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.24
  coverage:
    artifact_dirs: 23
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 27.9
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ozonetel/ozonetel-2026-11-03T140858.png
security:
- kind: authentication
  name: Ozonetel Authentication
  slug: ozonetel-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Ozonetel Domain Security
  slug: ozonetel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ozonetel
tags:
- Company
- CX Platform
- Cloud Communications
- Contact Center
website: https://ozonetel.com/
---
