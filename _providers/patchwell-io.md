---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 3
  name: Patchwell Agentic Access
  operation_count: 32
  slug: patchwell-io-agentic-access
  summary_line: 32 operations · 16 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server exposing the Patchwell tools (transcribe_media, research_web, clean_data, jobs and batches) to MCP clients with a bearer key, plus an OAuth sign-in address for chat-a
  name: Patchwell MCP Server
  slug: patchwell-mcp-server
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Account API from Patchwell, for account.
  name: Patchwell Account API
  slug: patchwell-io-account-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Batches API from Patchwell, for batches.
  name: Patchwell Batches API
  slug: patchwell-io-batches-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Clean Data API from Patchwell, for clean data.
  name: Patchwell Clean Data API
  slug: patchwell-io-clean-data-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Clip API from Patchwell, for clip.
  name: Patchwell Clip API
  slug: patchwell-io-clip-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Credits API from Patchwell, for credits.
  name: Patchwell Credits API
  slug: patchwell-io-credits-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Export API from Patchwell, for export.
  name: Patchwell Export API
  slug: patchwell-io-export-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Jobs API from Patchwell, for jobs.
  name: Patchwell Jobs API
  slug: patchwell-io-jobs-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Me API from Patchwell, for me.
  name: Patchwell Me API
  slug: patchwell-io-me-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Presets API from Patchwell, for presets.
  name: Patchwell Presets API
  slug: patchwell-io-presets-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Quotes API from Patchwell, for quotes.
  name: Patchwell Quotes API
  slug: patchwell-io-quotes-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Rename API from Patchwell, for rename.
  name: Patchwell Rename API
  slug: patchwell-io-rename-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Research API from Patchwell, for research.
  name: Patchwell Research API
  slug: patchwell-io-research-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Run API from Patchwell, for run.
  name: Patchwell Run API
  slug: patchwell-io-run-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Status API from Patchwell, for status.
  name: Patchwell Status API
  slug: patchwell-io-status-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Tools API from Patchwell, for tools.
  name: Patchwell Tools API
  slug: patchwell-io-tools-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Transcribe API from Patchwell, for transcribe.
  name: Patchwell Transcribe API
  slug: patchwell-io-transcribe-api
- baseURL: https://patchwell.io
  baseurl_source: declared
  description: The Webhooks API from Patchwell, for webhooks.
  name: Patchwell Webhooks API
  slug: patchwell-io-webhooks-api
artifact_total: 38
asyncapis:
- description: ''
  name: Patchwell Io Webhooks
  slug: patchwell-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/patchwell-io/agentic-access/patchwell-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patchwell-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/patchwell-io/rate-limits/patchwell-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/patchwell-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/patchwell-io/plans/patchwell-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patchwell-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/rules/patchwell-io-rules.yml
  title: ''
  type: Spectral
  url: rules/patchwell-io-rules.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/json-ld/patchwell-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patchwell-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/patchwell-io/vocabulary/patchwell-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patchwell-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/patchwell-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/asyncapi/patchwell-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/patchwell-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/data-model/patchwell-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patchwell-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/patchwell-io/changelog/patchwell-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/patchwell-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/conventions/patchwell-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/patchwell-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/conventions/patchwell-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/patchwell-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://patchwell.io/terms
- group: auth
  href: https://artifacts.apis.io/patchwell-io/scopes/patchwell-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/patchwell-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://patchwell.io/changelog
- group: design
  href: https://artifacts.apis.io/patchwell-io/lifecycle/patchwell-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/patchwell-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/errors/patchwell-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/patchwell-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/patchwell-io/conformance/patchwell-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patchwell-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/patchwell-io/llms/patchwell-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patchwell-io-llms.txt
- group: build
  href: https://artifacts.apis.io/patchwell-io/mcp/patchwell-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/patchwell-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/patchwell-io/well-known/patchwell-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patchwell-io-security.txt
- group: agent
  href: https://artifacts.apis.io/patchwell-io/well-known/patchwell-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patchwell-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/patchwell-io/hosts/patchwell-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/patchwell-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/patchwell-io/integrations/patchwell-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/patchwell-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/patchwell-io/vendors/patchwell-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/patchwell-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/patchwell-io/packages/patchwell-io-packages.yml
  title: ''
  type: SDKs
  url: packages/patchwell-io-packages.yml
- group: build
  href: https://artifacts.apis.io/patchwell-io/packages/patchwell-io-packages.yml
  title: ''
  type: Packages
  url: packages/patchwell-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/patchwell-io/authentication/patchwell-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patchwell-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/patchwell-io/security/patchwell-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patchwell-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patchwell-io/security/patchwell-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patchwell-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patchwell.io/
- group: docs
  title: ''
  type: Documentation
  url: https://patchwell.io/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://patchwell.io/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://patchwell.io/docs
- group: operate
  title: ''
  type: Support
  url: https://patchwell.io/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aidan-mccollum
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/aidan-mccollum/patchwell
- group: commercial
  title: ''
  type: Pricing
  url: https://patchwell.io/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patchwell.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patchwell.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://patchwell.io/changelog
- group: start
  title: ''
  type: SignUp
  url: https://patchwell.io/#try
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://patchwell.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://patchwell.io/privacy
created: '2026-12-25'
description: 'Patchwell sells pay-per-call tools for developers and AI agents over an HTTP API and a remote MCP server: transcription of audio or video with speaker labels and word timings, web research that cites a source for every sentence, and cleaning of messy CSV, Excel or JSON files with duplicate merging. Calls are paid from prepaid credit or per call with x402 (USDC on Base); refusals, empty answers and failed downloads are free. Batches, async jobs, signed webhooks, presets and exports are part of the same API.'
image: https://patchwell.io/apple-touch-icon.png
json_schemas:
- name: BatchRequest
  property_count: 7
  slug: patchwell-io-batch-request
- name: CleanDataRequest
  property_count: 30
  slug: patchwell-io-clean-data-request
- name: ResearchRequest
  property_count: 9
  slug: patchwell-io-research-request
- name: ResearchResult
  property_count: 13
  slug: patchwell-io-research-result
- name: TranscribeRequest
  property_count: 8
  slug: patchwell-io-transcribe-request
- name: TranscribeResult
  property_count: 12
  slug: patchwell-io-transcribe-result
jsonld:
- class_count: 11
  name: Patchwell Io Context
  property_count: 92
  slug: patchwell-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at patchwell.io requiring an API key; 11 tools listed.
  name: Patchwell MCP Server
  slug: patchwell-mcp-server
modified: '2026-12-25'
name: Patchwell
nav: Providers
network: true
overview: 'Patchwell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Batches API, Clean Data API, and 15 more. Tagged areas include Company, Transcription, Speech-to-Text, Research, and Data Cleaning.


  The Patchwell catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Patchwell''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, support, pricing, and 37 more developer resources.'
plans:
- name: Patchwell Plans Pricing
  plan_count: 5
  slug: patchwell-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 14
  name: Patchwell Rate Limits
  slug: patchwell-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Patchwell API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: patchwell-io-rules
scopes:
- name: Patchwell Scopes
  scope_count: 2
  slug: patchwell-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.71
      facet: regulatory
      mean: 15.1
      score: 46.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.32
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Patchwell Authentication
  slug: patchwell-io-authentication
  summary_line: http/oauth2/x402 · 3 schemes
- kind: domain-security
  name: Patchwell Domain Security
  slug: patchwell-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Patchwell Vulnerability Disclosure
  slug: patchwell-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: patchwell-io-batch-run
  slug: patchwell-io-batch-run
  url: https://artifacts.apis.io/patchwell-io/skills/patchwell-io-batch-run.md
- name: patchwell-io-research-question
  slug: patchwell-io-research-question
  url: https://artifacts.apis.io/patchwell-io/skills/patchwell-io-research-question.md
- name: patchwell-io-transcribe-recording
  slug: patchwell-io-transcribe-recording
  url: https://artifacts.apis.io/patchwell-io/skills/patchwell-io-transcribe-recording.md
slug: patchwell-io
tags:
- Company
- Transcription
- Speech-to-Text
- Research
- Data Cleaning
- MCP
- AI Agents
- x402
- Pay-per-call
website: https://patchwell.io/
---
