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
    agent_card: flavored
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Oruk Agentic Access
  operation_count: 19
  slug: oruk-ai-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 3
apis:
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Affect API from oruk-ai — 2 operation(s) for affect.
  name: oruk-ai Affect API
  slug: oruk-ai-affect-api
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  description: The Audio API from oruk-ai — 8 operation(s) for audio.
  name: oruk-ai Audio API
  slug: oruk-ai-audio-api
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  description: The Client Token API from oruk-ai — 1 operation(s) for client token.
  name: oruk-ai Client Token API
  slug: oruk-ai-client-token-api
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Livez API from oruk-ai — 1 operation(s) for livez.
  name: oruk-ai Livez API
  slug: oruk-ai-livez-api
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  description: The Models API from oruk-ai — 2 operation(s) for models.
  name: oruk-ai Models API
  slug: oruk-ai-models-api
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  description: The OrukZero API from oruk-ai — 2 operation(s) for orukzero.
  name: oruk-ai Oruk Zero API
  slug: oruk-ai-orukzero-api
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from oruk-ai — 1 operation(s) for pricing.
  name: oruk-ai Pricing API
  slug: oruk-ai-pricing-api
- baseURL: https://speech-api.oruk.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Readyz API from oruk-ai — 1 operation(s) for readyz.
  name: oruk-ai Readyz API
  slug: oruk-ai-readyz-api
artifact_total: 27
common:
- group: commercial
  href: https://artifacts.apis.io/oruk-ai/finops/oruk-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/oruk-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/oruk-ai/a2a/oruk-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oruk-ai-a2a.yml
- group: design
  href: https://artifacts.apis.io/oruk-ai/conventions/oruk-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oruk-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/oruk-ai/conventions/oruk-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oruk-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/oruk-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/oruk-ai/agentic-access/oruk-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oruk-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oruk-ai/plans/oruk-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oruk-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oruk-ai/rules/oruk-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/oruk-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/oruk-ai/json-ld/oruk-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oruk-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/oruk-ai/vocabulary/oruk-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oruk-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oruk-ai/data-model/oruk-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oruk-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oruk-ai/changelog/oruk-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oruk-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://oruk.ai/security
- group: design
  href: https://artifacts.apis.io/oruk-ai/errors/oruk-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oruk-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oruk-ai/conformance/oruk-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oruk-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oruk-ai/llms/oruk-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oruk-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/oruk-ai/mcp/oruk-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oruk-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/oruk-ai/well-known/oruk-ai-speech-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oruk-ai-speech-api-security.txt
- group: auth
  href: https://artifacts.apis.io/oruk-ai/well-known/oruk-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oruk-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/oruk-ai/well-known/oruk-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oruk-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/oruk-ai/hosts/oruk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oruk-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/oruk-ai/vendors/oruk-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oruk-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://oruk.ai/status
- group: auth
  title: ''
  type: Security
  url: https://oruk.ai/security
- group: build
  title: ''
  type: SDKs
  url: https://oruk.ai/sdk/oruk-ai-sdk-0.2.15.tgz
- group: start
  title: ''
  type: Login
  url: https://oruk.ai/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://oruk.ai/changelog
- group: auth
  href: https://artifacts.apis.io/oruk-ai/authentication/oruk-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oruk-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oruk-ai/security/oruk-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oruk-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oruk-ai/security/oruk-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oruk-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oruk-ai/security/oruk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oruk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oruk.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://oruk.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://oruk.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://oruk.ai/docs#quickstart
- group: operate
  title: ''
  type: Support
  url: https://oruk.ai/#contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Oruk-AI
- group: commercial
  title: ''
  type: Pricing
  url: https://oruk.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oruk.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oruk.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/oruk-ai/terms/oruk-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oruk-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oruk-ai/privacy/oruk-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oruk-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oruk-ai/eligibility/oruk-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oruk-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oruk-ai/ai-preferences/oruk-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oruk-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oruk-ai/data-license/oruk-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oruk-ai-data-license.yml
created: '2026-10-30'
description: Oruk AI provides speech understanding APIs that enable transcription and vocal delivery analysis for both recorded audio and live speech. Their platform supports multiple languages and offers various output formats tailored to developers integrating speech AI into applications such as voice assistants, call analytics, and content creation tools. The service emphasizes low latency, high accuracy models, and flexible pricing options for different usage scales.
finops:
- has_sources: true
  method: derived
  name: Oruk Finops
  primary_unit: seat
  service_category: ''
  slug: oruk-ai-finops
  template: false
image: https://oruk.ai/brand/web/2026-09-09-light-signal/home.png
json_schemas:
- name: OrukeetRequest
  property_count: 7
  slug: oruk-ai-orukeet-request
- name: OrukeetTranscription
  property_count: 17
  slug: oruk-ai-orukeet-transcription
- name: Resonance2SidecarResponse
  property_count: 19
  slug: oruk-ai-resonance2-sidecar-response
- name: Spectra2PreparedSession
  property_count: 6
  slug: oruk-ai-spectra2-prepared-session
- name: Spectra2Result
  property_count: 11
  slug: oruk-ai-spectra2-result
- name: Spectra2StreamSession
  property_count: 9
  slug: oruk-ai-spectra2-stream-session
- name: SpeechResult
  property_count: 14
  slug: oruk-ai-speech-result
- name: DetectionResponse
  property_count: 13
  slug: oruk-ai-synthetic-speech-detection-response
jsonld:
- class_count: 27
  name: Oruk Ai Context
  property_count: 112
  slug: oruk-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at oruk.ai.
  name: Oruk MCP Server
  slug: oruk-ai-mcp-yml
modified: '2026-10-30'
name: Oruk
nav: Providers
network: true
overview: 'Oruk publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including oruk-ai Affect API, oruk-ai Audio API, oruk-ai Client Token API, and 5 more. Tagged areas include Company, Speech, Artificial Intelligence, Transcription, and Voice.


  The Oruk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oruk''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 38 more developer resources.'
plans:
- name: Oruk Plans Pricing
  plan_count: 4
  slug: oruk-ai-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Oruk API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 6
  slug: oruk-ai-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.6
  coverage:
    artifact_dirs: 39
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 56.4
    discoverability: 90.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oruk-ai/oruk-ai-2026-11-03T140740.png
security:
- kind: authentication
  name: Oruk Authentication
  slug: oruk-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Oruk Domain Security
  slug: oruk-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oruk Vulnerability Disclosure
  slug: oruk-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Oruk Trust Center
  slug: oruk-ai-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: transcription
  slug: oruk-ai-transcription
slug: oruk-ai
tags:
- Company
- Speech
- Artificial Intelligence
- Transcription
- Voice
website: https://oruk.ai/
---
