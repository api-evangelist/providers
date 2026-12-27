---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 1
  name: Tiro Agentic Access
  operation_count: 95
  slug: tiro-ooo-agentic-access
  summary_line: 95 operations · 40 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Operations for retrieving folders
  name: Tiro Folder API
  slug: tiro-ooo-folder-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Operations for managing notes and their paragraphs
  name: Tiro Note API
  slug: tiro-ooo-note-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Template-based document generation from notes
  name: Tiro Note Document API
  slug: tiro-ooo-note-document-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Operations for managing note document templates
  name: Tiro Note Document Template API
  slug: tiro-ooo-note-document-template-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Manage share links for notes
  name: Tiro Note Share Link API
  slug: tiro-ooo-note-share-link-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Operations for retrieving note summaries
  name: Tiro Note Summary API
  slug: tiro-ooo-note-summary-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Endpoints for organization API keys. An organization key is issued by an organization admin, carries fixed scopes chosen at issuance, and can reach the notes in every workspace that belongs to the org
  name: Tiro Organization API
  slug: tiro-ooo-organization-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Create, get, list, and end realtime transcription sessions. Audio and results flow over the WebSocket at `wsUrl`, documented in [WebSocket protocol](/en/developers/realtime-transcription/protocol). Av
  name: Tiro Realtime Transcription API
  slug: tiro-ooo-realtime-transcription-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Operations for voice file processing
  name: Tiro Voice File API
  slug: tiro-ooo-voice-file-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Access workspace wikis — unified knowledge graphs built from notes. Requires a workspace with wiki plan and activation enabled.
  name: Tiro Wiki API
  slug: tiro-ooo-wiki-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: Manage word memories to improve voice transcription accuracy. Register important terms like company names, people's names, and product names so Tiro recognizes them precisely during recording. Each te
  name: Tiro Word Memory API
  slug: tiro-ooo-word-memory-api
- baseURL: https://api.tiro.ooo
  baseurl_source: declared
  description: List the workspaces an API key can reach. Workspace-scoped endpoints take a `{workspaceGuid}` path segment; get it from `GET /v1/external/workspaces`.
  name: Tiro Workspace API
  slug: tiro-ooo-workspace-api
artifact_total: 32
asyncapis:
- description: ''
  name: Tiro Ooo Webhooks
  slug: tiro-ooo-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tiro-ooo/capabilities/tiro-ooo-capability-edges.yml
  title: Tiro Business Capability Map
  type: CapabilityMap
  url: capabilities/tiro-ooo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tiro-ooo/agentic-access/tiro-ooo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiro-ooo-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tiro-ooo/plans/tiro-ooo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiro-ooo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tiro-ooo/rules/tiro-ooo-rules.yml
  title: ''
  type: Spectral
  url: rules/tiro-ooo-rules.yml
- group: design
  href: https://artifacts.apis.io/tiro-ooo/json-ld/tiro-ooo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiro-ooo-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiro-ooo/vocabulary/tiro-ooo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiro-ooo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tiro-ooo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tiro-ooo/asyncapi/tiro-ooo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tiro-ooo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tiro-ooo/data-model/tiro-ooo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiro-ooo-data-model.yml
- group: build
  href: https://artifacts.apis.io/tiro-ooo/cli/tiro-ooo-cli.yml
  title: ''
  type: CLI
  url: cli/tiro-ooo-cli.yml
- group: operate
  href: https://artifacts.apis.io/tiro-ooo/changelog/tiro-ooo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tiro-ooo-changelog.yml
- group: design
  href: https://artifacts.apis.io/tiro-ooo/conventions/tiro-ooo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiro-ooo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tiro.ooo/security
- group: auth
  href: https://artifacts.apis.io/tiro-ooo/authentication/tiro-ooo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiro-ooo-authentication.yml
- group: design
  href: https://artifacts.apis.io/tiro-ooo/errors/tiro-ooo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiro-ooo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tiro-ooo/conformance/tiro-ooo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiro-ooo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tiro-ooo/llms/tiro-ooo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiro-ooo-llms.txt
- group: other
  href: https://artifacts.apis.io/tiro-ooo/a2a/tiro-ooo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tiro-ooo-a2a.yml
- group: auth
  href: https://artifacts.apis.io/tiro-ooo/well-known/tiro-ooo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tiro-ooo-security.txt
- group: agent
  href: https://artifacts.apis.io/tiro-ooo/well-known/tiro-ooo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiro-ooo-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiro-ooo/hosts/tiro-ooo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiro-ooo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiro-ooo/vendors/tiro-ooo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiro-ooo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiro.ooo/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiro.ooo/
- group: auth
  title: ''
  type: Security
  url: https://tiro.ooo/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiro.ooo/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tiro.ooo/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://tiro.ooo/press
- group: company
  title: ''
  type: Blog
  url: https://tiro.ooo/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tiro.ooo/en/guide/start/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tiro.ooo/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tiro.ooo/en/developers/reference/external-viewers
- group: auth
  href: https://artifacts.apis.io/tiro-ooo/security/tiro-ooo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tiro-ooo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tiro-ooo/security/tiro-ooo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tiro-ooo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tiro-ooo/security/tiro-ooo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiro-ooo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiro.ooo/
created: '2026-11-26'
description: Tiro provides AI‑powered meeting notes that transcribe and translate conversations in real time and turn them into documents using customer‑defined templates. The service captures audio from phones, watches, or browsers and syncs the resulting notes with tools such as Slack, Notion, and Teams for teams and enterprises. It also offers security certifications including SOC 2, ISO 27001, and HIPAA compliance for enterprise customers.
image: https://cdn.tiro.ooo/og_image_1600x800_en.png
json_schemas:
- name: FolderDetail
  property_count: 10
  slug: tiro-ooo-folder-detail
- name: Note
  property_count: 17
  slug: tiro-ooo-note
- name: Paragraph
  property_count: 11
  slug: tiro-ooo-paragraph
- name: RealtimeTranscription
  property_count: 13
  slug: tiro-ooo-realtime-transcription
- name: VoiceFileJob
  property_count: 7
  slug: tiro-ooo-voice-file-job
- name: WikiPageDetail
  property_count: 19
  slug: tiro-ooo-wiki-page-detail
jsonld:
- class_count: 89
  name: Tiro Ooo Context
  property_count: 179
  slug: tiro-ooo-context
layout: provider
modified: '2026-11-26'
name: Tiro
nav: Providers
network: true
overview: 'Tiro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Folder API, Note API, Note Document API, and 9 more. Tagged areas include AI Meeting Notes, Transcription, Translation, Enterprise Security, and Document Automation.


  The Tiro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tiro''s developer surface includes CLI, changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 29 more developer resources.'
plans:
- name: Tiro Plans Pricing
  plan_count: 5
  slug: tiro-ooo-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Tiro API Rules
  rule_count: 67
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 12
  slug: tiro-ooo-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 63.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.05
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 85.9
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Tiro Authentication
  slug: tiro-ooo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tiro Domain Security
  slug: tiro-ooo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tiro Vulnerability Disclosure
  slug: tiro-ooo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tiro Trust Center
  slug: tiro-ooo-trust-center
  summary_line: SOC 2, ISO 27001, FIPS 140
skill_count: 5
skills:
- name: tiro-ooo-create-and-retrieve-folder
  slug: tiro-ooo-create-and-retrieve-folder
  url: https://artifacts.apis.io/tiro-ooo/skills/tiro-ooo-create-and-retrieve-folder.md
- name: tiro-ooo-create-and-retrieve-note-document
  slug: tiro-ooo-create-and-retrieve-note-document
  url: https://artifacts.apis.io/tiro-ooo/skills/tiro-ooo-create-and-retrieve-note-document.md
- name: tiro-ooo-create-or-update-note
  slug: tiro-ooo-create-or-update-note
  url: https://artifacts.apis.io/tiro-ooo/skills/tiro-ooo-create-or-update-note.md
- name: tiro-ooo-process-voice-file
  slug: tiro-ooo-process-voice-file
  url: https://artifacts.apis.io/tiro-ooo/skills/tiro-ooo-process-voice-file.md
- name: tiro-ooo-realtime-transcription-workflow
  slug: tiro-ooo-realtime-transcription-workflow
  url: https://artifacts.apis.io/tiro-ooo/skills/tiro-ooo-realtime-transcription-workflow.md
slug: tiro-ooo
tags:
- AI Meeting Notes
- Transcription
- Translation
- Enterprise Security
- Document Automation
website: https://tiro.ooo/
---
