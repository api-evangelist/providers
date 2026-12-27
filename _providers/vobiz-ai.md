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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 10
  name: Vobiz Agentic Access
  operation_count: 112
  slug: vobiz-ai-agentic-access
  summary_line: 112 operations · 69 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Manage your account details and credentials
  name: Vobiz Account API
  slug: vobiz-ai-account-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Manage voice and messaging applications with webhook URLs
  name: Vobiz Applications API
  slug: vobiz-ai-applications-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Audio Streams API from Vobiz — 2 operation(s) for audio streams.
  name: Vobiz Audio Streams API
  slug: vobiz-ai-audio-streams-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Retrieve balance and transaction history
  name: Vobiz Balance API
  slug: vobiz-ai-balance-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Make and manage outbound calls
  name: Vobiz Calls API
  slug: vobiz-ai-calls-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Call detail records and history
  name: Vobiz CDR API
  slug: vobiz-ai-cdr-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Manage conference calls and members
  name: Vobiz Conference API
  slug: vobiz-ai-conference-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Conference Members API from Vobiz — 1 operation(s) for conference members.
  name: Vobiz Conference Members API
  slug: vobiz-ai-conference-members-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Conference Recording API from Vobiz — 1 operation(s) for conference recording.
  name: Vobiz Conference Recording API
  slug: vobiz-ai-conference-recording-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Conferences API from Vobiz — 2 operation(s) for conferences.
  name: Vobiz Conferences API
  slug: vobiz-ai-conferences-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Credentials API from Vobiz — 3 operation(s) for credentials.
  name: Vobiz Credentials API
  slug: vobiz-ai-credentials-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The DTMF API from Vobiz — 1 operation(s) for dtmf.
  name: Vobiz DTMF API
  slug: vobiz-ai-dtmf-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Manage SIP endpoints for IP phones, softphones, and SIP clients
  name: Vobiz Endpoints API
  slug: vobiz-ai-endpoints-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The IP Access Control List API from Vobiz — 3 operation(s) for ip access control list.
  name: Vobiz IP Access Control List API
  slug: vobiz-ai-ip-access-control-list-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Retrieve and control in-progress calls
  name: Vobiz Live Calls API
  slug: vobiz-ai-live-calls-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Origination URI API from Vobiz — 3 operation(s) for origination uri.
  name: Vobiz Origination URI API
  slug: vobiz-ai-origination-uri-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Reseller and white-label endpoints for managing customer sub-accounts, balance transfers, transactions, CDRs, and DIDs across your partner ecosystem
  name: Vobiz Partner API
  slug: vobiz-ai-partner-api-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Manage phone numbers on your account
  name: Vobiz Phone Numbers API
  slug: vobiz-ai-phone-numbers-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Play Audio API from Vobiz — 1 operation(s) for play audio.
  name: Vobiz Play Audio API
  slug: vobiz-ai-play-audio-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Record Calls API from Vobiz — 1 operation(s) for record calls.
  name: Vobiz Record Calls API
  slug: vobiz-ai-record-calls-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Recordings API from Vobiz — 2 operation(s) for recordings.
  name: Vobiz Recordings API
  slug: vobiz-ai-recordings-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: The Speak Text API from Vobiz — 1 operation(s) for speak text.
  name: Vobiz Speak Text API
  slug: vobiz-ai-speak-text-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Per-sub-account KYC verification (PAN, GST, CIN, Aadhaar, DigiLocker) and hosted email/redirect KYC sessions. Authenticated as the parent main account.
  name: Vobiz Sub-Account KYC API
  slug: vobiz-ai-sub-account-kyc-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Mock KYC endpoints that never call the upstream provider. Drive verified / failed / pending / error outcomes with magic inputs for integration testing.
  name: Vobiz Sub-Account KYC (Test Mode) API
  slug: vobiz-ai-sub-account-kyc-test-mode-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Configure SIP trunks for inbound and outbound calling
  name: Vobiz Trunks API
  slug: vobiz-ai-trunks-api
- baseURL: https://api.vobiz.ai
  baseurl_source: declared
  description: Create and manage sub-accounts
  name: Vobiz Subaccounts API
  slug: vobiz-ai-subaccounts-api
artifact_total: 42
asyncapis:
- description: ''
  name: Vobiz Ai Webhooks
  slug: vobiz-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vobiz-ai/capabilities/vobiz-ai-capability-edges.yml
  title: Vobiz Business Capability Map
  type: CapabilityMap
  url: capabilities/vobiz-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vobiz-ai/agentic-access/vobiz-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vobiz-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/rules/vobiz-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vobiz-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/json-ld/vobiz-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vobiz-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vobiz-ai/vocabulary/vobiz-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vobiz-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vobiz-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/asyncapi/vobiz-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vobiz-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/data-model/vobiz-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vobiz-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vobiz-ai/changelog/vobiz-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vobiz-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/conventions/vobiz-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vobiz-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/conventions/vobiz-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vobiz-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/vobiz-ai/sandbox/vobiz-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vobiz-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.vobiz.ai/legal/#responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/vobiz-ai/authentication/vobiz-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vobiz-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/vobiz-ai/lifecycle/vobiz-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vobiz-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/lifecycle/vobiz-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vobiz-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/errors/vobiz-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vobiz-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vobiz-ai/conformance/vobiz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vobiz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vobiz-ai/llms/vobiz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vobiz-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/vobiz-ai/a2a/vobiz-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vobiz-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/vobiz-ai/well-known/vobiz-ai-vobiz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vobiz-ai-vobiz-security.txt
- group: auth
  href: https://artifacts.apis.io/vobiz-ai/well-known/vobiz-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vobiz-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/vobiz-ai/well-known/vobiz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vobiz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vobiz-ai/hosts/vobiz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vobiz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vobiz-ai/vendors/vobiz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vobiz-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vobiz.ai/
- group: start
  title: ''
  type: SignUp
  url: https://console.vobiz.ai/auth/signup
- group: company
  title: ''
  type: Newsroom
  url: https://www.vobiz.ai/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vobiz-ai
- group: start
  title: ''
  type: GettingStarted
  url: https://www.vobiz.ai/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://www.vobiz.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/vobiz-ai/security/vobiz-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vobiz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vobiz-ai/security/vobiz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vobiz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vobiz.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vobiz.ai/docs/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.vobiz.ai/auth/signup/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vobiz.ai/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://www.vobiz.ai/integrations/
- group: auth
  title: ''
  type: Trust
  url: https://www.vobiz.ai/trust/vobiz-iso-27001-certificate.pdf
created: '2026-11-28'
description: Vobiz provides telephony infrastructure tailored for AI voice agents, offering SIP trunking, global phone numbers, real‑time audio streaming, and programmable call control via a self‑serve API. The platform integrates with popular AI voice tools such as Vapi, Retell AI, LiveKit, Pipecat, ElevenLabs, and OpenAI Realtime, delivering low latency (≈80 ms one‑way) and high‑quality call analytics for developers building conversational agents.
image: https://www.vobiz.ai/og-home.png?v=1
json_schemas:
- name: KycVerificationResult
  property_count: 4
  slug: vobiz-ai-kyc-verification-result
- name: SubAccountKycStatus
  property_count: 6
  slug: vobiz-ai-sub-account-kyc-status
- name: SubAccount
  property_count: 8
  slug: vobiz-ai-sub-account
- name: Trunk
  property_count: 6
  slug: vobiz-ai-trunk
jsonld:
- class_count: 21
  name: Vobiz Ai Context
  property_count: 120
  slug: vobiz-ai-context
layout: provider
modified: '2026-11-28'
name: Vobiz
nav: Providers
network: true
overview: 'Vobiz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Account API, Applications API, Audio Streams API, and 23 more. Tagged areas include Telephony, Artificial Intelligence, Voice Agents, SIP, and Cloud.


  The Vobiz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vobiz''s developer surface includes changelog, sandbox, authentication, signup flow, getting-started guide, API reference, documentation, and 32 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Vobiz API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 9
  slug: vobiz-ai-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 17.9
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.0
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vobiz Authentication
  slug: vobiz-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Vobiz Domain Security
  slug: vobiz-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vobiz Vulnerability Disclosure
  slug: vobiz-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: vobiz-ai-create-and-retrieve-application
  slug: vobiz-ai-create-and-retrieve-application
  url: https://artifacts.apis.io/vobiz-ai/skills/vobiz-ai-create-and-retrieve-application.md
- name: vobiz-ai-create-and-retrieve-endpoint
  slug: vobiz-ai-create-and-retrieve-endpoint
  url: https://artifacts.apis.io/vobiz-ai/skills/vobiz-ai-create-and-retrieve-endpoint.md
- name: vobiz-ai-create-and-retrieve-subaccount
  slug: vobiz-ai-create-and-retrieve-subaccount
  url: https://artifacts.apis.io/vobiz-ai/skills/vobiz-ai-create-and-retrieve-subaccount.md
- name: vobiz-ai-create-and-retrieve-trunk
  slug: vobiz-ai-create-and-retrieve-trunk
  url: https://artifacts.apis.io/vobiz-ai/skills/vobiz-ai-create-and-retrieve-trunk.md
- name: vobiz-ai-purchase-and-assign-number
  slug: vobiz-ai-purchase-and-assign-number
  url: https://artifacts.apis.io/vobiz-ai/skills/vobiz-ai-purchase-and-assign-number.md
slug: vobiz-ai
tags:
- Telephony
- Artificial Intelligence
- Voice Agents
- SIP
- Cloud
website: https://vobiz.ai/
---
