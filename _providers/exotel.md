---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Exotel Agentic Access
  operation_count: 12
  slug: exotel-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: wss://your-bot-host.example.com
  baseurl_source: declared
  description: Documented WebSocket (wss://) voice-streaming API. When a call reaches a Voicebot or Stream applet, Exotel opens a secure WebSocket to your endpoint and streams base64 linear-PCM audio in ~100 ms fram
  name: Exotel AgentStream Voice Streaming API
  slug: exotel-agentstream-voice-streaming-api
- baseURL: https://api.exotel.com/v1/Accounts
  baseurl_source: declared
  description: Retrieve details of past and in-progress calls.
  name: Exotel Call Details API
  phrasing_intents:
  - id: getCallDetails
    intent: Get a single call's details
    question: How long did a specific call last and how much did it cost?
  - id: listCalls
    intent: List calls in an account
    question: Which calls did my account make or receive on a given day?
  phrasing_ops: 2
  slug: exotel-call-details-api
- baseURL: https://api.exotel.com/v1/Accounts
  baseurl_source: declared
  description: Create and manage bulk outbound call campaigns (v2).
  name: Exotel Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List outbound call campaigns
    question: Which outbound call campaigns do I have set up?
  - id: createCampaign
    intent: Create an outbound calling campaign
    question: How do I dial a list of numbers in bulk with my own caller ID?
  - id: getCampaign
    intent: Get a calling campaign's status
    question: Is my calling campaign running or paused?
  - id: updateCampaign
    intent: Pause, resume or reconfigure a campaign
    question: Can I pause an outbound campaign without deleting it?
  - id: deleteCampaign
    intent: Delete a campaign
    question: How do I permanently remove a campaign?
  - id: getCampaignCallDetails
    intent: List calls made by a campaign
    question: Which numbers did my calling campaign dial and what was the outcome for each?
  phrasing_ops: 6
  slug: exotel-campaigns-api
- baseURL: https://api.exotel.com/v1/Accounts
  baseurl_source: declared
  description: Look up telecom metadata for phone numbers.
  name: Exotel Numbers API
  phrasing_intents:
  - id: getNumberMetadata
    intent: Look up telecom metadata for an Indian number
    question: Which operator and circle is a given Indian phone number on?
  phrasing_ops: 1
  slug: exotel-numbers-api
- baseURL: https://api.exotel.com/v1/Accounts
  baseurl_source: declared
  description: Send SMS and retrieve message details.
  name: Exotel SMS API
  phrasing_intents:
  - id: sendSms
    intent: Send an SMS
    question: How do I SMS a customer from my Exotel number?
  - id: getSmsDetails
    intent: Check an SMS delivery status
    question: Was a particular SMS delivered to the recipient?
  phrasing_ops: 2
  slug: exotel-sms-api
- baseURL: https://api.exotel.com/v1/Accounts
  baseurl_source: declared
  description: Place and control outbound voice calls.
  name: Exotel Voice API
  phrasing_intents:
  - id: connectCall
    intent: Place an outbound call or connect to a call flow
    question: How do I make Exotel call one number and then connect it to another?
  phrasing_ops: 1
  slug: exotel-voice-api
artifact_total: 20
asyncapis:
- description: Exotel AgentStream (also surfaced through the Voicebot and Stream applets) is a documented public WebSocket API for real-time voice media streaming during a call. When a call hits a Voicebot/Stream ap
  name: Exotel AgentStream Voice Streaming API
  slug: exotel-asyncapi
collections:
- collection_type: open
  name: Exotel Call Details API
  slug: open-exotel-call-details-api
- collection_type: open
  name: Exotel Call Details Campaigns API
  slug: open-exotel-campaigns-api
- collection_type: open
  name: Exotel Call Details Numbers API
  slug: open-exotel-numbers-api
- collection_type: open
  name: Exotel Call Details SMS API
  slug: open-exotel-sms-api
- collection_type: open
  name: Exotel Call Details Voice API
  slug: open-exotel-voice-api
- collection_type: open
  name: Exotel API
  slug: open-exotel
common:
- group: other
  href: https://artifacts.apis.io/exotel/capabilities/exotel-capability-edges.yml
  title: Exotel Business Capability Map
  type: CapabilityMap
  url: capabilities/exotel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exotel/agentic-access/exotel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exotel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/exotel/security/exotel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exotel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/exotel/authentication/exotel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exotel-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exotel
- group: company
  title: ''
  type: Website
  url: https://exotel.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.exotel.com
- group: commercial
  href: https://artifacts.apis.io/exotel/plans/exotel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exotel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/exotel/rate-limits/exotel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exotel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exotel/finops/exotel-finops.yml
  title: ''
  type: FinOps
  url: finops/exotel-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://exotel.com/blog/
created: '2026-07-12'
description: Exotel is an Indian cloud telephony and customer-engagement (CPaaS) platform offering programmable voice, SMS, virtual numbers (ExoPhones), IVR/call flows, call campaigns, and call-center tooling. Its Twilio-style REST APIs place outbound calls (connect two numbers or connect a number to a call flow), send SMS, return call and number metadata, and manage campaigns, over region-specific subdomains (api.exotel.com for Singapore, api.in.exotel.com for Mumbai/India) using HTTP Basic auth with an API Key and API Token. Exotel AgentStream adds a documented WebSocket voice-streaming API for real-time voicebots.
finops:
- has_sources: true
  method: generated
  name: Exotel Finops
  primary_unit: ''
  service_category: Communications and Telephony
  slug: exotel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exotel.png
layout: provider
modified: '2026-07-12'
name: Exotel
nav: Providers
network: true
overview: 'Exotel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AgentStream Voice Streaming API, Call Details API, Campaigns API, and 3 more. Tagged areas include Cloud Telephony, Voice, SMS, India, and CPaaS.


  The Exotel catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Exotel''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Exotel Plans Pricing
  plan_count: 4
  slug: exotel-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Exotel Rate Limits
  slug: exotel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Exotel — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: exotel-asyncapi-spectral-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.92
      facet: regulatory
      mean: 20.4
      score: 7.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 56.4
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/exotel/exotel-2026-07-25T213905.png
security:
- kind: authentication
  name: Exotel Authentication
  slug: exotel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Exotel Domain Security
  slug: exotel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exotel
tags:
- Cloud Telephony
- Voice
- SMS
- India
- CPaaS
- Call Center
- IVR
- Numbers
- Communications
- Customer Engagement
- Real-Time
website: https://exotel.com
---
