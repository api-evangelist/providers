---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 1
  name: VoiceCheap Agentic Access
  operation_count: 161
  slug: voicecheap-ai-agentic-access
  summary_line: 161 operations · 108 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The account API from VoiceCheap, for account.
  name: VoiceCheap Account API
  slug: voicecheap-ai-account-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The discovery API from VoiceCheap, for discovery.
  name: VoiceCheap Discovery API
  slug: voicecheap-ai-discovery-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The folders API from VoiceCheap, for folders.
  name: VoiceCheap Folders API
  slug: voicecheap-ai-folders-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The glossary API from VoiceCheap, for glossary.
  name: VoiceCheap Glossary API
  slug: voicecheap-ai-glossary-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The images API from VoiceCheap, for images.
  name: VoiceCheap Images API
  slug: voicecheap-ai-images-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The oauth API from VoiceCheap, for oauth.
  name: VoiceCheap OAuth API
  slug: voicecheap-ai-oauth-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The projects API from VoiceCheap, for projects.
  name: VoiceCheap Projects API
  slug: voicecheap-ai-projects-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The publishing API from VoiceCheap, for publishing.
  name: VoiceCheap Publishing API
  slug: voicecheap-ai-publishing-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The requests API from VoiceCheap, for requests.
  name: VoiceCheap Requests API
  slug: voicecheap-ai-requests-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The settings API from VoiceCheap, for settings.
  name: VoiceCheap Settings API
  slug: voicecheap-ai-settings-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The subtitles API from VoiceCheap, for subtitles.
  name: VoiceCheap Subtitles API
  slug: voicecheap-ai-subtitles-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The team API from VoiceCheap, for team.
  name: VoiceCheap Team API
  slug: voicecheap-ai-team-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The thumbnails API from VoiceCheap, for thumbnails.
  name: VoiceCheap Thumbnails API
  slug: voicecheap-ai-thumbnails-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The transcription API from VoiceCheap, for transcription.
  name: VoiceCheap Transcription API
  slug: voicecheap-ai-transcription-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The translations API from VoiceCheap, for translations.
  name: VoiceCheap Translations API
  slug: voicecheap-ai-translations-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The tts API from VoiceCheap, for tts.
  name: VoiceCheap Tts API
  slug: voicecheap-ai-tts-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The usage API from VoiceCheap, for usage.
  name: VoiceCheap Usage API
  slug: voicecheap-ai-usage-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The voices API from VoiceCheap, for voices.
  name: VoiceCheap Voices API
  slug: voicecheap-ai-voices-api
- baseURL: https://api.voicecheap.ai
  baseurl_source: declared
  description: The webhooks API from VoiceCheap, for webhooks.
  name: VoiceCheap Webhooks API
  slug: voicecheap-ai-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Voicecheap Ai Webhooks
  slug: voicecheap-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/voicecheap-ai/capabilities/voicecheap-ai-capability-edges.yml
  title: VoiceCheap Business Capability Map
  type: CapabilityMap
  url: capabilities/voicecheap-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voicecheap-ai/agentic-access/voicecheap-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voicecheap-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/voicecheap-ai/plans/voicecheap-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voicecheap-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voicecheap-ai/rules/voicecheap-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/voicecheap-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/voicecheap-ai/vocabulary/voicecheap-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voicecheap-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voicecheap-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voicecheap-ai/asyncapi/voicecheap-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/voicecheap-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/voicecheap-ai/conventions/voicecheap-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/voicecheap-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/voicecheap-ai/conventions/voicecheap-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voicecheap-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/voicecheap-ai/authentication/voicecheap-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voicecheap-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/voicecheap-ai/errors/voicecheap-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voicecheap-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voicecheap-ai/conformance/voicecheap-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voicecheap-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voicecheap-ai/llms/voicecheap-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicecheap-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/voicecheap-ai/well-known/voicecheap-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voicecheap-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/voicecheap-ai/hosts/voicecheap-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voicecheap-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/voicecheap-ai/vendors/voicecheap-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voicecheap-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voicecheap.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voicecheap.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voicecheap.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.voicecheap.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.voicecheap.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.voicecheap.ai/docs/api-reference/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VoiceCheap
- group: auth
  href: https://artifacts.apis.io/voicecheap-ai/scopes/voicecheap-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/voicecheap-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/voicecheap-ai/security/voicecheap-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicecheap-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicecheap.ai/
created: '2026-11-28'
description: VoiceCheap is an AI-powered video dubbing and translation platform that enables creators, educators, and businesses to localize their video content into 70+ languages. It offers natural voice cloning, precise lip‑sync, and managed localization services, helping users expand their global reach efficiently.
image: https://www.voicecheap.ai/open-graph.png
layout: provider
modified: '2026-11-28'
name: VoiceCheap
nav: Providers
network: true
overview: 'VoiceCheap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Discovery API, Folders API, and 16 more. Tagged areas include Video Dubbing, Translation, Subtitle Generation, AI Text‑to‑Speech, and Creator Tools.


  The VoiceCheap catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VoiceCheap''s developer surface includes authentication, pricing, documentation, API reference, and 22 more developer resources.'
plans:
- name: VoiceCheap Plans Pricing
  plan_count: 5
  slug: voicecheap-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: VoiceCheap API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 13
  slug: voicecheap-ai-rules
scopes:
- name: VoiceCheap Scopes
  scope_count: 33
  slug: voicecheap-ai-scopes
  summary_line: 33 scopes · authorizationCode
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 59.4
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: VoiceCheap Authentication
  slug: voicecheap-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: VoiceCheap Domain Security
  slug: voicecheap-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: voicecheap-ai-create-custom-voice
  slug: voicecheap-ai-create-custom-voice
  url: https://artifacts.apis.io/voicecheap-ai/skills/voicecheap-ai-create-custom-voice.md
- name: voicecheap-ai-create-subtitles
  slug: voicecheap-ai-create-subtitles
  url: https://artifacts.apis.io/voicecheap-ai/skills/voicecheap-ai-create-subtitles.md
- name: voicecheap-ai-create-voice
  slug: voicecheap-ai-create-voice
  url: https://artifacts.apis.io/voicecheap-ai/skills/voicecheap-ai-create-voice.md
slug: voicecheap-ai
tags:
- Video Dubbing
- Translation
- Subtitle Generation
- AI Text‑to‑Speech
- Creator Tools
website: https://voicecheap.ai/
---
