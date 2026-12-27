---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: itsbaba-com Agentic Access
  operation_count: 36
  slug: itsbaba-com-agentic-access
  summary_line: 36 operations · 14 acting
api_count: 2
apis:
- baseURL: https://hc.itsbaba.com
  baseurl_source: declared
  description: 'A persistent list of names that must never change in translation: drug names, product names, brand names. Applied to every protected translation by placeholder masking.'
  name: itsbaba-com Account Terms API
  phrasing_intents:
  - id: listTerms
    intent: List protected account terms
    question: Which drug, product and brand names does my account protect from translation changes?
  - id: upsertTerms
    intent: Add or update protected terms
    question: How do I add a brand name so it never changes in translation?
  - id: deleteTerm
    intent: Delete a protected term
    question: How do I stop protecting a drug name from translation?
  phrasing_ops: 3
  slug: itsbaba-com-account-terms-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: Coverage gaps, by camp.
  name: itsbaba-com Blindspots API
  phrasing_intents:
  - id: blindspots_list
    intent: List coverage gaps by political camp
    question: Which stories did the right-wing press leave out?
  phrasing_ops: 1
  slug: itsbaba-com-blindspots-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: Today in Brief.
  name: itsbaba-com Brief API
  phrasing_intents:
  - id: brief_get
    intent: Get today's news brief
    question: What is the top news story today?
  phrasing_ops: 1
  slug: itsbaba-com-brief-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: Incremental change feed for sync.
  name: itsbaba-com Changes API
  phrasing_intents:
  - id: changes_list
    intent: Read the news change feed
    question: What has changed in the Israeli press since a given time?
  phrasing_ops: 1
  slug: itsbaba-com-changes-api
- baseURL: https://hc.itsbaba.com
  baseurl_source: declared
  description: Deterministic RTL/LTR analysis, render-ready display output and language detection. No model, no character quota.
  name: itsbaba-com Directionality API
  phrasing_intents:
  - id: analyze
    intent: Analyze RTL and LTR structure of text
    question: How do I find the base direction and run list of a mixed-direction string?
  - id: detect
    intent: Detect language and script of a string
    question: What language and script does a short, code-switched string belong to?
  - id: wrap
    intent: Render a bidirectional display line
    question: How do I render a mixed-direction line so Latin units stay in order?
  phrasing_ops: 3
  slug: itsbaba-com-directionality-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: The export API from itsbaba-com — 1 operation(s) for export.
  name: itsbaba-com Export API
  phrasing_intents:
  - id: export_get
    intent: Export articles and clusters for a date range
    question: Can I export all the news stories published between two dates?
  phrasing_ops: 1
  slug: itsbaba-com-export-api
- baseURL: https://hc.itsbaba.com
  baseurl_source: declared
  description: Nikud (vowel points) for display and speech, and removing them for search and normalization.
  name: itsbaba-com Hebrew API
  phrasing_intents:
  - id: addNikud
    intent: Add vowel points to Hebrew text
    question: How do I add nikud to Hebrew text for speech or learning materials?
  - id: stripNikud
    intent: Remove vowel points and punctuation from Hebrew
    question: How do I strip nikud and cantillation marks for search keys?
  phrasing_ops: 2
  slug: itsbaba-com-hebrew-api
- baseURL: https://hc.itsbaba.com
  baseurl_source: declared
  description: Verified clinical translation from English to Hebrew, streaming, record-search queries and verification. Enabled per account; keys need the `medical` scope and must be used from a server.
  name: itsbaba-com Medical API
  phrasing_intents:
  - id: medicalTranslate
    intent: Translate clinical English into verified Hebrew
    question: How do I turn a clinician's English discharge summary into a Hebrew version that keeps doses and codes unchanged?
  - id: medicalTranslateStream
    intent: Stream a medical translation as Server-Sent Events
    question: Can I show the Hebrew translation sentence by sentence as it comes back, without waiting for the whole text?
  - id: medicalStreamSocket
    intent: Translate streaming medical text over WebSocket
    question: How do I send English medical text to Hebrew as it streams from a language model?
  - id: medicalQuery
    intent: Turn a Hebrew question into an English record query
    question: How do I turn a Hebrew patient question into a search query for the medical record?
  - id: medicalVerify
    intent: Verify a Hebrew translation against its English source
    question: How do I check that a Hebrew discharge summary matches its English source exactly?
  phrasing_ops: 5
  slug: itsbaba-com-medical-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: People named in the last 24 hours.
  name: itsbaba-com People API
  phrasing_intents:
  - id: people_list
    intent: List people mentioned in the news
    question: Who are the people mentioned in the news over the last 24 hours?
  - id: people_get
    intent: Get a person with all their aliases
    question: How do I see every spelling of a person's name?
  phrasing_ops: 2
  slug: itsbaba-com-people-api
- baseURL: https://hc.itsbaba.com
  baseurl_source: declared
  conformant_ops: 1
  description: Supported languages and the public health check.
  name: itsbaba-com Reference API
  phrasing_intents:
  - id: listLanguages
    intent: List languages HebrewCore translates
    question: Which languages can HebrewCore translate between?
  - id: health
    intent: Check HebrewCore service health
    question: Is the HebrewCore service up?
  phrasing_ops: 2
  slug: itsbaba-com-reference-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: Headline and entity search.
  name: itsbaba-com Search API
  phrasing_intents:
  - id: search_list
    intent: Search news stories
    question: How do I find news stories about a political topic?
  phrasing_ops: 1
  slug: itsbaba-com-search-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: Newsrooms in the wire.
  name: itsbaba-com Sources API
  phrasing_intents:
  - id: sources_list
    intent: List newsrooms
    question: Which newsrooms cover Israel's media landscape?
  - id: sources_get
    intent: Get a newsroom profile
    question: What does a newsroom's computed profile say about it?
  - id: sources_activity
    intent: Get a newsroom's measured behaviour
    question: How original is a newsroom's coverage over the last days?
  phrasing_ops: 3
  slug: itsbaba-com-sources-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  conformant_ops: 0
  description: Clustered coverage.
  name: itsbaba-com Stories API
  phrasing_intents:
  - id: stories_list
    intent: List news stories
    question: Which stories cover a given topic or source?
  - id: stories_get
    intent: Get a story's detail
    question: What is the full timeline and framing of a story?
  - id: stories_members
    intent: List articles in a story cluster
    question: Which articles in a story cluster come from a particular side?
  - id: openapi_get
    intent: Get the OpenAPI document
    question: Where can I read the OpenAPI spec for the stories API?
  phrasing_ops: 4
  slug: itsbaba-com-stories-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: Running multi-day stories.
  name: itsbaba-com Threads API
  phrasing_intents:
  - id: threads_list
    intent: List running news threads
    question: Which multi-day news stories are still running?
  - id: threads_get
    intent: Read one running story's arc
    question: What is the full arc of a running story?
  phrasing_ops: 2
  slug: itsbaba-com-threads-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: The desk register with live volume.
  name: itsbaba-com Topics API
  phrasing_intents:
  - id: topics_list
    intent: List news topics with live volume
    question: Which news topics are getting the most coverage today?
  phrasing_ops: 1
  slug: itsbaba-com-topics-api
- baseURL: https://hc.itsbaba.com
  baseurl_source: declared
  description: 'Translation, protected translation, batches and transliteration. Model-backed: consumes the character quota.'
  name: itsbaba-com Translation API
  phrasing_intents:
  - id: translate
    intent: Translate text with RTL/LTR metadata
    question: How do I translate a Hebrew or English sentence and get its direction and script metadata?
  - id: transliterate
    intent: Romanize Hebrew or spell Latin in Hebrew letters
    question: Can I romanize Hebrew text into Latin letters?
  - id: translateBatch
    intent: Translate a batch of strings at once
    question: Can I translate many interface strings in one call?
  phrasing_ops: 3
  slug: itsbaba-com-translation-api
- baseURL: https://news.itsbaba.com
  baseurl_source: declared
  description: What is accelerating right now.
  name: itsbaba-com Trending API
  phrasing_intents:
  - id: trending_list
    intent: Rank newsroom momentum by computed metric
    question: Which newsrooms are showing the most momentum right now?
  phrasing_ops: 1
  slug: itsbaba-com-trending-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/itsbaba-com/capabilities/itsbaba-com-capability-edges.yml
  title: itsbaba-com Business Capability Map
  type: CapabilityMap
  url: capabilities/itsbaba-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/itsbaba-com/agentic-access/itsbaba-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itsbaba-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/itsbaba-com/rate-limits/itsbaba-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/itsbaba-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/itsbaba-com/rules/itsbaba-com-rules.yml
  title: ''
  type: Spectral
  url: rules/itsbaba-com-rules.yml
- group: design
  href: https://artifacts.apis.io/itsbaba-com/json-ld/itsbaba-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itsbaba-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/itsbaba-com/vocabulary/itsbaba-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itsbaba-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/itsbaba-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/itsbaba-com/data-model/itsbaba-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itsbaba-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.itsbaba.com/privacy
- group: auth
  href: https://artifacts.apis.io/itsbaba-com/authentication/itsbaba-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itsbaba-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/itsbaba-com/errors/itsbaba-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/itsbaba-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/itsbaba-com/conformance/itsbaba-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itsbaba-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itsbaba-com/llms/itsbaba-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itsbaba-com-llms.txt
- group: build
  href: https://artifacts.apis.io/itsbaba-com/mcp/itsbaba-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/itsbaba-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/itsbaba-com/mcp/itsbaba-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/itsbaba-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/itsbaba-com/well-known/itsbaba-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/itsbaba-com-security.txt
- group: auth
  href: https://artifacts.apis.io/itsbaba-com/well-known/itsbaba-com-itsbaba-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/itsbaba-com-itsbaba-security.txt
- group: agent
  href: https://artifacts.apis.io/itsbaba-com/well-known/itsbaba-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itsbaba-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/itsbaba-com/hosts/itsbaba-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itsbaba-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/itsbaba-com/vendors/itsbaba-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itsbaba-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/itsbaba-com/security/itsbaba-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/itsbaba-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/itsbaba-com/security/itsbaba-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itsbaba-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itsbaba.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.itsbaba.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://hc.itsbaba.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hc.itsbaba.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://news.itsbaba.com/developers/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.itsbaba.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.itsbaba.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.itsbaba.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.itsbaba.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.itsbaba.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.itsbaba.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://www.itsbaba.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.itsbaba.com/hebrew-phrases/whats-new
- group: commercial
  href: https://artifacts.apis.io/itsbaba-com/terms/itsbaba-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/itsbaba-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/itsbaba-com/privacy/itsbaba-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/itsbaba-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/itsbaba-com/eligibility/itsbaba-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/itsbaba-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/itsbaba-com/ai-preferences/itsbaba-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/itsbaba-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/itsbaba-com/data-license/itsbaba-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/itsbaba-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://itsbaba.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: itsbaba.com offers a Hebrew‑English translation service with gender‑aware output, slang, idioms, and transliteration. The platform provides a public API that lets developers integrate bidirectional translation into applications, supporting free starter usage and paid plans. Documentation, quickstart guides, and reference material are hosted across its subdomains, with OpenAPI specifications available for the core translation endpoints.
image: https://www.itsbaba.com/og?t=baba%20Hebrew%20Translator
json_schemas:
- name: AccountTermList
  property_count: 2
  slug: itsbaba-com-account-term-list
- name: AccountTermsUpsert
  property_count: 1
  slug: itsbaba-com-account-terms-upsert
- name: AccountTermsUpserted
  property_count: 2
  slug: itsbaba-com-account-terms-upserted
- name: BatchTranslateRequest
  property_count: 19
  slug: itsbaba-com-batch-translate-request
- name: DetectResponse
  property_count: 6
  slug: itsbaba-com-detect-response
- name: HealthResponse
  property_count: 3
  slug: itsbaba-com-health-response
- name: LanguagesResponse
  property_count: 1
  slug: itsbaba-com-languages-response
- name: MedicalQueryRequest
  property_count: 3
  slug: itsbaba-com-medical-query-request
- name: MedicalTranslateRequest
  property_count: 10
  slug: itsbaba-com-medical-translate-request
- name: MedicalVerifyRequest
  property_count: 7
  slug: itsbaba-com-medical-verify-request
- name: NikudRequest
  property_count: 1
  slug: itsbaba-com-nikud-request
- name: NikudResponse
  property_count: 3
  slug: itsbaba-com-nikud-response
- name: StripNikudRequest
  property_count: 1
  slug: itsbaba-com-strip-nikud-request
- name: StripNikudResponse
  property_count: 2
  slug: itsbaba-com-strip-nikud-response
- name: TranslateRequest
  property_count: 20
  slug: itsbaba-com-translate-request
jsonld:
- class_count: 38
  name: Itsbaba Com Context
  property_count: 84
  slug: itsbaba-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at hc.itsbaba.com.
  name: itsbaba-com MCP Server
  slug: itsbaba-com-mcp-yml
modified: '2026-10-30'
name: itsbaba-com
nav: Providers
network: true
overview: 'itsbaba-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account Terms API, Blindspots API, Brief API, and 14 more. Tagged areas include Company, Translation, Hebrew, and Language.


  The itsbaba-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  itsbaba-com''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 34 more developer resources.'
random_paper: 10
rate_limits:
- limit_count: 1
  name: itsbaba-com Rate Limits
  slug: itsbaba-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: itsbaba-com API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: itsbaba-com-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.59
  coverage:
    artifact_dirs: 41
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 52.8
    discoverability: 78.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/itsbaba-com/itsbaba-com-2026-11-03T134105.png
security:
- kind: authentication
  name: itsbaba-com Authentication
  slug: itsbaba-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: itsbaba-com Domain Security
  slug: itsbaba-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: itsbaba-com Vulnerability Disclosure
  slug: itsbaba-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: itsbaba-com-translate
  slug: itsbaba-com-translate-skill
  url: https://artifacts.apis.io/itsbaba-com/skills/itsbaba-com-translate-skill.md
slug: itsbaba-com
tags:
- Company
- Translation
- Hebrew
- Language
website: https://itsbaba.com/
---
