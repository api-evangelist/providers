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
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Conversion Tools Agentic Access
  operation_count: 12
  slug: conversiontools-io-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- description: 'Document data extraction API from Conversion Tools: send a PDF or an image and receive structured JSON for the fields you define, poll or receive a webhook when the extraction completes, reuse extract'
  name: Parse API
  slug: parse-api
- description: Hosted remote MCP server that lets AI assistants convert files, find converters, build custom converters and extract document data. OAuth by default, with an API token Bearer header as the alternative
  name: Conversion Tools MCP Server
  slug: mcp-server
- baseURL: https://api.conversiontools.io/v1
  baseurl_source: declared
  description: API configuration and user info
  name: Conversion Tools Configuration API
  slug: conversiontools-io-configuration-api
- baseURL: https://api.conversiontools.io/v1
  baseurl_source: declared
  description: File upload, download, and management
  name: Conversion Tools Files API
  slug: conversiontools-io-files-api
- baseURL: https://api.conversiontools.io/v1
  baseurl_source: declared
  description: Conversion task creation and status
  name: Conversion Tools Tasks API
  slug: conversiontools-io-tasks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Conversiontools Io Webhooks
  slug: conversiontools-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/conversiontools-io/asyncapi/conversiontools-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/conversiontools-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/conversiontools-io/agentic-access/conversiontools-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conversiontools-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/conversiontools-io/rate-limits/conversiontools-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conversiontools-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conversiontools-io/plans/conversiontools-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conversiontools-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/conversiontools-io/rules/conversiontools-io-rules.yml
  title: ''
  type: Spectral
  url: rules/conversiontools-io-rules.yml
- group: design
  href: https://artifacts.apis.io/conversiontools-io/json-ld/conversiontools-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conversiontools-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/conversiontools-io/vocabulary/conversiontools-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conversiontools-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/conversiontools-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/conversiontools-io/data-model/conversiontools-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conversiontools-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/conversiontools-io/cli/conversiontools-io-cli.yml
  title: ''
  type: CLI
  url: cli/conversiontools-io-cli.yml
- group: design
  href: https://artifacts.apis.io/conversiontools-io/conventions/conversiontools-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conversiontools-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/conversiontools-io/sandbox/conversiontools-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/conversiontools-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://conversiontools.io/security
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/security/conversiontools-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/conversiontools-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/scopes/conversiontools-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/conversiontools-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conversiontools.io/
- group: design
  href: https://artifacts.apis.io/conversiontools-io/lifecycle/conversiontools-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conversiontools-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/conversiontools-io/errors/conversiontools-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conversiontools-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conversiontools-io/conformance/conversiontools-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conversiontools-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/conversiontools-io/llms/conversiontools-io-parse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conversiontools-io-parse-llms.txt
- group: agent
  href: https://artifacts.apis.io/conversiontools-io/llms/conversiontools-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conversiontools-io-llms.txt
- group: build
  href: https://artifacts.apis.io/conversiontools-io/mcp/conversiontools-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/conversiontools-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/conversiontools-io/mcp/conversiontools-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conversiontools-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/well-known/conversiontools-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conversiontools-io-security.txt
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/well-known/conversiontools-io-parse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conversiontools-io-parse-security.txt
- group: agent
  href: https://artifacts.apis.io/conversiontools-io/well-known/conversiontools-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conversiontools-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/conversiontools-io/hosts/conversiontools-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/conversiontools-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/conversiontools-io/integrations/conversiontools-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/conversiontools-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/conversiontools-io/vendors/conversiontools-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/conversiontools-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/conversiontools-io/packages/conversiontools-io-packages.yml
  title: ''
  type: SDKs
  url: packages/conversiontools-io-packages.yml
- group: build
  href: https://artifacts.apis.io/conversiontools-io/packages/conversiontools-io-packages.yml
  title: ''
  type: Packages
  url: packages/conversiontools-io-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://conversiontools.io/news
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/authentication/conversiontools-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conversiontools-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/security/conversiontools-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conversiontools-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/security/conversiontools-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conversiontools-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conversiontools-io/security/conversiontools-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conversiontools-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conversiontools.io/
- group: docs
  title: ''
  type: Documentation
  url: https://conversiontools.io/api-documentation
- group: docs
  title: ''
  type: Documentation
  url: https://parse.conversiontools.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://parse.conversiontools.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://conversiontools.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conversiontools
- group: start
  title: ''
  type: Login
  url: https://conversiontools.io/signin
- group: start
  title: ''
  type: SignUp
  url: https://conversiontools.io/signup?from=%2F
- group: commercial
  title: ''
  type: Pricing
  url: https://conversiontools.io/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://conversiontools.io/api-pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conversiontools.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conversiontools.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://conversiontools.io/contact
- group: operate
  title: ''
  type: IncidentNotification
  url: https://parse.conversiontools.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://conversiontools.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://conversiontools.io/privacy-policy
created: '2026-12-24'
description: Conversion Tools is a Germany-based file conversion platform whose REST API converts between XML, JSON, CSV, Excel, Parquet, PDF, Office, image, e-book, subtitle and OCR formats through an asynchronous upload, create-task, poll and download flow, with sandbox mode, webhook callbacks and AI-powered converters. It also runs Parse, a document data extraction API that returns structured JSON from PDFs and images, and Voice for text to speech, and exposes all of them to AI agents through a hosted OAuth-protected MCP server, the ctio CLI and official Node.js, Python and PHP libraries.
image: https://conversiontools.io/apple-touch-icon.png
json_schemas:
- name: Conversion
  property_count: 9
  slug: conversiontools-io-conversion
- name: FileInfo
  property_count: 4
  slug: conversiontools-io-file-info
- name: TaskCreateRequest
  property_count: 3
  slug: conversiontools-io-task-create-request
- name: TaskDetail
  property_count: 14
  slug: conversiontools-io-task-detail
- name: TaskStatus
  property_count: 4
  slug: conversiontools-io-task-status
jsonld:
- class_count: 7
  name: Conversiontools Io Context
  property_count: 32
  slug: conversiontools-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.conversiontools.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: Conversion Tools MCP Server
  slug: conversion-tools-mcp-server
modified: '2026-12-24'
name: Conversion Tools
nav: Providers
network: true
overview: 'Conversion Tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Configuration API, Files API, Tasks API, and 2 more. Tagged areas include Company, File Conversion, Document Processing, Data Extraction, and OCR.


  The Conversion Tools catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Conversion Tools'' developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, engineering blog, signup flow, and 45 more developer resources.'
plans:
- name: Conversion Tools Plans Pricing
  plan_count: 5
  slug: conversiontools-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Conversion Tools Rate Limits
  slug: conversiontools-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Conversion Tools API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 3
  slug: conversiontools-io-rules
scopes:
- name: Conversion Tools Scopes
  scope_count: 5
  slug: conversiontools-io-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 75.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 76.7
    discoverability: 86.7
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Conversion Tools Authentication
  slug: conversiontools-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Conversion Tools Domain Security
  slug: conversiontools-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Conversion Tools Vulnerability Disclosure
  slug: conversiontools-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Conversion Tools Trust Center
  slug: conversiontools-io-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: conversiontools-io-convert-file
  slug: conversiontools-io-convert-file
  url: https://artifacts.apis.io/conversiontools-io/skills/conversiontools-io-convert-file.md
- name: conversiontools-io-find-converter
  slug: conversiontools-io-find-converter
  url: https://artifacts.apis.io/conversiontools-io/skills/conversiontools-io-find-converter.md
- name: conversiontools-io-manage-retention
  slug: conversiontools-io-manage-retention
  url: https://artifacts.apis.io/conversiontools-io/skills/conversiontools-io-manage-retention.md
slug: conversiontools-io
tags:
- Company
- File Conversion
- Document Processing
- Data Extraction
- OCR
- PDF
- MCP
- Developer Tools
website: https://conversiontools.io/
---
