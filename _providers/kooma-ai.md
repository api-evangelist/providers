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
  band: agent-ready
  dimensions:
    agent_card: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Kooma Agentic Access
  operation_count: 10
  slug: kooma-ai-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.kooma.ai
  baseurl_source: declared
  description: The Images API from Kooma — 2 operation(s) for images.
  name: Kooma Images API
  slug: kooma-ai-images-api
- baseURL: https://api.kooma.ai
  baseurl_source: declared
  description: The Modèles API from Kooma — 1 operation(s) for modèles.
  name: Kooma Modèles API
  slug: kooma-ai-mod-les-api
- baseURL: https://api.kooma.ai
  baseurl_source: declared
  description: The Synthèse vocale API from Kooma — 1 operation(s) for synthèse vocale.
  name: Kooma Synthèse vocale API
  slug: kooma-ai-synth-se-vocale-api
- baseURL: https://api.kooma.ai
  baseurl_source: declared
  description: The Traduction API from Kooma — 4 operation(s) for traduction.
  name: Kooma Traduction API
  slug: kooma-ai-traduction-api
- baseURL: https://api.kooma.ai
  baseurl_source: declared
  description: The Transcription API from Kooma — 1 operation(s) for transcription.
  name: Kooma Transcription API
  slug: kooma-ai-transcription-api
- baseURL: https://api.kooma.ai
  baseurl_source: declared
  description: The Voix API from Kooma — 1 operation(s) for voix.
  name: Kooma Voix API
  slug: kooma-ai-voix-api
artifact_total: 18
asyncapis:
- description: ''
  name: Kooma Ai Webhooks
  slug: kooma-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kooma-ai/capabilities/kooma-ai-capability-edges.yml
  title: Kooma Business Capability Map
  type: CapabilityMap
  url: capabilities/kooma-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/kooma-ai/data-model/kooma-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kooma-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kooma-ai/agentic-access/kooma-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kooma-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kooma-ai/rules/kooma-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kooma-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kooma-ai/vocabulary/kooma-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kooma-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kooma-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kooma-ai/asyncapi/kooma-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kooma-ai-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/kooma-ai/changelog/kooma-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kooma-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/kooma-ai/security/kooma-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kooma-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kooma-ai/authentication/kooma-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kooma-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/kooma-ai/errors/kooma-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kooma-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kooma-ai/conformance/kooma-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kooma-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kooma-ai/llms/kooma-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kooma-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kooma-ai/mcp/kooma-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kooma-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kooma-ai/well-known/kooma-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kooma-ai-status-security.txt
- group: auth
  href: https://artifacts.apis.io/kooma-ai/well-known/kooma-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kooma-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/kooma-ai/well-known/kooma-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kooma-ai-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/kooma-ai/well-known/kooma-ai-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kooma-ai-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/kooma-ai/well-known/kooma-ai-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kooma-ai-console-security.txt
- group: auth
  href: https://artifacts.apis.io/kooma-ai/well-known/kooma-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kooma-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/kooma-ai/well-known/kooma-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kooma-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kooma-ai/hosts/kooma-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kooma-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kooma-ai/vendors/kooma-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kooma-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kooma.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kooma.ai/
- group: start
  title: ''
  type: Sandbox
  url: https://console.kooma.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kooma.ai/confidentialite
- group: company
  title: ''
  type: Newsroom
  url: https://kooma.ai/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://console.kooma.ai/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://console.kooma.ai/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kooma.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://console.kooma.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/kooma-ai/security/kooma-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kooma-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kooma-ai/security/kooma-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kooma-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kooma.ai/
created: '2026-11-13'
description: Kooma provides an AI suite focused on the Bambara language, offering text‑to‑speech, translation, subtitling, video dubbing and voice cloning. Built by Intermo, the platform aims to empower creators and businesses with native‑language AI capabilities, supporting over 40 synthetic voices and seamless integration via APIs.
image: https://kooma.ai/static/og-kooma.png
json_schemas:
- name: Body_translate_document_quote_pro_translate_document_post
  property_count: 0
  slug: kooma-ai-body-translate-document-quote-pro-translate-document-post
- name: ImageRequest
  property_count: 0
  slug: kooma-ai-image-request
- name: SpeechRequest
  property_count: 0
  slug: kooma-ai-speech-request
- name: TranslationRequest
  property_count: 0
  slug: kooma-ai-translation-request
layout: provider
mcp_servers:
- description: Remote MCP server at api.kooma.ai.
  name: Kooma MCP Server
  slug: kooma-ai-mcp-yml
modified: '2026-11-13'
name: Kooma
nav: Providers
network: true
overview: 'Kooma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Images API, Modèles API, Synthèse vocale API, and 3 more. Tagged areas include Artificial Intelligence, Voice, Translation, Bambara, and Intermo.


  The Kooma catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kooma''s developer surface includes changelog, authentication, sandbox, getting-started guide, documentation, API reference, and 29 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Kooma API Rules
  rule_count: 42
  severity_counts:
    error: 32
    hint: 0
    info: 7
    warn: 3
  slug: kooma-ai-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 53.8
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kooma-ai/kooma-ai-2026-12-08T223335.png
security:
- kind: authentication
  name: Kooma Authentication
  slug: kooma-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kooma Domain Security
  slug: kooma-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kooma Vulnerability Disclosure
  slug: kooma-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-models
  slug: kooma-ai-get-models
  url: https://artifacts.apis.io/kooma-ai/skills/kooma-ai-get-models.md
slug: kooma-ai
tags:
- Artificial Intelligence
- Voice
- Translation
- Bambara
- Intermo
- Company
website: https://kooma.ai/
---
