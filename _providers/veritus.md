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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.veritus.com/api/v1
  baseurl_source: declared
  description: The Calls API from Veritus — 2 operation(s) for calls.
  name: Veritus Calls API
  phrasing_intents:
  - id: postCallsBulk
    intent: Call many customers in one request
    question: How do I call a batch of customers in one request?
  - id: postCallsGetSignedUrl
    intent: Get a signed URL for a call recording
    question: How do I get a download link for a call recording?
  phrasing_ops: 2
  slug: veritus-calls-api
- baseURL: https://app.veritus.com/api/v1
  baseurl_source: declared
  description: The Clients API from Veritus — 1 operation(s) for clients.
  name: Veritus Clients API
  phrasing_intents:
  - id: getClients
    intent: List clients
    question: Which clients are set up under my organization?
  phrasing_ops: 1
  slug: veritus-clients-api
- baseURL: https://app.veritus.com/api/v1
  baseurl_source: declared
  description: The Customers API from Veritus — 12 operation(s) for customers.
  name: Veritus Customers API
  phrasing_intents:
  - id: postCustomers
    intent: Create a customer
    question: How do I add a new customer to Veritus so I can call or drip them?
  - id: postCustomersBulk
    intent: Create many customers at once
    question: Can I bulk import a list of customers in one request?
  - id: patchCustomersByCustomerId
    intent: Update a customer's details
    question: How do I change a customer's phone number or email?
  - id: postCustomersByCustomerIdDripCampaigns
    intent: Enroll a customer in a drip campaign
    question: How do I start a drip campaign for a customer?
  - id: postCustomersByCustomerIdCalls
    intent: Make an outbound call to a customer
    question: How do I call a customer with a specific agent?
  - id: deleteCustomersByCustomerIdDripCampaignsByDripCampaignId
    intent: Cancel a drip campaign
    question: How do I stop a drip campaign for a customer?
  - id: postCustomersByCustomerIdInteractionsSmsImport
    intent: Import an SMS conversation for a customer
    question: Can I import an SMS message a customer sent us into a thread?
  - id: postCustomersByCustomerIdInteractionsSmsImportBulk
    intent: Import many SMS interactions at once
    question: Can I bulk import a series of SMS messages for a customer?
  phrasing_ops: 12
  slug: veritus-customers-api
- baseURL: https://app.veritus.com/api/v1
  baseurl_source: declared
  description: The Interactions API from Veritus — 1 operation(s) for interactions.
  name: Veritus Interactions API
  phrasing_intents:
  - id: postInteractionsByInteractionIdAnalyze
    intent: Analyze an interaction for outcome variables
    question: Can I extract outcome variables from a customer interaction on demand?
  phrasing_ops: 1
  slug: veritus-interactions-api
- baseURL: https://app.veritus.com/api/v1
  baseurl_source: declared
  description: The Veritus API API from Veritus — 0 operation(s) for veritus api.
  name: Veritus API
  slug: veritus-veritus-api-api
artifact_total: 17
asyncapis:
- description: Outbound webhooks Veritus Agent POSTs to a subscriber-supplied URL when calls complete or drip-campaign events occur. Payloads are signed with HMAC SHA-256. Register a webhook by supplying `webhook.ur
  name: Veritus Agent Webhooks
  slug: veritus-webhooks-asyncapi
collections:
- collection_type: open
  name: Veritus Calls API
  slug: open-veritus-calls-api
- collection_type: open
  name: Veritus Calls Clients API
  slug: open-veritus-clients-api
- collection_type: open
  name: Veritus Calls Customers API
  slug: open-veritus-customers-api
- collection_type: open
  name: Veritus Calls Interactions API
  slug: open-veritus-interactions-api
common:
- group: other
  href: https://artifacts.apis.io/veritus/capabilities/veritus-capability-edges.yml
  title: Veritus Business Capability Map
  type: CapabilityMap
  url: capabilities/veritus-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://veritus.com/insights/
- group: agent
  href: https://artifacts.apis.io/veritus/mcp/veritus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/veritus-mcp.yml
- group: other
  href: https://artifacts.apis.io/veritus/overlays/veritus-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/veritus-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://veritus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.veritus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.veritus.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.veritus.com/try
- group: start
  title: ''
  type: Login
  url: https://app.veritus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veritus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veritus.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veritus-agent
- group: auth
  href: https://artifacts.apis.io/veritus/authentication/veritus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veritus-authentication.yml
- group: design
  href: https://artifacts.apis.io/veritus/conventions/veritus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/veritus-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.veritus.com/
- group: docs
  href: https://artifacts.apis.io/veritus/asyncapi/veritus-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/veritus-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/veritus/asyncapi/veritus-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/veritus-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/veritus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/veritus/security/veritus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/veritus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/veritus/security/veritus-trust-center.yml
  title: ''
  type: Compliance
  url: security/veritus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/veritus/security/veritus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/veritus/terms/veritus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veritus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veritus/privacy/veritus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veritus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/veritus/eligibility/veritus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/veritus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/veritus/ai-preferences/veritus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/veritus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/veritus/data-license/veritus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/veritus-data-license.yml
created: '2026-07-17'
description: Veritus (Veritus Agent) is a San Francisco fintech (Y Combinator S2025) building compliant, voice-first AI agents for the consumer-lending lifecycle - origination, servicing, and collections. Its omnichannel platform places AI voice calls, SMS, and email to borrowers, running every contact through a built-in compliance engine (respectful hours, frequency limits, cease-and-desist, model-validation notices) before outreach. The REST API (OpenAPI 3.1, bearer auth, isolated sandbox and production environments, HMAC-signed webhooks) lets lenders, servicers, and collections agencies create customers, place compliance-checked calls, run omnichannel drip campaigns, import and analyze SMS/email interactions, and retrieve call recordings.
image: https://veritus.com/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: Veritus
nav: Providers
network: true
overview: 'Veritus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Calls API, Clients API, Customers API, and 2 more. Tagged areas include Company, Fintech, Consumer Lending, Collection, and AI Agents.


  The Veritus catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Veritus'' developer surface includes engineering blog, documentation, signup flow, authentication, and 22 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Veritus API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 6
  slug: veritus-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 17.9
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.85
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 49.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/veritus/veritus-2026-08-17T082732.png
security:
- kind: authentication
  name: Veritus Authentication
  slug: veritus-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Veritus Domain Security
  slug: veritus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Veritus Trust Center
  slug: veritus-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, PCI DSS, HIPAA, EU AI Act
skill_count: 3
skills:
- name: veritus-drip-campaign
  slug: veritus-drip-campaign
  url: https://artifacts.apis.io/veritus/skills/veritus-drip-campaign.md
- name: veritus-import-analyze-interaction
  slug: veritus-import-analyze-interaction
  url: https://artifacts.apis.io/veritus/skills/veritus-import-analyze-interaction.md
- name: veritus-outbound-call
  slug: veritus-outbound-call
  url: https://artifacts.apis.io/veritus/skills/veritus-outbound-call.md
slug: veritus
tags:
- Company
- Fintech
- Consumer Lending
- Collection
- AI Agents
- Voice AI
- Communications
- Compliance
- Debt Collection
website: https://veritus.com/
---
