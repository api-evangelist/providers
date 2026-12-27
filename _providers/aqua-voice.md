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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Aqua Voice Agentic Access
  operation_count: 18
  slug: aqua-voice-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets AI apps such as Claude and ChatGPT search and read Aqua Voice Notetaker meetings, stored dictations and screenshots, and manage customizations, settings,
  name: Aqua MCP
  slug: aqua-mcp
- baseURL: https://api.aquavoice.com/v1
  baseurl_source: declared
  description: Dictionary terms, text replacements, and custom transcript instructions.
  name: Aqua Voice Customizations API
  slug: aqua-voice-customizations-api
- baseURL: https://api.aquavoice.com/v1
  baseurl_source: declared
  description: Aqua dictation and voice editing with the user's preferences and customizations.
  name: Aqua Voice Dictation API
  slug: aqua-voice-dictation-api
- baseURL: https://api.aquavoice.com/v1
  baseurl_source: declared
  description: Current user, credential, and history availability.
  name: Aqua Voice Principal API
  slug: aqua-voice-principal-api
- baseURL: https://api.aquavoice.com/v1
  baseurl_source: declared
  description: Stored dictations, including transcripts.
  name: Aqua Voice Sessions API
  slug: aqua-voice-sessions-api
- baseURL: https://api.aquavoice.com/v1
  baseurl_source: declared
  description: Aqua app preferences supported by the public API.
  name: Aqua Voice Settings API
  slug: aqua-voice-settings-api
- baseURL: https://api.aquavoice.com/v1
  baseurl_source: declared
  description: Avalon batch speech-to-text. OpenAI-compatible.
  name: Aqua Voice Transcription API
  slug: aqua-voice-transcription-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/aqua-voice/capabilities/aqua-voice-capability-edges.yml
  title: Aqua Voice Business Capability Map
  type: CapabilityMap
  url: capabilities/aqua-voice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aqua-voice/agentic-access/aqua-voice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aqua-voice-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aqua-voice/rate-limits/aqua-voice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aqua-voice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aqua-voice/plans/aqua-voice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aqua-voice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/rules/aqua-voice-rules.yml
  title: ''
  type: Spectral
  url: rules/aqua-voice-rules.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/json-ld/aqua-voice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aqua-voice-context.jsonld
- group: design
  href: https://artifacts.apis.io/aqua-voice/vocabulary/aqua-voice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aqua-voice-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aqua-voice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/data-model/aqua-voice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aqua-voice-data-model.yml
- group: build
  href: https://artifacts.apis.io/aqua-voice/cli/aqua-voice-cli.yml
  title: ''
  type: CLI
  url: cli/aqua-voice-cli.yml
- group: operate
  href: https://artifacts.apis.io/aqua-voice/changelog/aqua-voice-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aqua-voice-changelog.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/conventions/aqua-voice-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aqua-voice-conventions.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/conventions/aqua-voice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aqua-voice-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/aquavoice.com/trust/6f0ehpcbakfh2e73cnoo3r
- group: auth
  href: https://artifacts.apis.io/aqua-voice/security/aqua-voice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aqua-voice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aqua-voice/scopes/aqua-voice-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aqua-voice-scopes.yml
- group: operate
  href: https://artifacts.apis.io/aqua-voice/lifecycle/aqua-voice-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aqua-voice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/lifecycle/aqua-voice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aqua-voice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/errors/aqua-voice-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aqua-voice-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/errors/aqua-voice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aqua-voice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aqua-voice/conformance/aqua-voice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aqua-voice-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aqua-voice/llms/aqua-voice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aqua-voice-llms.txt
- group: build
  href: https://artifacts.apis.io/aqua-voice/mcp/aqua-voice-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aqua-voice-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aqua-voice/mcp/aqua-voice-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aqua-voice-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aqua-voice/well-known/aqua-voice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aqua-voice-well-known.yml
- group: other
  href: https://artifacts.apis.io/aqua-voice/hosts/aqua-voice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aqua-voice-hosts.yml
- group: build
  href: https://artifacts.apis.io/aqua-voice/integrations/aqua-voice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aqua-voice-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aqua-voice/vendors/aqua-voice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aqua-voice-vendors.yml
- group: build
  href: https://artifacts.apis.io/aqua-voice/packages/aqua-voice-packages.yml
  title: ''
  type: SDKs
  url: packages/aqua-voice-packages.yml
- group: build
  href: https://artifacts.apis.io/aqua-voice/packages/aqua-voice-packages.yml
  title: ''
  type: Packages
  url: packages/aqua-voice-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aquavoice.com/guide/security
- group: auth
  href: https://artifacts.apis.io/aqua-voice/authentication/aqua-voice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aqua-voice-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aqua-voice/security/aqua-voice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aqua-voice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aquavoice.com
- group: docs
  title: ''
  type: Documentation
  url: https://aquavoice.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://aquavoice.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://aquavoice.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://aquavoice.com/support
- group: company
  title: ''
  type: Blog
  url: https://aquavoice.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://aquavoice.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://aquavoice.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.aquavoice.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.aquavoice.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aquavoice.com/info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aquavoice.com/info/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aqua-voice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aquavoice.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aquavoice.com/api
created: '2026-12-09'
description: 'Aqua Voice is AI voice dictation for Mac, Windows, iPhone and Android: hold one key, talk into any app, and get clean, formatted text, with a Notetaker that takes meeting notes with no bot in the call. Its developer surface is the Aqua API (dictation, voice edits, stored dictation history, transcript customizations, app settings, and OpenAI-compatible Avalon speech-to-text transcription), a remote Aqua MCP server for AI apps, and the aqua command-line tool. Aqua Voice, Inc. is backed by Y Combinator.'
image: https://raw.githubusercontent.com/aqua-voice/aqua-cursor-plugin/26c6d1e065d27bb9cf0a7098fe5ae56906849b37/assets/icon.png
json_schemas:
- name: Customizations
  property_count: 7
  slug: aqua-voice-customizations
- name: CustomizationsUpdate
  property_count: 3
  slug: aqua-voice-customizations-update
- name: CustomizationsUpdated
  property_count: 8
  slug: aqua-voice-customizations-updated
- name: DiarizedTranscription
  property_count: 8
  slug: aqua-voice-diarized-transcription
- name: DictationRequest
  property_count: 13
  slug: aqua-voice-dictation-request
- name: DictationResult
  property_count: 9
  slug: aqua-voice-dictation-result
- name: Principal
  property_count: 9
  slug: aqua-voice-principal
- name: SessionDetail
  property_count: 11
  slug: aqua-voice-session-detail
- name: Settings
  property_count: 3
  slug: aqua-voice-settings
- name: SettingsUpdate
  property_count: 2
  slug: aqua-voice-settings-update
- name: TranscriptionRequest
  property_count: 10
  slug: aqua-voice-transcription-request
jsonld:
- class_count: 26
  name: Aqua Voice Context
  property_count: 87
  slug: aqua-voice-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.aquavoice.com requiring OAuth; 27 tools listed.
  name: Aqua MCP
  slug: aqua-mcp
modified: '2026-12-09'
name: Aqua Voice
nav: Providers
network: true
overview: 'Aqua Voice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Customizations API, Dictation API, Principal API, and 4 more. Tagged areas include Company, Voice, Dictation, Speech-to-Text, and Transcription.


  The Aqua Voice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aqua Voice''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 41 more developer resources.'
plans:
- name: Aqua Voice Plans Pricing
  plan_count: 4
  slug: aqua-voice-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Aqua Voice Rate Limits
  slug: aqua-voice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Aqua Voice API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: aqua-voice-rules
scopes:
- name: Aqua Voice Scopes
  scope_count: 5
  slug: aqua-voice-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 15.1
      score: 35.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.73
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 78.9
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 78.6
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Aqua Voice Authentication
  slug: aqua-voice-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aqua Voice Domain Security
  slug: aqua-voice-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Aqua Voice Trust Center
  slug: aqua-voice-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: aqua-voice-dictate-audio
  slug: aqua-voice-dictate-audio
  url: https://artifacts.apis.io/aqua-voice/skills/aqua-voice-dictate-audio.md
- name: aqua-voice-manage-customizations
  slug: aqua-voice-manage-customizations
  url: https://artifacts.apis.io/aqua-voice/skills/aqua-voice-manage-customizations.md
- name: aqua-voice-transcribe-long-audio
  slug: aqua-voice-transcribe-long-audio
  url: https://artifacts.apis.io/aqua-voice/skills/aqua-voice-transcribe-long-audio.md
slug: aqua-voice
tags:
- Company
- Voice
- Dictation
- Speech-to-Text
- Transcription
- Artificial Intelligence
- MCP
- Productivity
website: https://aquavoice.com
---
