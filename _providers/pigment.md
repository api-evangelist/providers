---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Pigment Agentic Access
  operation_count: 19
  slug: pigment-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 1
apis:
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The BlocksApi API from Pigment — 1 operation(s) for blocksapi.
  name: Pigment BlocksApi API
  phrasing_intents:
  - id: getApiV1Blocks
    intent: List external blocks
    question: What external blocks are available for my application?
  phrasing_ops: 1
  slug: pigment-blocksapi-api
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The Export API from Pigment — 4 operation(s) for export.
  name: Pigment Export API
  phrasing_intents:
  - id: getApiExportViewByViewId
    intent: Export a saved view as CSV
    question: How do I download the data of a saved view as a CSV file?
  - id: postApiExportListByListId
    intent: Export a list as CSV
    question: How do I export a list of records to a CSV file?
  - id: postApiExportMetricByMetricId
    intent: Export a metric as CSV
    question: How do I export a metric's data to a CSV file?
  - id: postApiExportTableByTableId
    intent: Export a table as CSV
    question: How do I export a table's data to a CSV file?
  phrasing_ops: 4
  slug: pigment-export-api
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The ExportV1 API from Pigment — 4 operation(s) for exportv1.
  name: Pigment ExportV1 API
  phrasing_intents:
  - id: getApiV1ExportViewByViewId
    intent: Export a saved view as CSV
    question: How do I download the data of a saved view as a CSV file?
  - id: postApiV1ExportListByListId
    intent: Export a list as CSV
    question: How do I export a list's data to a CSV file?
  - id: postApiV1ExportMetricByMetricId
    intent: Export a metric as CSV
    question: How do I export a metric's data to a CSV file?
  - id: postApiV1ExportTableByTableId
    intent: Export a table as CSV
    question: How do I export a table's data to a CSV file?
  phrasing_ops: 4
  slug: pigment-exportv1-api
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The ImportConfigurationApi API from Pigment — 1 operation(s) for importconfigurationapi.
  name: Pigment ImportConfigurationApi API
  phrasing_intents:
  - id: getApiV1ImportConfigurations
    intent: Get import configurations for a block
    question: What import configurations are set up for a block?
  phrasing_ops: 1
  slug: pigment-importconfigurationapi-api
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The ImportV1 API from Pigment — 4 operation(s) for importv1.
  name: Pigment ImportV1 API
  phrasing_intents:
  - id: getApiV1ImportByImportIdStatus
    intent: Check a data import's status
    question: Has my CSV import finished?
  - id: postApiV1ImportPushCsv
    intent: Import a CSV file
    question: How do I load a CSV into Pigment?
  - id: postApiV1ImportPushLooker
    intent: Import a Look
    question: Can I import a Look from Looker?
  - id: postApiV1ImportTrigger
    intent: Trigger an automated import
    question: How do I kick off an integration-based import?
  phrasing_ops: 4
  slug: pigment-importv1-api
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The ViewApi API from Pigment — 1 operation(s) for viewapi.
  name: Pigment ViewApi API
  phrasing_intents:
  - id: getApiV1Views
    intent: Get view metadata for a block
    question: What views are defined on a block?
  phrasing_ops: 1
  slug: pigment-viewapi-api
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The Application API API from Pigment — 1 operation(s) for application api.
  name: Pigment Application API
  phrasing_intents:
  - id: getApiV1Applications
    intent: List external applications
    question: Which external applications are registered?
  phrasing_ops: 1
  slug: pigment-application-api-api
- baseURL: https://pigment.app/api
  baseurl_source: declared
  description: The Import API API from Pigment — 3 operation(s) for import api.
  name: Pigment Import API
  phrasing_intents:
  - id: getApiImportByImportIdStatus
    intent: Check a CSV import's status
    question: Has my CSV import finished?
  - id: postApiImportPushCsv
    intent: Import a CSV file
    question: How do I import a CSV file into Pigment?
  - id: postApiImportPushLooker
    intent: Import a Look
    question: How do I import a Look into Pigment?
  phrasing_ops: 3
  slug: pigment-import-api-api
artifact_total: 34
collections:
- collection_type: open
  name: Pigment External ApplicationApi API
  slug: open-pigment-applicationapi-api
- collection_type: open
  name: Pigment External ApplicationApi BlocksApi API
  slug: open-pigment-blocksapi-api
- collection_type: open
  name: Pigment External ApplicationApi Export API
  slug: open-pigment-export-api
- collection_type: open
  name: Pigment External ApplicationApi ExportV1 API
  slug: open-pigment-exportv1-api
- collection_type: open
  name: Pigment External ApplicationApi ImportApi API
  slug: open-pigment-importapi-api
- collection_type: open
  name: Pigment External ApplicationApi ImportConfigurationApi API
  slug: open-pigment-importconfigurationapi-api
- collection_type: open
  name: Pigment External ApplicationApi ImportV1 API
  slug: open-pigment-importv1-api
- collection_type: open
  name: Pigment External ApplicationApi ViewApi API
  slug: open-pigment-viewapi-api
common:
- group: other
  href: https://artifacts.apis.io/pigment/overlays/pigment-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pigment-external-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kb.pigment.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kb.pigment.com/docs/api-management
- group: docs
  title: ''
  type: APIReference
  url: https://pigment.app/api/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://kb.pigment.com/docs/export-data-with-apis
- group: operate
  title: ''
  type: Support
  url: https://support.pigment.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.pigment.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gopigment
- group: start
  title: ''
  type: Login
  url: https://pigment.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pigment.com/msa/online-master-services-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pigment.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pigment/authentication/pigment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pigment-authentication.yml
- group: operate
  href: https://artifacts.apis.io/pigment/rate-limits/pigment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pigment-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pigment/errors/pigment-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pigment-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pigment/conventions/pigment-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pigment-conventions.yml
- group: design
  href: https://artifacts.apis.io/pigment/lifecycle/pigment-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pigment-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pigment/data-model/pigment-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pigment-data-model.yml
- group: design
  href: https://artifacts.apis.io/pigment/conformance/pigment-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pigment-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pigment.com/security
- group: agent
  href: https://artifacts.apis.io/pigment/mcp/pigment-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pigment-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pigment/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pigment/llms/pigment-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pigment-llms.txt
- group: agent
  href: https://artifacts.apis.io/pigment/well-known/pigment-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pigment-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pigment/well-known/pigment-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pigment-security.txt
- group: agent
  href: https://artifacts.apis.io/pigment/agentic-access/pigment-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pigment-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pigment/security/pigment-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pigment-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pigment/security/pigment-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pigment-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pigment.com/vdp
- group: auth
  href: https://artifacts.apis.io/pigment/security/pigment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pigment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pigment.com/
- group: commercial
  href: https://artifacts.apis.io/pigment/terms/pigment-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pigment-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pigment/privacy/pigment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pigment-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pigment/compliance/pigment-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pigment-compliance.yml
- group: other
  href: https://artifacts.apis.io/pigment/eligibility/pigment-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pigment-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pigment/ai-preferences/pigment-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pigment-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pigment/data-license/pigment-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pigment-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gopigment/ai-plugins
created: '2026-07-17'
description: Pigment is an enterprise business planning platform (FP&A, workforce, sales, and supply-chain planning, and financial consolidation) that exposes a public REST API. The Pigment External API (OpenAPI 3.0.4, v1-external) covers CSV and Looker imports, CSV exports of Metric/List/Table Views, application/block/view metadata, import triggering and status, plus a SCIM 2.0 user-management API and an Enterprise Audit Logs API. Pigment also operates an official remote Model Context Protocol (MCP) server for AI clients and publishes domain-knowledge Agent Skills. Authentication is via Bearer API keys (typed Import/Export/Metadata/SCIM/Audit) with IP allow lists.
image: https://raw.githubusercontent.com/gopigment/ai-plugins/main/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at pigment.app over HTTP.
  name: Pigment MCP Server
  slug: pigment
modified: '2026-07-20'
name: Pigment
nav: Providers
network: true
overview: 'Pigment publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including BlocksApi API, Export API, ExportV1 API, and 5 more. Tagged areas include Company, Enterprise Software, Business Planning, Financial Planning, and FP&A.


  The Pigment catalog on APIs.io includes 1 Spectral governance ruleset.


  Pigment''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 31 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 1
  name: Pigment Rate Limits
  slug: pigment-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Pigment API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: pigment-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.37
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 47.7
    developer_ergonomics: 65.1
    discoverability: 68.3
    operational_transparency: 33.3
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pigment/pigment-2026-08-17T081227.png
security:
- kind: authentication
  name: Pigment Authentication
  slug: pigment-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pigment Domain Security
  slug: pigment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pigment Vulnerability Disclosure
  slug: pigment-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pigment Trust Center
  slug: pigment-trust-center
  summary_line: SOC 2, GDPR
skill_count: 10
skills:
- name: analyzing-pigment-data
  slug: pigment-analyzing-pigment-data
  url: https://artifacts.apis.io/pigment/skills/pigment-analyzing-pigment-data.md
- name: designing-boards
  slug: pigment-designing-boards
  url: https://artifacts.apis.io/pigment/skills/pigment-designing-boards.md
- name: designing-views
  slug: pigment-designing-views
  url: https://artifacts.apis.io/pigment/skills/pigment-designing-views.md
- name: formatting-and-highlighting
  slug: pigment-formatting-and-highlighting
  url: https://artifacts.apis.io/pigment/skills/pigment-formatting-and-highlighting.md
- name: integrating-external-data
  slug: pigment-integrating-external-data
  url: https://artifacts.apis.io/pigment/skills/pigment-integrating-external-data.md
- name: modeling-pigment-applications
  slug: pigment-modeling-pigment-applications
  url: https://artifacts.apis.io/pigment/skills/pigment-modeling-pigment-applications.md
- name: optimizing-pigment-performance
  slug: pigment-optimizing-pigment-performance
  url: https://artifacts.apis.io/pigment/skills/pigment-optimizing-pigment-performance.md
- name: planning-cycles-pigment-applications
  slug: pigment-planning-cycles-pigment-applications
  url: https://artifacts.apis.io/pigment/skills/pigment-planning-cycles-pigment-applications.md
- name: securing-pigment-applications
  slug: pigment-securing-pigment-applications
  url: https://artifacts.apis.io/pigment/skills/pigment-securing-pigment-applications.md
- name: solving-specific-use-cases
  slug: pigment-solving-specific-use-cases
  url: https://artifacts.apis.io/pigment/skills/pigment-solving-specific-use-cases.md
slug: pigment
tags:
- Company
- Enterprise Software
- Business Planning
- Financial Planning
- FP&A
- Analytics
- EPM
- Data Integration
- MCP
- SCIM
- Data Platform
- Visualization
- Collaboration
website: https://www.pigment.com/
---
