---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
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
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: engageSPARK Agentic Access
  operation_count: 23
  slug: engagespark-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.engagespark.com
  baseurl_source: declared
  description: The Balance API from engageSPARK — 1 operation(s) for balance.
  name: engageSPARK Balance API
  phrasing_intents:
  - id: getOrgBalance
    intent: Get an organization's balance
    question: How much money is left in my organization's account?
  phrasing_ops: 1
  slug: engagespark-balance-api
- baseURL: https://api.engagespark.com
  baseurl_source: declared
  description: The Campaigns API from engageSPARK — 2 operation(s) for campaigns.
  name: engageSPARK Campaigns API
  phrasing_intents:
  - id: subscribeContact
    intent: Subscribe a contact to a campaign
    question: How do I add a phone number to a drip campaign?
  - id: unsubscribeContact
    intent: Unsubscribe a contact from a campaign
    question: How do I stop a contact from receiving a campaign?
  phrasing_ops: 2
  slug: engagespark-campaigns-api
- baseURL: https://api.engagespark.com
  baseurl_source: declared
  description: The Contacts API from engageSPARK — 2 operation(s) for contacts.
  name: engageSPARK Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts in an organization
    question: How do I find all the contacts in my organization?
  - id: createContact
    intent: Add a new contact to an organization
    question: How do I add a new person to my organization's contact list?
  - id: getContact
    intent: Get a single contact's details
    question: What groups and segments is a particular contact in?
  - id: updateContact
    intent: Update an existing contact
    question: How do I change a contact's phone number or name?
  - id: deleteContact
    intent: Delete a contact from an organization
    question: How do I remove a contact from my organization?
  phrasing_ops: 5
  slug: engagespark-contacts-api
- baseURL: https://api.engagespark.com
  baseurl_source: declared
  description: The Files API from engageSPARK — 2 operation(s) for files.
  name: engageSPARK Files API
  phrasing_intents:
  - id: getFileList
    intent: List an organization's stored files
    question: Which files are stored in my organization?
  - id: uploadFile
    intent: Upload files to storage
    question: How do I upload audio files for transcription?
  - id: downloadFile
    intent: Download a stored file
    question: How do I download a file by its filename?
  - id: updateFile
    intent: Update a file's transcript
    question: Can I add or change a file's audio transcript?
  - id: deleteFile
    intent: Delete a stored file
    question: How do I delete a file from storage?
  phrasing_ops: 5
  slug: engagespark-files-api
- baseURL: https://api.engagespark.com
  baseurl_source: declared
  description: The SMS API from engageSPARK — 4 operation(s) for sms.
  name: engageSPARK SMS API
  phrasing_intents:
  - id: sendSmsContact
    intent: Send an SMS to a contact
    question: How do I send a personalized SMS to a contact and create the contact if it doesn't exist?
  - id: sendSmsPhonenumber
    intent: Send a text message to a phone number
    question: How do I text a customer's phone number without adding them as a contact?
  - id: getSmsList
    intent: List an organization's SMS messages
    question: Which SMS messages has my organization sent?
  - id: getSms
    intent: Get one SMS message
    question: What was the delivery status of a specific SMS?
  phrasing_ops: 4
  slug: engagespark-sms-api
- baseURL: https://api.engagespark.com
  baseurl_source: declared
  description: The Top-Up API from engageSPARK — 3 operation(s) for top-up.
  name: engageSPARK Top-Up API
  phrasing_intents:
  - id: sendOrgTopup
    intent: Send airtime top-up to a phone number
    question: How do I send prepaid airtime to a phone number?
  - id: getOrgTopupsList
    intent: List an organization's top-ups
    question: Which airtime top-ups has my organization sent?
  - id: getOrgTopups
    intent: Get one top-up
    question: What happened to a specific top-up?
  phrasing_ops: 3
  slug: engagespark-top-up-api
- baseURL: https://api.engagespark.com
  baseurl_source: declared
  description: The Whats App API from engageSPARK — 3 operation(s) for whats app.
  name: engageSPARK Whats App API
  phrasing_intents:
  - id: sendWhatsAppContact
    intent: Send a WhatsApp message to a contact
    question: How do I send a WhatsApp message to a customer through engageSPARK?
  - id: getWhatsAppList
    intent: List WhatsApp messages for an organization
    question: Which WhatsApp messages has my organization sent or received?
  - id: getWhatsApp
    intent: Get a WhatsApp message by ID
    question: What was the delivery status of a specific WhatsApp message?
  phrasing_ops: 3
  slug: engagespark-whats-app-api
artifact_total: 26
asyncapis:
- description: ''
  name: Engagespark Webhooks
  slug: engagespark-webhooks
collections:
- collection_type: open
  name: engageSPARK Balance API
  slug: open-engagespark-balance-api
- collection_type: open
  name: engageSPARK Balance Campaigns API
  slug: open-engagespark-campaigns-api
- collection_type: open
  name: engageSPARK Balance Contacts API
  slug: open-engagespark-contacts-api
- collection_type: open
  name: engageSPARK Balance Files API
  slug: open-engagespark-files-api
- collection_type: open
  name: engageSPARK Balance SMS API
  slug: open-engagespark-sms-api
- collection_type: open
  name: engageSPARK Balance Top-Up API
  slug: open-engagespark-top-up-api
- collection_type: open
  name: engageSPARK Balance WhatsApp API
  slug: open-engagespark-whatsapp-api
common:
- group: commercial
  href: https://artifacts.apis.io/engagespark/plans/engagespark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engagespark-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/engagespark/capabilities/engagespark-capability-edges.yml
  title: engageSPARK Business Capability Map
  type: CapabilityMap
  url: capabilities/engagespark-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/engagespark/mcp/engagespark-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/engagespark-mcp.yml
- group: other
  href: https://artifacts.apis.io/engagespark/overlays/engagespark-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/engagespark-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/engagespark/agentic-access/engagespark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/engagespark-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/engagespark/security/engagespark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engagespark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engagespark.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.engagespark.com/support/how-can-i-use-your-api/
- group: docs
  title: ''
  type: Documentation
  url: https://openapi.engagespark.com/
- group: docs
  title: ''
  type: APIReference
  url: https://openapi.engagespark.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.engagespark.com/support/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.engagespark.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.engagespark.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.engagespark.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.engagespark.com/register
- group: start
  title: ''
  type: Login
  url: https://app.engagespark.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.engagespark.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.engagespark.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/engagespark
- group: agent
  href: https://artifacts.apis.io/engagespark/llms/engagespark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engagespark-llms.txt
- group: agent
  href: https://artifacts.apis.io/engagespark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/engagespark/terms/engagespark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/engagespark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/engagespark/privacy/engagespark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/engagespark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/engagespark/eligibility/engagespark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/engagespark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/engagespark/ai-preferences/engagespark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/engagespark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/engagespark/data-license/engagespark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/engagespark-data-license.yml
created: '2026-07-17'
description: engageSPARK is a mobile messaging and engagement platform for reaching hard-to-reach populations in low- and middle-income countries at scale. It lets NGOs, researchers, microfinance institutions, and businesses run SMS, automated voice (IVR), WhatsApp, and pre-paid airtime top-up campaigns across 180+ countries without writing code, or programmatically through its HTTP API. The engageSPARK API (api.engagespark.com, v1) exposes token-authenticated endpoints for sending SMS, WhatsApp, and airtime top-ups, managing contacts and organizations, subscribing and unsubscribing contacts to voice and SMS campaigns, reading message and top-up history, checking organization balance, and managing files. Incoming-SMS and campaign-action webhooks let the platform push survey responses and inbound messages into external systems such as Salesforce or Qualtrics.
finops:
- has_sources: true
  method: derived
  name: engageSPARK Finops
  primary_unit: message
  service_category: ''
  slug: engagespark-finops
  template: false
image: https://www.engagespark.com/wp-content/uploads/2017/03/engagespark_logo_small.png
layout: provider
modified: '2026-07-19'
name: engageSPARK
nav: Providers
network: true
overview: 'engageSPARK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Balance API, Campaigns API, Contacts API, and 4 more. Tagged areas include Company, Messaging, SMS, Voice, and WhatsApp.


  The engageSPARK catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  engageSPARK''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: engageSPARK Plans Pricing
  plan_count: 10
  slug: engagespark-plans-pricing
- name: engageSPARK Price Estimates
  plan_count: 0
  slug: engagespark-price-estimates
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: engageSPARK API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 6
  slug: engagespark-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 20.4
      score: 13.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.79
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 60.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/engagespark/engagespark-2026-07-25T213341.png
security:
- kind: authentication
  name: engageSPARK Authentication
  slug: engagespark-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: engageSPARK Domain Security
  slug: engagespark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Subscribe a contact to a campaign
  slug: engagespark-campaign-subscription
  url: https://artifacts.apis.io/engagespark/skills/engagespark-campaign-subscription.md
- name: Manage contacts
  slug: engagespark-manage-contacts
  url: https://artifacts.apis.io/engagespark/skills/engagespark-manage-contacts.md
- name: Send an airtime top-up
  slug: engagespark-send-airtime-topup
  url: https://artifacts.apis.io/engagespark/skills/engagespark-send-airtime-topup.md
- name: Send and track an SMS
  slug: engagespark-send-sms
  url: https://artifacts.apis.io/engagespark/skills/engagespark-send-sms.md
slug: engagespark
tags:
- Company
- Messaging
- SMS
- Voice
- WhatsApp
- Airtime
- Communications
- CPaaS
- Surveys
- International Development
website: https://engagespark.com
---
