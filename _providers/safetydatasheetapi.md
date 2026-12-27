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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: true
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
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: SafetyDataSheetAPI Agentic Access
  operation_count: 6
  slug: safetydatasheetapi-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.safetydatasheetapi.com
  baseurl_source: declared
  description: The dedicated extraction API on api.safetydatasheetapi.com. POST a Safety Data Sheet PDF to /v1/extract and receive its fields as JSON following a customer-agreed JSON Schema (GET /v1/schema), with op
  name: SafetyDataSheetAPI v1 API
  slug: safetydatasheetapi-v1-api
- baseURL: https://safetydatasheetapi.com
  baseurl_source: declared
  description: Prepaid balance and usage for per-customer API keys.
  name: SafetyDataSheetAPI Account API
  slug: safetydatasheetapi-account-api
- baseURL: https://safetydatasheetapi.com
  baseurl_source: declared
  description: Asynchronous multi-document extraction jobs with optional signed webhooks.
  name: SafetyDataSheetAPI Bulk API
  slug: safetydatasheetapi-bulk-api
- baseURL: https://safetydatasheetapi.com
  baseurl_source: declared
  description: Synchronous single-document SDS extraction.
  name: SafetyDataSheetAPI Extraction API
  slug: safetydatasheetapi-extraction-api
- baseURL: https://safetydatasheetapi.com
  baseurl_source: declared
  description: Public website endpoints used by the sample uploader and contact form. Not for production extraction.
  name: SafetyDataSheetAPI Website API
  slug: safetydatasheetapi-website-api
artifact_total: 20
asyncapis:
- description: ''
  name: Safetydatasheetapi Webhooks
  slug: safetydatasheetapi-webhooks
common:
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/lifecycle/safetydatasheetapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/safetydatasheetapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/errors/safetydatasheetapi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/safetydatasheetapi-error-codes.yml
- group: build
  href: https://artifacts.apis.io/safetydatasheetapi/integrations/safetydatasheetapi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/safetydatasheetapi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/safetydatasheetapi/capabilities/safetydatasheetapi-capability-edges.yml
  title: Safety Data Sheet (SDS/MSDS) Extraction API Business Capability Map
  type: CapabilityMap
  url: capabilities/safetydatasheetapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/safetydatasheetapi/mcp/safetydatasheetapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/safetydatasheetapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/safetydatasheetapi/agentic-access/safetydatasheetapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safetydatasheetapi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/rules/safetydatasheetapi-rules.yml
  title: ''
  type: Spectral
  url: rules/safetydatasheetapi-rules.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/json-ld/safetydatasheetapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/safetydatasheetapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/vocabulary/safetydatasheetapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/safetydatasheetapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/safetydatasheetapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/asyncapi/safetydatasheetapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/safetydatasheetapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/data-model/safetydatasheetapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safetydatasheetapi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/safetydatasheetapi/changelog/safetydatasheetapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/safetydatasheetapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/conventions/safetydatasheetapi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/safetydatasheetapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/safetydatasheetapi/authentication/safetydatasheetapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safetydatasheetapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/errors/safetydatasheetapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safetydatasheetapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/conformance/safetydatasheetapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safetydatasheetapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safetydatasheetapi/llms/safetydatasheetapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safetydatasheetapi-llms.txt
- group: other
  href: https://artifacts.apis.io/safetydatasheetapi/hosts/safetydatasheetapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safetydatasheetapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/safetydatasheetapi/vendors/safetydatasheetapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/safetydatasheetapi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safetydatasheetapi.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.safetydatasheetapi.com/
- group: auth
  title: ''
  type: Security
  url: https://safetydatasheetapi.com/security/
- group: build
  title: ''
  type: SDKs
  url: https://safetydatasheetapi.com/sdks/
- group: operate
  title: ''
  type: Roadmap
  url: https://safetydatasheetapi.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safetydatasheetapi.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/safetydatasheetapi
- group: docs
  title: ''
  type: Documentation
  url: https://api.safetydatasheetapi.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://safetydatasheetapi.com/changelog/
- group: auth
  href: https://artifacts.apis.io/safetydatasheetapi/security/safetydatasheetapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safetydatasheetapi-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/safetydatasheetapi/mcp/safetydatasheetapi-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/safetydatasheetapi-hosted-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://safetydatasheetapi.com/blog/
- group: auth
  href: https://artifacts.apis.io/safetydatasheetapi/security/safetydatasheetapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safetydatasheetapi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/safetydatasheetapi/plans/safetydatasheetapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safetydatasheetapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/safetydatasheetapi/rate-limits/safetydatasheetapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/safetydatasheetapi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/safetydatasheetapi/conventions/safetydatasheetapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/safetydatasheetapi-conventions.yml
- group: company
  title: ''
  type: Website
  url: https://safetydatasheetapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://safetydatasheetapi.com/api-docs/
- group: start
  title: ''
  type: SignUp
  url: https://safetydatasheetapi.com/dashboard/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://safetydatasheetapi.com/.well-known/agent-skills/index.json
created: '2026-09-16'
description: A REST API by SafetyDataSheetAPI (a product of DscvryAI) that converts Safety Data Sheet PDFs into normalized 16-section structured records (product identity, GHS/H&P statements, composition, exposure controls/PPE, tox/eco data, disposal, transport, regulatory, revision metadata) output as JSON, XML, and CSV with confidence scores and warnings. Supports OCR for scanned PDFs, multilingual input, custom schema mapping, and bulk/webhook async flows.
json_schemas:
- name: BulkJobAccepted
  property_count: 5
  slug: safetydatasheetapi-bulk-job-accepted
- name: BulkJobStatus
  property_count: 10
  slug: safetydatasheetapi-bulk-job-status
- name: ExtractionResponse
  property_count: 12
  slug: safetydatasheetapi-extraction-response
jsonld:
- class_count: 6
  name: Safetydatasheetapi Context
  property_count: 27
  slug: safetydatasheetapi-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 3 tools listed. A candidate, not confirmed as published by the provider.
  name: SafetyDataSheetAPI MCP Server
  slug: safetydatasheetapi-mcp-yml
modified: '2026-12-03'
name: SafetyDataSheetAPI
nav: Providers
network: true
overview: 'SafetyDataSheetAPI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including v1 API, Account API, Bulk API, and 2 more. Tagged areas include Safety Data Sheets, msds, Ghs Classification, Chemical Compliance, and EHS.


  The SafetyDataSheetAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SafetyDataSheetAPI''s developer surface includes changelog, authentication, documentation, engineering blog, API reference, signup flow, and 34 more developer resources.'
plans:
- name: SafetyDataSheetAPI Plans Pricing
  plan_count: 4
  slug: safetydatasheetapi-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: SafetyDataSheetAPI Rate Limits
  slug: safetydatasheetapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: SafetyDataSheetAPI API Rules
  rule_count: 71
  severity_counts:
    error: 60
    hint: 0
    info: 10
    warn: 1
  slug: safetydatasheetapi-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.83
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 77.7
    developer_ergonomics: 43.5
    discoverability: 71.7
    operational_transparency: 54.8
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 71.4
      derived: 0
      marker_coverage: 71.4
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/safetydatasheetapi/safetydatasheetapi-2026-10-11T125502.png
security:
- kind: authentication
  name: SafetyDataSheetAPI Authentication
  slug: safetydatasheetapi-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SafetyDataSheetAPI Domain Security
  slug: safetydatasheetapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SafetyDataSheetAPI Vulnerability Disclosure
  slug: safetydatasheetapi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: safetydatasheetapi-bulk-extraction
  slug: safetydatasheetapi-bulk-extraction
  url: https://artifacts.apis.io/safetydatasheetapi/skills/safetydatasheetapi-bulk-extraction.md
- name: extract-sds
  slug: safetydatasheetapi-extract_sds
  url: https://artifacts.apis.io/safetydatasheetapi/skills/safetydatasheetapi-extract_sds.md
slug: safetydatasheetapi
tags:
- Safety Data Sheets
- msds
- Ghs Classification
- Chemical Compliance
- EHS
- Regulatory Compliance
- Document Extraction
- OCR
- Pdf to Json
- Data Normalization
- ERP Integration
- PLM
- Supply Chain
- Chemicals
website: https://safetydatasheetapi.com
---
