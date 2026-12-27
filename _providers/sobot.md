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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
  score: 26.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://sg.sobot.io
  baseurl_source: declared
  description: The Agent API from Sobot — 1 operation(s) for agent.
  name: Sobot Agent API
  slug: sobot-agent-api
- baseURL: https://sg.sobot.io
  baseurl_source: declared
  description: The basic-public/service/坐席信息管理 API from Sobot — 6 operation(s) for basic-public/service/坐席信息管理.
  name: Sobot basic-public/service/坐席信息管理 API
  slug: sobot-basic-public-service-api
- baseURL: https://sg.sobot.io
  baseurl_source: declared
  description: The Exts API from Sobot — 15 operation(s) for exts.
  name: Sobot Exts API
  slug: sobot-exts-api
- baseURL: https://sg.sobot.io
  baseurl_source: declared
  description: The User API from Sobot — 16 operation(s) for user.
  name: Sobot User API
  slug: sobot-user-api
- baseURL: https://sg.sobot.io
  baseurl_source: declared
  description: The OpenAPI Plant Store API from Sobot — 0 operation(s) for openapi plant store.
  name: Sobot OpenAPI Plant Store API
  slug: sobot-openapi-plant-store-api
artifact_total: 16
asyncapis:
- description: ''
  name: Sobot Voice Webhooks
  slug: sobot-voice-webhooks
collections:
- collection_type: open
  name: OpenAPI Plant Store Agent API
  slug: open-sobot-agent-api
- collection_type: open
  name: OpenAPI Plant Store Agent basic-public/service/坐席信息管理 API
  slug: open-sobot-basic-public-service-api
- collection_type: open
  name: OpenAPI Plant Store Agent Exts API
  slug: open-sobot-exts-api
- collection_type: open
  name: OpenAPI Plant Store Agent User API
  slug: open-sobot-user-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sobot.io/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.sobot.io/
- group: other
  href: https://artifacts.apis.io/sobot/capabilities/sobot-capability-edges.yml
  title: Sobot Business Capability Map
  type: CapabilityMap
  url: capabilities/sobot-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/sobot/authentication/sobot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sobot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sobot/security/sobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sobot-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sobot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sobot.io/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sobot.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sobot.io/
- group: operate
  title: ''
  type: Support
  url: https://help.sobot.io/
- group: company
  title: ''
  type: Blog
  url: https://www.sobot.io/blog/
- group: start
  title: ''
  type: SignUp
  url: https://sg.sobot.io/auth/sign_up
- group: start
  title: ''
  type: Login
  url: https://sg.sobot.io/auth/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sobot.io/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sobot.io/privacy-protection-policy
- group: agent
  href: https://artifacts.apis.io/sobot/llms/sobot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sobot-llms.txt
- group: build
  href: https://artifacts.apis.io/sobot/packages/sobot-packages.yml
  title: ''
  type: Packages
  url: packages/sobot-packages.yml
- group: build
  href: https://artifacts.apis.io/sobot/packages/sobot-packages.yml
  title: ''
  type: SDKs
  url: packages/sobot-packages.yml
- group: design
  href: https://artifacts.apis.io/sobot/conventions/sobot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/sobot/errors/sobot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sobot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sobot/lifecycle/sobot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sobot-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sobot/changelog/sobot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sobot-changelog.yml
- group: design
  href: https://artifacts.apis.io/sobot/asyncapi/sobot-voice-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sobot-voice-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sobot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sobot/data-model/sobot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sobot-data-model.yml
- group: design
  href: https://artifacts.apis.io/sobot/conformance/sobot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sobot-conformance.yml
- group: design
  href: https://artifacts.apis.io/sobot/components/sobot-components.yml
  title: ''
  type: Components
  url: components/sobot-components.yml
- group: agent
  href: https://artifacts.apis.io/sobot/mcp/sobot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sobot-mcp.yml
- group: other
  href: https://artifacts.apis.io/sobot/overlays/sobot-online-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sobot-online-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sobot/overlays/sobot-basic-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sobot-basic-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sobot/overlays/sobot-voice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sobot-voice-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/sobot/terms/sobot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sobot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sobot/privacy/sobot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sobot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sobot/eligibility/sobot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sobot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sobot/ai-preferences/sobot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sobot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sobot/data-license/sobot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sobot-data-license.yml
created: '2026-07-17'
description: Sobot is an all-in-one AI-powered contact center and customer engagement platform used by more than 100,000 companies worldwide. Its products span an omnichannel Live Chat workspace, a multilingual AI Chatbot, cloud Voice / call-center with global numbers, a collaborative Ticketing system, a WhatsApp Business API, and outbound Voicebot / telemarketing. Sobot exposes developer APIs for online chat sessions, agent and department management, and voice extension administration, plus first-party SDKs for Android, iOS, HarmonyOS NEXT, Flutter, and Web (JavaScript) so teams can embed chat, voice, and ticketing into their own applications. The developer surface is documented on a Mintlify docs site and secured with HTTP bearer tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sobot.png
layout: provider
modified: '2026-10-06'
name: Sobot
nav: Providers
network: true
overview: 'Sobot publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, basic-public/service/坐席信息管理 API, Exts API, and 2 more. Tagged areas include Company, Enterprise, Contact Center, Customer Service, and Live Chat.


  The Sobot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sobot''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 29 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Sobot API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 4
  slug: sobot-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.33
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 27.3
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 39.3
  provenance:
    conformance: derived
    contracts:
      callable: 80.0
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sobot/sobot-2026-08-17T082001.png
security:
- kind: authentication
  name: Sobot Authentication
  slug: sobot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sobot Domain Security
  slug: sobot-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Provision and manage Sobot agents
  slug: sobot-manage-agents
  url: https://artifacts.apis.io/sobot/skills/sobot-manage-agents.md
- name: Handle a Sobot online chat conversation
  slug: sobot-online-chat
  url: https://artifacts.apis.io/sobot/skills/sobot-online-chat.md
- name: Manage Sobot voice extensions
  slug: sobot-voice-extensions
  url: https://artifacts.apis.io/sobot/skills/sobot-voice-extensions.md
slug: sobot
tags:
- Company
- Enterprise
- Contact Center
- Customer Service
- Live Chat
- Chatbots
- Voice
- Ticketing
- WhatsApp
- Omnichannel
- Communications
- Artificial Intelligence
website: https://www.sobot.io/
---
