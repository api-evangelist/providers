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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://{YOUR_APP_ID}.collab.tiptap.cloud
  baseurl_source: declared
  description: 'Management API of the Tiptap Document Server (Tiptap Collaboration): create, read, update, delete, duplicate, import, export, version, lock and encrypt collaborative documents, manage comment threads,'
  name: Tiptap Documents REST API
  slug: tiptap-documents-api
- description: Converts documents between Tiptap JSON and DOCX, DOC, ODT, EPUB, PDF and Markdown through import and export endpoints of the Conversion REST API v2 on Tiptap Cloud.
  name: Tiptap Conversion REST API
  slug: tiptap-conversion-api
- baseURL: https://api.tiptap.dev
  baseurl_source: declared
  description: Server-side AI Toolkit endpoints on Tiptap Cloud that give AI agents tool definitions for reading and editing Tiptap documents, and execute or stream those tool calls against a document.
  name: Tiptap Server AI Toolkit REST API
  slug: tiptap-ai-toolkit-api
- baseURL: https://{YOUR_APP_ID}.collab.tiptap.cloud
  baseurl_source: declared
  description: 'Document Server management operations described in the Tiptap 2.x (legacy) collaboration documentation that are not on the current REST API page: semantic search, statistics, settings, health and coll'
  name: Tiptap Collaboration API (2.x documentation)
  slug: v2-api
artifact_total: 32
asyncapis:
- description: ''
  name: Tiptap Webhooks
  slug: tiptap-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/tiptap/rate-limits/tiptap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiptap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiptap/plans/tiptap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiptap-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tiptap/rules/tiptap-rules.yml
  title: ''
  type: Spectral
  url: rules/tiptap-rules.yml
- group: design
  href: https://artifacts.apis.io/tiptap/json-ld/tiptap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiptap-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiptap/vocabulary/tiptap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiptap-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tiptap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tiptap/asyncapi/tiptap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tiptap-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tiptap/data-model/tiptap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiptap-data-model.yml
- group: design
  href: https://artifacts.apis.io/tiptap/components/tiptap-components.yml
  title: ''
  type: Components
  url: components/tiptap-components.yml
- group: build
  href: https://artifacts.apis.io/tiptap/cli/tiptap-cli.yml
  title: ''
  type: CLI
  url: cli/tiptap-cli.yml
- group: operate
  href: https://artifacts.apis.io/tiptap/changelog/tiptap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tiptap-changelog.yml
- group: design
  href: https://artifacts.apis.io/tiptap/conventions/tiptap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiptap-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tiptap.dev/
- group: auth
  title: ''
  type: Security
  url: https://github.com/ueberdosis/tiptap/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/tiptap/authentication/tiptap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiptap-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://tiptap.dev/docs/ai/ai-toolkit/api-reference/rest-api
- group: design
  href: https://artifacts.apis.io/tiptap/lifecycle/tiptap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiptap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tiptap/errors/tiptap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiptap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tiptap/conformance/tiptap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiptap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tiptap/llms/tiptap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiptap-llms.txt
- group: auth
  href: https://artifacts.apis.io/tiptap/well-known/tiptap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tiptap-security.txt
- group: agent
  href: https://artifacts.apis.io/tiptap/well-known/tiptap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiptap-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiptap/hosts/tiptap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiptap-hosts.yml
- group: build
  href: https://artifacts.apis.io/tiptap/integrations/tiptap-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tiptap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tiptap/vendors/tiptap-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tiptap-vendors.yml
- group: build
  href: https://artifacts.apis.io/tiptap/packages/tiptap-packages.yml
  title: ''
  type: SDKs
  url: packages/tiptap-packages.yml
- group: build
  href: https://artifacts.apis.io/tiptap/packages/tiptap-packages.yml
  title: ''
  type: Packages
  url: packages/tiptap-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiptap.dev/
- group: auth
  href: https://artifacts.apis.io/tiptap/security/tiptap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tiptap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tiptap/security/tiptap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tiptap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tiptap/security/tiptap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiptap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiptap.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://tiptap.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tiptap.dev/docs/collaboration/documents/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://tiptap.dev/docs/getting-started/editor
- group: company
  title: ''
  type: Blog
  url: https://tiptap.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ueberdosis
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ueberdosis/tiptap
- group: operate
  title: ''
  type: Roadmap
  url: https://tiptap.dev/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://tiptap.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.tiptap.dev/register
- group: start
  title: ''
  type: Login
  url: https://cloud.tiptap.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiptap.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiptap.dev/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://tiptap.dev/blog/release-notes
- group: operate
  title: ''
  type: ChangeLog
  url: https://tiptap.dev/docs/resources/changelog
- group: operate
  title: ''
  type: Support
  url: https://tiptap.dev/discord
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiptapdev/
- group: other
  title: ''
  type: X
  url: https://x.com/tiptap_editor
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@tiptap-editor
- group: other
  title: ''
  type: DataResidency
  url: https://tiptap.dev/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://tiptap.dev/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tiptap.dev/privacy-policy
created: '2026-12-24'
description: Tiptap is a Berlin-based company (backed by Y Combinator) behind the MIT-licensed headless rich-text editor framework of the same name, plus Tiptap Cloud services for real-time collaboration, document storage (Documents REST API and webhooks), threaded comments, DOCX/PDF/ODT/EPUB/Markdown conversion, and an AI Toolkit that lets server-side AI agents read, edit and stream changes into documents. Cloud services authenticate with signed JWTs, and on-premises deployment is available on enterprise plans.
image: https://tiptap.dev/favicon.ico
json_schemas:
- name: GetApiDocumentsIdentifierResponse
  property_count: 2
  slug: tiptap-get-api-documents-identifier-response
- name: GetApiDocumentsIdentifierStatisticsResponse
  property_count: 2
  slug: tiptap-get-api-documents-identifier-statistics-response
- name: GetGetcollabtokenResponse
  property_count: 1
  slug: tiptap-get-getcollabtoken-response
- name: GetHealthResponse
  property_count: 2
  slug: tiptap-get-health-response
- name: PatchApiDocumentsIdentifierVersionsVersionidRequest
  property_count: 2
  slug: tiptap-patch-api-documents-identifier-versions-versionid-request
- name: PatchApiDocumentsIdentifierVersionsVersionidResponse
  property_count: 1
  slug: tiptap-patch-api-documents-identifier-versions-versionid-response
- name: PostApiDocumentsIdentifierVersionsRequest
  property_count: 2
  slug: tiptap-post-api-documents-identifier-versions-request
- name: PostApiDocumentsIdentifierVersionsVersionidReverttoResponse
  property_count: 1
  slug: tiptap-post-api-documents-identifier-versions-versionid-revertto-response
- name: PostApiSearchRequest
  property_count: 1
  slug: tiptap-post-api-search-request
- name: PostV4AiToolkitExecuteToolRequest
  property_count: 11
  slug: tiptap-post-v4-ai-toolkit-execute-tool-request
- name: PostV4AiToolkitExecuteToolResponse
  property_count: 6
  slug: tiptap-post-v4-ai-toolkit-execute-tool-response
- name: PostV4AiToolkitFetchToolsRequest
  property_count: 6
  slug: tiptap-post-v4-ai-toolkit-fetch-tools-request
- name: PostV4AiToolkitFetchToolsResponse
  property_count: 2
  slug: tiptap-post-v4-ai-toolkit-fetch-tools-response
- name: PostV4AiToolkitStreamToolRequest
  property_count: 12
  slug: tiptap-post-v4-ai-toolkit-stream-tool-request
- name: PostV4AiToolkitStreamToolResponse
  property_count: 5
  slug: tiptap-post-v4-ai-toolkit-stream-tool-response
- name: PutApiAdminBatchImportRequest
  property_count: 1
  slug: tiptap-put-api-admin-batch-import-request
jsonld:
- class_count: 29
  name: Tiptap Context
  property_count: 35
  slug: tiptap-context
layout: provider
modified: '2026-12-24'
name: Tiptap
nav: Providers
network: true
overview: 'Tiptap is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Documents REST API, Server AI Toolkit REST API, Collaboration API (2.x documentation), and 1 more. Tagged areas include Company, Rich Text Editor, Collaboration, Document Conversion, and Documents.


  The Tiptap catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tiptap''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 46 more developer resources.'
plans:
- name: Tiptap Plans Pricing
  plan_count: 6
  slug: tiptap-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Tiptap Rate Limits
  slug: tiptap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Tiptap API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 5
  slug: tiptap-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.9
      facet: regulatory
      mean: 15.1
      score: 47.8
      weight: 0.15
    base: 60.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.96
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 34.1
    developer_ergonomics: 64.5
    discoverability: 89.3
    operational_transparency: 81.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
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
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tiptap Authentication
  slug: tiptap-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tiptap Domain Security
  slug: tiptap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tiptap Vulnerability Disclosure
  slug: tiptap-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tiptap Trust Center
  slug: tiptap-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: tiptap-export-import-document
  slug: tiptap-export-import-document
  url: https://artifacts.apis.io/tiptap/skills/tiptap-export-import-document.md
- name: tiptap-fetch-and-execute-tool
  slug: tiptap-fetch-and-execute-tool
  url: https://artifacts.apis.io/tiptap/skills/tiptap-fetch-and-execute-tool.md
- name: tiptap-version-and-revert-document
  slug: tiptap-version-and-revert-document
  url: https://artifacts.apis.io/tiptap/skills/tiptap-version-and-revert-document.md
slug: tiptap
tags:
- Company
- Rich Text Editor
- Collaboration
- Document Conversion
- Documents
- Comments
- AI Agents
- Open Source
- Developer Tools
- Real-Time
website: https://tiptap.dev/
---
