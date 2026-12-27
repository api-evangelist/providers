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
  - sandbox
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: ConvertFly Agentic Access
  operation_count: 21
  slug: convertfly-io-agentic-access
  summary_line: 21 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that lets agents convert, compress, merge and OCR documents, images, audio and video, and capture web pages. Listed in the official MCP registry '
  name: ConvertFly MCP Server
  slug: convertfly-mcp
- baseURL: https://convertfly.io/api/v1
  baseurl_source: declared
  description: Manage API keys
  name: ConvertFly API keys API
  slug: convertfly-io-api-keys-api
- baseURL: https://convertfly.io/api/v1
  baseurl_source: declared
  description: Create and monitor conversion jobs
  name: ConvertFly Jobs API
  slug: convertfly-io-jobs-api
- baseURL: https://convertfly.io/api/v1
  baseurl_source: declared
  description: Discover supported operations
  name: ConvertFly Operations API
  slug: convertfly-io-operations-api
- baseURL: https://convertfly.io/api/v1
  baseurl_source: declared
  description: Inspect and manage individual tasks
  name: ConvertFly Tasks API
  slug: convertfly-io-tasks-api
- baseURL: https://convertfly.io/api/v1
  baseurl_source: declared
  description: Manage webhook endpoints
  name: ConvertFly Webhooks API
  slug: convertfly-io-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Convertfly Io Webhooks
  slug: convertfly-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/convertfly-io/agentic-access/convertfly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convertfly-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/convertfly-io/rate-limits/convertfly-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convertfly-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convertfly-io/plans/convertfly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convertfly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/rules/convertfly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/convertfly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/json-ld/convertfly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/convertfly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/convertfly-io/vocabulary/convertfly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convertfly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/convertfly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/asyncapi/convertfly-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/convertfly-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/data-model/convertfly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/convertfly-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/conventions/convertfly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convertfly-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/convertfly-io/sandbox/convertfly-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/convertfly-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/lifecycle/convertfly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convertfly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/errors/convertfly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convertfly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/convertfly-io/conformance/convertfly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convertfly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/convertfly-io/llms/convertfly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convertfly-io-llms.txt
- group: other
  href: https://artifacts.apis.io/convertfly-io/hosts/convertfly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/convertfly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/convertfly-io/vendors/convertfly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/convertfly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/convertfly-io/packages/convertfly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/convertfly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/convertfly-io/packages/convertfly-io-packages.yml
  title: ''
  type: Packages
  url: packages/convertfly-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://convertfly.io/status
- group: auth
  title: ''
  type: Security
  url: https://convertfly.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://convertfly.io/dashboard/sandbox
- group: auth
  href: https://artifacts.apis.io/convertfly-io/authentication/convertfly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convertfly-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/convertfly-io/security/convertfly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convertfly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convertfly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://convertfly.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://convertfly.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://convertfly.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://convertfly.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convertfly.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convertfly.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://convertfly.io/sign-up?callbackUrl=%2Fdashboard%2Fsandbox
- group: operate
  title: ''
  type: Support
  url: https://convertfly.io/contact
- group: company
  title: ''
  type: About
  url: https://convertfly.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DizzusGmbH
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/DizzusGmbH/convertfly-js
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/DizzusGmbH/convertfly-python
- group: other
  title: ''
  type: Subprocessors
  url: https://convertfly.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://convertfly.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://convertfly.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://convertfly.io/security
created: '2026-12-24'
description: ConvertFly (convertfly.io) is an online file converter operated by Dizzus GmbH of Zug, Switzerland, converting documents, images, fonts, subtitles, video, audio, spreadsheets, presentations, ebooks and archives, plus PDF compression, merge, split, rotate, watermarking, OCR, transcription and website capture. Its REST API v1 runs conversion jobs built from chained import, process and export tasks, with sandbox test keys, scoped API keys, HMAC-signed webhooks, official JavaScript and Python SDKs, an n8n community node and a remote MCP server listed in the official MCP registry. Files are processed on Dizzus-operated servers in Switzerland and deleted within 24 hours.
image: https://convertfly.io/opengraph-image?v=20261218-2
json_schemas:
- name: ApiKey
  property_count: 13
  slug: convertfly-io-api-key
- name: CreateJobRequest
  property_count: 3
  slug: convertfly-io-create-job-request
- name: Job
  property_count: 9
  slug: convertfly-io-job
- name: OperationInfo
  property_count: 5
  slug: convertfly-io-operation-info
- name: Task
  property_count: 18
  slug: convertfly-io-task
- name: Webhook
  property_count: 8
  slug: convertfly-io-webhook
jsonld:
- class_count: 35
  name: Convertfly Io Context
  property_count: 94
  slug: convertfly-io-context
layout: provider
mcp_servers:
- description: Convert, compress, merge and OCR documents, images, audio and video, and capture web pages.
  name: ConvertFly MCP Server
  slug: convertfly-mcp-server
modified: '2026-12-24'
name: ConvertFly
nav: Providers
network: true
overview: 'ConvertFly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including API keys API, Jobs API, Operations API, and 3 more. Tagged areas include Company, File Conversion, Documents, Image, and Video.


  The ConvertFly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ConvertFly''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: ConvertFly Plans Pricing
  plan_count: 7
  slug: convertfly-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: ConvertFly Rate Limits
  slug: convertfly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ConvertFly API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 8
  slug: convertfly-io-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 84.0
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ConvertFly Authentication
  slug: convertfly-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ConvertFly Domain Security
  slug: convertfly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: convert-file
  slug: convertfly-io-convert-file
  url: https://artifacts.apis.io/convertfly-io/skills/convertfly-io-convert-file.md
- name: manage-api-keys
  slug: convertfly-io-manage-api-keys
  url: https://artifacts.apis.io/convertfly-io/skills/convertfly-io-manage-api-keys.md
- name: manage-webhooks
  slug: convertfly-io-manage-webhooks
  url: https://artifacts.apis.io/convertfly-io/skills/convertfly-io-manage-webhooks.md
- name: upload-local-file
  slug: convertfly-io-upload-local-file
  url: https://artifacts.apis.io/convertfly-io/skills/convertfly-io-upload-local-file.md
slug: convertfly-io
tags:
- Company
- File Conversion
- Documents
- Image
- Video
- Audio
- PDF
- OCR
- Webhook
- MCP
- Switzerland
website: https://convertfly.io/
---
