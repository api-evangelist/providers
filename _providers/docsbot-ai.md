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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: docsbot-ai Agentic Access
  operation_count: 20
  slug: docsbot-ai-agentic-access
  summary_line: 20 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.docsbot.ai
  baseurl_source: declared
  description: The DocsBot Chat API API from docsbot-ai — 1 operation(s) for docsbot chat api.
  name: docsbot-ai DocsBot Chat API
  phrasing_intents:
  - id: get__get
    intent: Open the DocsBot chat interface
    question: How do I open the DocsBot chat window?
  phrasing_ops: 1
  slug: docsbot-ai-docsbot-chat-api-api
- baseURL: https://api.docsbot.ai
  baseurl_source: declared
  description: The Libraries API from docsbot-ai — 1 operation(s) for libraries.
  name: docsbot-ai Libraries API
  phrasing_intents:
  - id: List_libraries_that_can_be_searched_libraries_get
    intent: List libraries searchable in the chat
    question: Which documentation libraries can I search in the DocsBot chat?
  phrasing_ops: 1
  slug: docsbot-ai-libraries-api
- baseURL: https://api.docsbot.ai
  baseurl_source: declared
  description: The Teams API from docsbot-ai — 16 operation(s) for teams.
  name: docsbot-ai Teams API
  phrasing_intents:
  - id: Create_Widget_Voice_WebRTC_Session_teams__team_id__bots__bot_id__voice_post
    intent: Start a browser voice call with a bot
    question: How do I start a WebRTC voice call from a browser to a DocsBot bot?
  - id: Get_Widget_Voice_Tool_Result_teams__team_id__bots__bot_id__voice__call_id__tool_result_get
    intent: Get a completed voice tool's result
    question: How do I get the sanitized result of a tool called during a browser voice call?
  - id: Question_and_Answer__legacy__teams__team_id__bots__bot_id__ask_post
    intent: Ask a bot a question (legacy endpoint)
    question: Can I ask a bot a question using the older ask endpoint?
  - id: Chat_or_Question_and_Answer_teams__team_id__bots__bot_id__chat_post
    intent: Chat with a bot
    question: How do I start a chat conversation with a bot?
  - id: Rate_an_answer_teams__team_id__bots__bot_id__rate__answer_id__put
    intent: Rate a bot's answer
    question: How do I rate an answer a bot gave me?
  - id: Log_a_support_request_teams__team_id__bots__bot_id__support__answer_id__put
    intent: Log a support request for an answer
    question: How do I log a support request for a bot's answer?
  - id: Semantic_Search_teams__team_id__bots__bot_id__search_post
    intent: Search a bot's knowledge base semantically
    question: How do I search a bot's knowledge base with a keyword?
  - id: Fetch_Document_teams__team_id__bots__bot_id__fetch_post
    intent: Fetch a reconstructed document
    question: How do I get the full reconstructed document behind a file ID?
  phrasing_ops: 18
  slug: docsbot-ai-teams-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/docsbot-ai/capabilities/docsbot-ai-capability-edges.yml
  title: docsbot-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/docsbot-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/docsbot-ai/well-known/docsbot-ai-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docsbot-ai-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/docsbot-ai/agentic-access/docsbot-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docsbot-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/docsbot-ai/plans/docsbot-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docsbot-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docsbot-ai/rules/docsbot-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/docsbot-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/docsbot-ai/json-ld/docsbot-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docsbot-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/docsbot-ai/vocabulary/docsbot-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docsbot-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docsbot-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docsbot-ai/data-model/docsbot-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docsbot-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.docsbot.ai/
- group: auth
  title: ''
  type: Security
  url: https://docsbot.ai/legal/vdp
- group: auth
  href: https://artifacts.apis.io/docsbot-ai/authentication/docsbot-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docsbot-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/docsbot-ai/errors/docsbot-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docsbot-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docsbot-ai/conformance/docsbot-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docsbot-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/docsbot-ai/well-known/docsbot-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docsbot-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/docsbot-ai/well-known/docsbot-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docsbot-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/docsbot-ai/hosts/docsbot-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docsbot-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/docsbot-ai/vendors/docsbot-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docsbot-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docsbot.ai/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://docsbot.ai/tools/support/ai-savings-calculator
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docsbot.ai/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://docsbot.ai/press
- group: start
  title: ''
  type: Login
  url: https://docsbot.ai/login
- group: company
  title: ''
  type: Blog
  url: https://blog.docsbot.ai/
- group: auth
  href: https://artifacts.apis.io/docsbot-ai/security/docsbot-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docsbot-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docsbot-ai/security/docsbot-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docsbot-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docsbot-ai/security/docsbot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docsbot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docsbot.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docsbot.ai/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api.docsbot.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://docsbot.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uglyrobot/
- group: commercial
  href: https://artifacts.apis.io/docsbot-ai/terms/docsbot-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docsbot-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docsbot-ai/privacy/docsbot-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docsbot-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docsbot-ai/compliance/docsbot-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docsbot-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/docsbot-ai/eligibility/docsbot-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docsbot-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docsbot-ai/ai-preferences/docsbot-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docsbot-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docsbot-ai/data-license/docsbot-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docsbot-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docsbot.ai/.well-known/agent-skills/index.json
created: '2026-10-30'
description: DocsBot provides AI agents that integrate trusted knowledge bases with real-time actions, enabling businesses to automate customer support, internal knowledge retrieval, and workflow automation. Users can create, train, test, and launch agents that ingest content from over 37 sources, including documentation, websites, and cloud services. The platform offers a free tier and paid plans with AI credits, supports multiple AI models, and integrates with tools like Zapier and Make. DocsBot’s API allows programmatic access to its AI capabilities, and its documentation details usage, pricing, and security.
finops:
- has_sources: true
  method: derived
  name: docsbot-ai Finops
  primary_unit: ''
  service_category: ''
  slug: docsbot-ai-finops
  template: true
image: https://docsbot.ai/images/og/main.jpeg
json_schemas:
- name: AgentAsk
  property_count: 29
  slug: docsbot-ai-agent-ask
- name: AskResponse
  property_count: 5
  slug: docsbot-ai-ask-response
- name: Ask
  property_count: 8
  slug: docsbot-ai-ask
- name: BotResults
  property_count: 1
  slug: docsbot-ai-bot-results
- name: Error
  property_count: 1
  slug: docsbot-ai-error
- name: Query
  property_count: 9
  slug: docsbot-ai-query
- name: ResearchContinueRequest
  property_count: 6
  slug: docsbot-ai-research-continue-request
- name: ResearchStartRequest
  property_count: 9
  slug: docsbot-ai-research-start-request
jsonld:
- class_count: 20
  name: Docsbot Ai Context
  property_count: 70
  slug: docsbot-ai-context
layout: provider
modified: '2026-10-30'
name: docsbot-ai
nav: Providers
network: true
overview: 'docsbot-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: DocsBot Chat API, Libraries API, and Teams API. Tagged areas include Company, Artificial Intelligence, Chatbots, Automation, and Customer Service.


  The docsbot-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  docsbot-ai''s developer surface includes authentication, support, engineering blog, documentation, API reference, pricing, and 33 more developer resources.'
plans:
- name: docsbot-ai Plans Pricing
  plan_count: 5
  slug: docsbot-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: docsbot-ai Rate Limits
  slug: docsbot-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: docsbot-ai API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: docsbot-ai-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.77
  coverage:
    artifact_dirs: 46
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 55.2
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docsbot-ai/docsbot-ai-2026-11-03T130853.png
security:
- kind: authentication
  name: docsbot-ai Authentication
  slug: docsbot-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: docsbot-ai Domain Security
  slug: docsbot-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: docsbot-ai Vulnerability Disclosure
  slug: docsbot-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: docsbot-ai Trust Center
  slug: docsbot-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: chat
  slug: docsbot-ai-chat-skill
  url: https://artifacts.apis.io/docsbot-ai/skills/docsbot-ai-chat-skill.md
slug: docsbot-ai
tags:
- Company
- Artificial Intelligence
- Chatbots
- Automation
- Customer Service
website: https://docsbot.ai/
---
