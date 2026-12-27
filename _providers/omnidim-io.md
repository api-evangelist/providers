---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    event_surface_described: documented
    idempotency: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 6
  name: OmniDimension Agentic Access
  operation_count: 164
  slug: omnidim-io-agentic-access
  summary_line: 164 operations · 97 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: 'Read your own account: wallet balance, the rates it is spent at, the minutes it buys, your plan, and your concurrency headroom.'
  name: OmniDimension Account API
  slug: omnidim-io-account-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Create, retrieve, update, and delete AI voice agents. Configure transcriber, model, voice, integrations, and post-call actions.
  name: OmniDimension Agents API
  slug: omnidim-io-agents-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Asterisk SIP Bridge V1.1.0 API from OmniDimension — 1 operation(s) for asterisk sip bridge v1.1.0.
  name: OmniDimension Asterisk SIP Bridge V1.1.0 API
  slug: omnidim-io-asterisk-sip-bridge-v1-1-0-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Run outbound campaigns against a contact list. Schedule, retry, pause, resume, and monitor live status.
  name: OmniDimension Bulk calls API
  slug: omnidim-io-bulk-calls-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Calls API from OmniDimension — 5 operation(s) for calls.
  name: OmniDimension Calls API
  slug: omnidim-io-calls-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Carriers API from OmniDimension — 2 operation(s) for carriers.
  name: OmniDimension Carriers API
  slug: omnidim-io-carriers-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Health API from OmniDimension — 1 operation(s) for health.
  name: OmniDimension Health API
  slug: omnidim-io-health-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Info API from OmniDimension — 1 operation(s) for info.
  name: OmniDimension Info API
  slug: omnidim-io-info-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The accounts and tools connected to your workspace. Find an integration's id here to use it in a post-call action. Create a custom API or Cal.com integration, then attach it to an agent so the agent c
  name: OmniDimension Integrations API
  slug: omnidim-io-integrations-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Upload, manage, and attach PDF documents to agents.
  name: OmniDimension Knowledge base API
  slug: omnidim-io-knowledge-base-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Monitoring API from OmniDimension — 3 operation(s) for monitoring.
  name: OmniDimension Monitoring API
  slug: omnidim-io-monitoring-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Search and buy phone numbers, release them, attach and detach them from agents, and import numbers you already own from Twilio, Exotel, or your own SIP trunk.
  name: OmniDimension Phone numbers API
  slug: omnidim-io-phone-numbers-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Pjsip API from OmniDimension — 1 operation(s) for pjsip.
  name: OmniDimension Pjsip API
  slug: omnidim-io-pjsip-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Discover available LLM, voice, STT, and TTS providers, with advanced filtering for ElevenLabs voices.
  name: OmniDimension Providers API
  slug: omnidim-io-providers-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: 'Create and manage your client accounts: onboard them, control what they can do, block or restore them, release them, issue their API keys, and set their concurrency. To buy a client a phone number, us'
  name: OmniDimension Reseller clients API
  slug: omnidim-io-reseller-clients-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Fund your clients with credits at a rate you set, take unused minutes back, and read every move. Reseller accounts only.
  name: OmniDimension Reseller credits API
  slug: omnidim-io-reseller-credits-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Set the brand your clients see on their email and hear on the verification call, and send through your own SMTP. Reseller accounts only.
  name: OmniDimension Reseller identity API
  slug: omnidim-io-reseller-identity-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Read what your clients used and spent, what you earned on them, and how long your balance and theirs will last. The same figures as the Analytics page in your dashboard. Read-only. Reseller accounts o
  name: OmniDimension Reseller usage API
  slug: omnidim-io-reseller-usage-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Verify a client's identity, carrier by carrier, so it can buy a phone number where the region requires it. Reseller accounts only.
  name: OmniDimension Reseller verification API
  slug: omnidim-io-reseller-verification-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: 'Create short-lived Sessions for web calls: your server trades its API key for a per-conversation token and a ready-to-use WebSocket URL, so your client can talk to an agent without any credential in t'
  name: OmniDimension Sessions API
  slug: omnidim-io-sessions-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Run automated agent test simulations with scenarios and quick-test workflows.
  name: OmniDimension Simulation API
  slug: omnidim-io-simulation-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: The Sip Trunks API from OmniDimension — 3 operation(s) for sip trunks.
  name: OmniDimension Sip Trunks API
  slug: omnidim-io-sip-trunks-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: 'Clone a voice from an audio sample and use it in your agents. Creation is asynchronous: the create call returns at once, then you poll the status until the voice is ready. Voice cloning must be includ'
  name: OmniDimension Voice cloning API
  slug: omnidim-io-voice-cloning-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: 'Build and run workflows over the API: find node types, create a workflow, edit its draft, test it, publish it and turn it on or off. Edits change the draft only. Publish makes the draft live. For the '
  name: OmniDimension Workflows API
  slug: omnidim-io-workflows-api
- baseURL: https://omnidim.io/api/v1
  baseurl_source: declared
  description: Send and receive WhatsApp messages, manage templates and opt-outs, hand a conversation to a person, and run broadcasts. WhatsApp must be set up on a number in your dashboard first. For the concepts, s
  name: OmniDimension Whats App API
  slug: omnidim-io-whats-app-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/omnidim-io/capabilities/omnidim-io-capability-edges.yml
  title: OmniDimension Business Capability Map
  type: CapabilityMap
  url: capabilities/omnidim-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/omnidim-io/agentic-access/omnidim-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/omnidim-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/omnidim-io/rate-limits/omnidim-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/omnidim-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/omnidim-io/plans/omnidim-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omnidim-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/omnidim-io/rules/omnidim-io-rules.yml
  title: ''
  type: Spectral
  url: rules/omnidim-io-rules.yml
- group: design
  href: https://artifacts.apis.io/omnidim-io/json-ld/omnidim-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/omnidim-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/omnidim-io/vocabulary/omnidim-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/omnidim-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/omnidim-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/omnidim-io/data-model/omnidim-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omnidim-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/omnidim-io/changelog/omnidim-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/omnidim-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/omnidim-io/conventions/omnidim-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/omnidim-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/omnidim-io/conventions/omnidim-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/omnidim-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/omnidim-io/sandbox/omnidim-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/omnidim-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/omnidim-io/security/omnidim-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/omnidim-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/omnidim-io/authentication/omnidim-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omnidim-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/omnidim-io/errors/omnidim-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omnidim-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omnidim-io/conformance/omnidim-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omnidim-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omnidim-io/llms/omnidim-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnidim-io-llms.txt
- group: other
  href: https://artifacts.apis.io/omnidim-io/a2a/omnidim-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/omnidim-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/omnidim-io/well-known/omnidim-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/omnidim-io-security.txt
- group: agent
  href: https://artifacts.apis.io/omnidim-io/well-known/omnidim-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omnidim-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/omnidim-io/hosts/omnidim-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omnidim-io-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://omnidim.io/integrations/webhook
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omnidim.io
- group: start
  title: ''
  type: Login
  url: https://omnidim.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Omnidim
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.omnidim.io/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omnidim.io/docs/get-started/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.omnidim.io\\\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.omnidim.io/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/omnidim-io/security/omnidim-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/omnidim-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/omnidim-io/security/omnidim-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnidim-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omnidim.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omnidim.io
- group: commercial
  title: ''
  type: Pricing
  url: https://omnidim.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://omnidim.io/blogs
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://omnidim.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omnidim.io/privacy-policy
created: '2026-11-19'
description: OmniDimension is a no‑code platform for building 24/7 AI voice agents. It lets users configure agents in plain text, attach phone numbers in 70+ countries, and deploy to phone, web widgets, or WhatsApp. The service offers 1000+ voices across 90+ languages with sub‑400 ms latency, targeting enterprises and developers seeking conversational AI solutions.
image: https://omnidim-public-asset.s3.us-east-1.amazonaws.com/website-hero-prompt.png
jsonld:
- class_count: 82
  name: Omnidim Io Context
  property_count: 557
  slug: omnidim-io-context
layout: provider
modified: '2026-11-19'
name: OmniDimension
nav: Providers
network: true
overview: 'OmniDimension publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Agents API, Asterisk SIP Bridge V1.1.0 API, and 22 more. Tagged areas include Artificial Intelligence, Voice, No-Code, Conversational AI, and Platform.


  The OmniDimension catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OmniDimension''s developer surface includes changelog, sandbox, authentication, getting-started guide, API reference, documentation, pricing, and 31 more developer resources.'
plans:
- name: OmniDimension Plans Pricing
  plan_count: 7
  slug: omnidim-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: OmniDimension Rate Limits
  slug: omnidim-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: OmniDimension API Rules
  rule_count: 56
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 21
  slug: omnidim-io-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 73.1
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OmniDimension Authentication
  slug: omnidim-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OmniDimension Domain Security
  slug: omnidim-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OmniDimension Vulnerability Disclosure
  slug: omnidim-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: omnidim-io-attach-integration-to-agent
  slug: omnidim-io-attach-integration-to-agent
  url: https://artifacts.apis.io/omnidim-io/skills/omnidim-io-attach-integration-to-agent.md
- name: omnidim-io-calls-dispatch-and-log
  slug: omnidim-io-calls-dispatch-and-log
  url: https://artifacts.apis.io/omnidim-io/skills/omnidim-io-calls-dispatch-and-log.md
- name: omnidim-io-create-and-start-bulk-call
  slug: omnidim-io-create-and-start-bulk-call
  url: https://artifacts.apis.io/omnidim-io/skills/omnidim-io-create-and-start-bulk-call.md
- name: omnidim-io-manage-agents
  slug: omnidim-io-manage-agents
  url: https://artifacts.apis.io/omnidim-io/skills/omnidim-io-manage-agents.md
- name: omnidim-io-publish-workflow
  slug: omnidim-io-publish-workflow
  url: https://artifacts.apis.io/omnidim-io/skills/omnidim-io-publish-workflow.md
slug: omnidim-io
tags:
- Artificial Intelligence
- Voice
- No-Code
- Conversational AI
- Platform
website: https://omnidim.io/
---
