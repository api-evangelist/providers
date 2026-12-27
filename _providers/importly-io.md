---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Importly Agentic Access
  operation_count: 17
  slug: importly-io-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 1
apis:
- description: Hosted remote Streamable HTTP MCP server that exposes Importly media import, transcription, metadata, collection listing and balance tools plus an integration-guide tool to AI agents, authenticated by
  name: Importly MCP Server
  slug: importly-mcp-server
- baseURL: https://api.importly.io
  baseurl_source: declared
  description: Your credit balance.
  name: Importly Account API
  slug: importly-io-account-api
- baseURL: https://api.importly.io
  baseurl_source: declared
  description: Stored S3 credentials. These calls carry secrets, so the docs playground is off for them.
  name: Importly Account settings API
  slug: importly-io-account-settings-api
- baseURL: https://api.importly.io
  baseurl_source: declared
  description: Download video or audio from a URL.
  name: Importly Media API
  slug: importly-io-media-api
- baseURL: https://api.importly.io
  baseurl_source: declared
  description: Read a URL's title, duration, thumbnail, download options and more without downloading the media.
  name: Importly Metadata API
  slug: importly-io-metadata-api
- baseURL: https://api.importly.io
  baseurl_source: declared
  description: Turn a media URL into text with timestamped segments.
  name: Importly Transcripts API
  slug: importly-io-transcripts-api
- baseURL: https://api.importly.io
  baseurl_source: declared
  description: Requests Importly sends to your `webhookUrl` when a job succeeds or fails.
  name: Importly Webhooks API
  slug: importly-io-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Importly Io Webhooks
  slug: importly-io-webhooks
common:
- group: build
  href: https://artifacts.apis.io/importly-io/integrations/importly-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/importly-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/importly-io/agentic-access/importly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/importly-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/importly-io/rate-limits/importly-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/importly-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/importly-io/plans/importly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/importly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/importly-io/rules/importly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/importly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/importly-io/json-ld/importly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/importly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/importly-io/vocabulary/importly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/importly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/importly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/importly-io/asyncapi/importly-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/importly-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/importly-io/data-model/importly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/importly-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/importly-io/changelog/importly-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/importly-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/importly-io/conventions/importly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/importly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/importly-io/conventions/importly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/importly-io-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.importly.io/
- group: design
  href: https://artifacts.apis.io/importly-io/lifecycle/importly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/importly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/importly-io/errors/importly-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/importly-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/importly-io/errors/importly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/importly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/importly-io/conformance/importly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/importly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/importly-io/llms/importly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/importly-io-llms.txt
- group: build
  href: https://artifacts.apis.io/importly-io/mcp/importly-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/importly-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/importly-io/mcp/importly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/importly-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/importly-io/well-known/importly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/importly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/importly-io/hosts/importly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/importly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/importly-io/vendors/importly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/importly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/importly-io/packages/importly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/importly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/importly-io/packages/importly-io-packages.yml
  title: ''
  type: Packages
  url: packages/importly-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.importly.io&
- group: auth
  href: https://artifacts.apis.io/importly-io/authentication/importly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/importly-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.importly.io/
- group: auth
  href: https://artifacts.apis.io/importly-io/security/importly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/importly-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.importly.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.importly.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.importly.io/docs/quick-start
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.importly.io/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.importly.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.importly.io/pricing
- group: start
  title: ''
  type: Login
  url: https://www.importly.io/login?mode=signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.importly.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.importly.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/importly-io
- group: build
  title: Importly MCP server source
  type: SourceCode
  url: https://github.com/yyildiz/importly-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.importly.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.importly.io/privacy
created: '2026-12-25'
description: Importly is a video and audio ingestion API that turns a link from YouTube, TikTok, X, Instagram, Vimeo, podcasts and other public media sites into a downloadable file, a timestamped transcript (from captions or built-in speech-to-text) or metadata. Jobs run asynchronously with polling or signed webhooks, files go to hosted storage or the customer's own S3/R2/B2 bucket, billing is a prepaid usage balance, and the same API key works over a hosted remote MCP server at mcp.importly.io for AI agents.
image: https://www.importly.io/favicon.ico
json_schemas:
- name: BasicMetadataStatus
  property_count: 11
  slug: importly-io-basic-metadata-status
- name: ImportRequest
  property_count: 24
  slug: importly-io-import-request
- name: ImportStatus
  property_count: 21
  slug: importly-io-import-status
- name: MetadataStatus
  property_count: 11
  slug: importly-io-metadata-status
- name: TranscribeRequest
  property_count: 11
  slug: importly-io-transcribe-request
- name: TranscriptionStatus
  property_count: 14
  slug: importly-io-transcription-status
jsonld:
- class_count: 32
  name: Importly Io Context
  property_count: 123
  slug: importly-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.importly.io over streamable HTTP requiring OAuth; 12 tools listed.
  name: Importly MCP Server
  slug: importly-mcp-server
modified: '2026-12-25'
name: Importly
nav: Providers
network: true
overview: 'Importly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Account settings API, Media API, and 4 more. Tagged areas include Company, Video, Audio, Transcription, and Media.


  The Importly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Importly''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Importly Plans Pricing
  plan_count: 1
  slug: importly-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 20
  name: Importly Rate Limits
  slug: importly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Importly API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 2
  slug: importly-io-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.49
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Importly Authentication
  slug: importly-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Importly Domain Security
  slug: importly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: add-video-transcripts-downloads
  slug: importly-io-add-video-transcripts-downloads
  url: https://artifacts.apis.io/importly-io/skills/importly-io-add-video-transcripts-downloads.md
- name: importly-transcribe-a-video-link
  slug: importly-io-transcribe-a-video-link
  url: https://artifacts.apis.io/importly-io/skills/importly-io-transcribe-a-video-link.md
- name: video-transcript-to-markdown
  slug: importly-io-video-transcript-to-markdown
  url: https://artifacts.apis.io/importly-io/skills/importly-io-video-transcript-to-markdown.md
slug: importly-io
tags:
- Company
- Video
- Audio
- Transcription
- Media
- Metadata
- MCP
- Webhook
website: https://www.importly.io/
---
