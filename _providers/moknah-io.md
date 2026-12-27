---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Moknah Agentic Access
  operation_count: 89
  slug: moknah-io-agentic-access
  summary_line: 89 operations · 48 acting
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server at https://moknah.io/mcp that lets AI assistants list voices, generate speech, author and render Audio Studio audiobook projects, estimate costs and read Moknah docum
  name: Moknah Audio Studio MCP Server
  slug: moknah-mcp-server
- baseURL: https://moknah.io
  baseurl_source: declared
  description: The mobile API from Moknah, for mobile.
  name: Moknah Mobile API
  slug: moknah-io-mobile-api
- baseURL: https://moknah.io
  baseurl_source: declared
  description: The notifications API from Moknah, for notifications.
  name: Moknah Notifications API
  slug: moknah-io-notifications-api
- baseURL: https://moknah.io
  baseurl_source: declared
  description: The process-text API from Moknah, for process-text.
  name: Moknah Process Text API
  slug: moknah-io-process-text-api
- baseURL: https://moknah.io
  baseurl_source: declared
  description: The STT API from Moknah, for stt.
  name: Moknah STT API
  slug: moknah-io-stt-api
- baseURL: https://moknah.io
  baseurl_source: declared
  description: The TTS API from Moknah, for tts.
  name: Moknah TTS API
  slug: moknah-io-tts-api
- baseURL: https://moknah.io
  baseurl_source: declared
  description: The Voices API from Moknah, for voices.
  name: Moknah Voices API
  slug: moknah-io-voices-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/moknah-io/overlays/moknah-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moknah-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/moknah-io/agentic-access/moknah-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moknah-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/moknah-io/rate-limits/moknah-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moknah-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moknah-io/plans/moknah-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moknah-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/rules/moknah-io-rules.yml
  title: ''
  type: Spectral
  url: rules/moknah-io-rules.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/json-ld/moknah-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moknah-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/moknah-io/vocabulary/moknah-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moknah-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moknah-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/data-model/moknah-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moknah-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/conventions/moknah-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/moknah-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/conventions/moknah-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moknah-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://moknah.io/en/trust/#report
- group: auth
  href: https://artifacts.apis.io/moknah-io/scopes/moknah-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moknah-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/lifecycle/moknah-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moknah-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/errors/moknah-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moknah-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moknah-io/conformance/moknah-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moknah-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moknah-io/llms/moknah-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moknah-io-llms.txt
- group: build
  href: https://artifacts.apis.io/moknah-io/mcp/moknah-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/moknah-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/moknah-io/well-known/moknah-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moknah-io-security.txt
- group: agent
  href: https://artifacts.apis.io/moknah-io/well-known/moknah-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moknah-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/moknah-io/hosts/moknah-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moknah-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/moknah-io/integrations/moknah-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/moknah-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/moknah-io/vendors/moknah-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moknah-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/moknah-io/packages/moknah-io-packages.yml
  title: ''
  type: SDKs
  url: packages/moknah-io-packages.yml
- group: build
  href: https://artifacts.apis.io/moknah-io/packages/moknah-io-packages.yml
  title: ''
  type: Packages
  url: packages/moknah-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://moknah.io/en/trust/
- group: auth
  href: https://artifacts.apis.io/moknah-io/authentication/moknah-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moknah-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moknah-io/security/moknah-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moknah-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moknah-io/security/moknah-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moknah-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moknah.io/
- group: docs
  title: ''
  type: APIReference
  url: https://moknah.io/en/docs/api/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://moknah.io/en/docs/guide/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://moknah.io/docs/md/getting-started/quickstart.md
- group: company
  title: ''
  type: Blog
  url: https://moknah.io/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Moknahio
- group: commercial
  title: ''
  type: Pricing
  url: https://moknah.io/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://moknah.io/en/app/
- group: start
  title: ''
  type: SignUp
  url: https://moknah.io/en/app/acc/register/?next=%2Fen%2Fapp%2Fapi%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moknah.io/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moknah.io/en/privacy/
- group: operate
  title: ''
  type: Support
  url: https://moknah.io/en/docs/guide/faq/
- group: other
  title: ''
  type: Subprocessors
  url: https://moknah.io/en/trust/subprocessors/
- group: other
  title: ''
  type: DataResidency
  url: https://moknah.io/docs/md/security/subprocessors.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://moknah.io/en/privacy/
created: '2026-12-25'
description: Moknah (moknah.io) is an AI voice platform, operated from Amman, Jordan, offering Arabic-first text to speech in 130+ languages, speech to text and subtitles, voice cloning, voice changing, dubbing, translation, an Audio Studio for producing audiobooks, and an Article to Speech service behind its WordPress plugin. Developers integrate through a bearer-key REST API with WebSocket streaming for speech and transcription, a signed-callback Article to Speech API, and a remote MCP server (Moknah Audio Studio) that lets AI assistants drive voices, projects and generation over OAuth 2.1.
image: https://moknah.io/static/assets/img/share/moknah-share-en.e1acf666bced.jpg
json_schemas:
- name: STTRequest
  property_count: 3
  slug: moknah-io-sttrequest
- name: TokenRefresh
  property_count: 2
  slug: moknah-io-token-refresh
- name: TTSGenerateRequest
  property_count: 6
  slug: moknah-io-ttsgenerate-request
jsonld:
- class_count: 6
  name: Moknah Io Context
  property_count: 9
  slug: moknah-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at moknah.io over streamable HTTP requiring OAuth; 57 tools listed.
  name: Moknah Audio Studio MCP server
  slug: moknah-audio-studio
modified: '2026-12-25'
name: Moknah
nav: Providers
network: true
overview: 'Moknah publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Mobile API, Notifications API, Process Text API, and 4 more. Tagged areas include Company, Text-to-Speech, Speech-to-Text, Voice AI, and Arabic.


  The Moknah catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moknah''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Moknah Plans Pricing
  plan_count: 6
  slug: moknah-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 9
  name: Moknah Rate Limits
  slug: moknah-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Moknah API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: moknah-io-rules
scopes:
- name: Moknah Scopes
  scope_count: 9
  slug: moknah-io-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 17.9
      score: 56.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 57.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 56.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Moknah Authentication
  slug: moknah-io-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Moknah Domain Security
  slug: moknah-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Moknah Vulnerability Disclosure
  slug: moknah-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: moknah-io-article-to-speech
  slug: moknah-io-article-to-speech
  url: https://artifacts.apis.io/moknah-io/skills/moknah-io-article-to-speech.md
- name: moknah-io-generate-speech
  slug: moknah-io-generate-speech
  url: https://artifacts.apis.io/moknah-io/skills/moknah-io-generate-speech.md
- name: moknah-io-transcribe-audio
  slug: moknah-io-transcribe-audio
  url: https://artifacts.apis.io/moknah-io/skills/moknah-io-transcribe-audio.md
slug: moknah-io
tags:
- Company
- Text-to-Speech
- Speech-to-Text
- Voice AI
- Arabic
- Audiobooks
- MCP
- Voice Cloning
website: https://moknah.io/
---
