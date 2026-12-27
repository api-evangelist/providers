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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: elbic (formerly KugelAudio) Agentic Access
  operation_count: 36
  slug: elbic-formerly-kugelaudio-agentic-access
  summary_line: 36 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.elbic.com
  baseurl_source: declared
  description: The Browser tokens API from elbic (formerly KugelAudio), for browser tokens.
  name: elbic (formerly KugelAudio) Browser tokens API
  slug: elbic-formerly-kugelaudio-browser-tokens-api
- baseURL: https://api.elbic.com
  baseurl_source: declared
  description: The Dictionaries API from elbic (formerly KugelAudio), for dictionaries.
  name: elbic (formerly KugelAudio) Dictionaries API
  slug: elbic-formerly-kugelaudio-dictionaries-api
- baseURL: https://api.elbic.com
  baseurl_source: declared
  description: The ElevenLabs compatible API from elbic (formerly KugelAudio), for elevenlabs compatible.
  name: elbic (formerly KugelAudio) ElevenLabs compatible API
  slug: elbic-formerly-kugelaudio-elevenlabs-compatible-api
- baseURL: https://api.elbic.com
  baseurl_source: declared
  description: The Models API from elbic (formerly KugelAudio), for models.
  name: elbic (formerly KugelAudio) Models API
  slug: elbic-formerly-kugelaudio-models-api
- baseURL: https://api.elbic.com
  baseurl_source: declared
  description: The Projects API from elbic (formerly KugelAudio), for projects.
  name: elbic (formerly KugelAudio) Projects API
  slug: elbic-formerly-kugelaudio-projects-api
- baseURL: https://api.elbic.com
  baseurl_source: declared
  description: The Text to Speech API from elbic (formerly KugelAudio), for text to speech.
  name: elbic (formerly KugelAudio) Text to Speech API
  slug: elbic-formerly-kugelaudio-text-to-speech-api
- baseURL: https://api.elbic.com
  baseurl_source: declared
  description: The Voices API from elbic (formerly KugelAudio), for voices.
  name: elbic (formerly KugelAudio) Voices API
  slug: elbic-formerly-kugelaudio-voices-api
artifact_total: 23
common:
- group: build
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/integrations/elbic-formerly-kugelaudio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elbic-formerly-kugelaudio-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/agentic-access/elbic-formerly-kugelaudio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elbic-formerly-kugelaudio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/rate-limits/elbic-formerly-kugelaudio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elbic-formerly-kugelaudio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/plans/elbic-formerly-kugelaudio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elbic-formerly-kugelaudio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/rules/elbic-formerly-kugelaudio-rules.yml
  title: ''
  type: Spectral
  url: rules/elbic-formerly-kugelaudio-rules.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/json-ld/elbic-formerly-kugelaudio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elbic-formerly-kugelaudio-context.jsonld
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/vocabulary/elbic-formerly-kugelaudio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elbic-formerly-kugelaudio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/data-model/elbic-formerly-kugelaudio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elbic-formerly-kugelaudio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/changelog/elbic-formerly-kugelaudio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elbic-formerly-kugelaudio-changelog.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/conventions/elbic-formerly-kugelaudio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/elbic-formerly-kugelaudio-conventions.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/conventions/elbic-formerly-kugelaudio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elbic-formerly-kugelaudio-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://elbic.com/trust/
- group: auth
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/authentication/elbic-formerly-kugelaudio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elbic-formerly-kugelaudio-authentication.yml
- group: operate
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/lifecycle/elbic-formerly-kugelaudio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/elbic-formerly-kugelaudio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/lifecycle/elbic-formerly-kugelaudio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elbic-formerly-kugelaudio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/errors/elbic-formerly-kugelaudio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elbic-formerly-kugelaudio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/conformance/elbic-formerly-kugelaudio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elbic-formerly-kugelaudio-conformance.yml
- group: other
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/overlays/elbic-formerly-kugelaudio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elbic-formerly-kugelaudio-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/llms/elbic-formerly-kugelaudio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elbic-formerly-kugelaudio-llms.txt
- group: build
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/mcp/elbic-formerly-kugelaudio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/elbic-formerly-kugelaudio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/mcp/elbic-formerly-kugelaudio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/elbic-formerly-kugelaudio-mcp.yml
- group: auth
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/well-known/elbic-formerly-kugelaudio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elbic-formerly-kugelaudio-security.txt
- group: agent
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/well-known/elbic-formerly-kugelaudio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elbic-formerly-kugelaudio-well-known.yml
- group: other
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/hosts/elbic-formerly-kugelaudio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elbic-formerly-kugelaudio-hosts.yml
- group: build
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/packages/elbic-formerly-kugelaudio-packages.yml
  title: ''
  type: SDKs
  url: packages/elbic-formerly-kugelaudio-packages.yml
- group: build
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/packages/elbic-formerly-kugelaudio-packages.yml
  title: ''
  type: Packages
  url: packages/elbic-formerly-kugelaudio-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.elbic.com`
- group: auth
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/security/elbic-formerly-kugelaudio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elbic-formerly-kugelaudio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elbic-formerly-kugelaudio/security/elbic-formerly-kugelaudio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elbic-formerly-kugelaudio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elbic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elbic.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.elbic.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.elbic.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.elbic.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://elbic.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.elbic.com/status
- group: company
  title: ''
  type: Blog
  url: https://elbic.com/articles/
- group: company
  title: ''
  type: Newsroom
  url: https://elbic.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kugelaudio
- group: start
  title: ''
  type: SignUp
  url: https://www.kugelaudio.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://www.kugelaudio.com/en/signin
- group: operate
  title: ''
  type: Support
  url: https://elbic.com/contact/
- group: company
  title: ''
  type: AboutUs
  url: https://elbic.com/company/
- group: other
  title: ''
  type: Enterprise
  url: https://elbic.com/enterprise/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elbic.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elbic.com/privacy/
- group: other
  title: ''
  type: Imprint
  url: https://elbic.com/imprint/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kugelaudio
- group: other
  title: ''
  type: X
  url: https://x.com/kugelaudio
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.elbic.com/openapi.json
  - status: null
    url: https://docs.elbic.com/mcp
  - status: 401
    url: https://elbic.com/mcp
  - status: 401
    url: https://www.kugelaudio.com/mcp
  - status: 200
    url: https://elbic.com/
  reason: partner-login
  state: gated
created: '2026-12-15'
description: elbic is the European voice AI brand operated by KugelAudio GmbH (Berlin, Germany; Y Combinator backed), formerly marketed as KugelAudio. It offers voice models for live conversations, text to speech, speech-to-speech, transcription (Kugel Ear) and noise removal (Clarity), delivered through a developer API with SDKs, an ElevenLabs-compatible proxy integration, and enterprise options for voice agents, phone menus, support bots and apps.
image: https://elbic.com/og/elbic.jpg
json_schemas:
- name: ApiKeyResponse
  property_count: 8
  slug: elbic-formerly-kugelaudio-api-key-response
- name: ElevenLabsModel
  property_count: 7
  slug: elbic-formerly-kugelaudio-eleven-labs-model
- name: SynthesizeRequest
  property_count: 13
  slug: elbic-formerly-kugelaudio-synthesize-request
- name: UpdateVoiceRequest
  property_count: 9
  slug: elbic-formerly-kugelaudio-update-voice-request
- name: VoiceDetailInfo
  property_count: 18
  slug: elbic-formerly-kugelaudio-voice-detail-info
- name: VoiceInfo
  property_count: 15
  slug: elbic-formerly-kugelaudio-voice-info
jsonld:
- class_count: 42
  name: Elbic Formerly Kugelaudio Context
  property_count: 94
  slug: elbic-formerly-kugelaudio-context
layout: provider
mcp_servers:
- description: elbic (formerly KugelAudio) documents two official remote MCP servers. The account server at https://www.elbic.com/mcp signs the person in with OAuth in the browser (no API key to copy) and exposes ac
  name: elbic (KugelAudio) MCP servers
  slug: elbic-kugelaudio-mcp-servers
modified: '2026-12-15'
name: elbic (formerly KugelAudio)
nav: Providers
network: true
overview: 'elbic (formerly KugelAudio) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Browser tokens API, Dictionaries API, ElevenLabs compatible API, and 4 more. Tagged areas include Company, Voice AI, Text-to-Speech, Speech Recognition, and Speech to Speech.


  The elbic (formerly KugelAudio) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  elbic (formerly KugelAudio)''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 43 more developer resources.'
plans:
- name: elbic (formerly KugelAudio) Plans Pricing
  plan_count: 7
  slug: elbic-formerly-kugelaudio-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 20
  name: elbic (formerly KugelAudio) Rate Limits
  slug: elbic-formerly-kugelaudio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: elbic (formerly KugelAudio) API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 6
  slug: elbic-formerly-kugelaudio-rules
score:
  band: exemplar
  composite: 72.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 17.9
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.2
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 84.1
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: elbic (formerly KugelAudio) Authentication
  slug: elbic-formerly-kugelaudio-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: elbic (formerly KugelAudio) Domain Security
  slug: elbic-formerly-kugelaudio-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: elbic (formerly KugelAudio) Trust Center
  slug: elbic-formerly-kugelaudio-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: kugelaudio-tts
  slug: kugelaudio-tts
slug: elbic-formerly-kugelaudio
tags:
- Company
- Voice AI
- Text-to-Speech
- Speech Recognition
- Speech to Speech
- Audio
- Artificial Intelligence
- Voice Agents
website: https://elbic.com/
---
