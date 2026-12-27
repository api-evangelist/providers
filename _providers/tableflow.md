---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tableflow.com/v2
  baseurl_source: declared
  description: The TableFlow v2 REST API uploads documents (PDFs, spreadsheets, images) for AI extraction against templates, returns extracted fields and paginated table rows, downloads table data as CSV or the orig
  name: TableFlow API
  slug: tableflow-api
artifact_total: 20
asyncapis:
- description: ''
  name: Tableflow Webhooks
  slug: tableflow-webhooks
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://tableflow.com/pricing
- group: build
  href: https://artifacts.apis.io/tableflow/mcp/tableflow-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tableflow-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tableflow/mcp/tableflow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tableflow-mcp.yml
- group: design
  href: https://artifacts.apis.io/tableflow/rules/tableflow-rules.yml
  title: ''
  type: Spectral
  url: rules/tableflow-rules.yml
- group: design
  href: https://artifacts.apis.io/tableflow/json-ld/tableflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tableflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/tableflow/vocabulary/tableflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tableflow-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tableflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tableflow/asyncapi/tableflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tableflow-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tableflow/data-model/tableflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tableflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/tableflow/components/tableflow-components.yml
  title: ''
  type: Components
  url: components/tableflow-components.yml
- group: design
  href: https://artifacts.apis.io/tableflow/conventions/tableflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tableflow-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tableflow.com/security
- group: auth
  href: https://artifacts.apis.io/tableflow/security/tableflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tableflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tableflow/authentication/tableflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tableflow-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tableflow.com
- group: design
  href: https://artifacts.apis.io/tableflow/lifecycle/tableflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tableflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tableflow/errors/tableflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tableflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tableflow/conformance/tableflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tableflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tableflow/llms/tableflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tableflow-llms.txt
- group: other
  href: https://artifacts.apis.io/tableflow/a2a/tableflow-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tableflow-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tableflow/well-known/tableflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tableflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/tableflow/hosts/tableflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tableflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/tableflow/integrations/tableflow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tableflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tableflow/vendors/tableflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tableflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/tableflow/packages/tableflow-packages.yml
  title: ''
  type: SDKs
  url: packages/tableflow-packages.yml
- group: build
  href: https://artifacts.apis.io/tableflow/packages/tableflow-packages.yml
  title: ''
  type: Packages
  url: packages/tableflow-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://tableflow.com/security
- group: auth
  href: https://artifacts.apis.io/tableflow/security/tableflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tableflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tableflow/security/tableflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tableflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tableflow.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tableflow.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tableflow.com/api-reference/extractions/overview
- group: company
  title: ''
  type: Blog
  url: https://tableflow.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tableflowhq
- group: start
  title: ''
  type: Login
  url: https://v2.tableflow.com
- group: operate
  title: ''
  type: Support
  url: https://tableflow.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tableflow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tableflow.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tableflow.com/privacy
created: '2026-12-23'
description: TableFlow offers an AI‑powered platform that extracts data from any file format—including PDFs, scanned images, and complex multi‑tab Excel sheets—and automates subsequent workflow steps. The service validates and matches extracted information against business rules and ERP systems via API or webhook, enabling organizations in wholesale, retail, manufacturing, and financial services to streamline document processing and reduce manual effort.
image: https://tableflow.com/og-image.png
json_schemas:
- name: GetFlowRunResponse
  property_count: 1
  slug: tableflow-get-flow-run-response
- name: GetFlowRunsByFlowResponse
  property_count: 1
  slug: tableflow-get-flow-runs-by-flow-response
- name: GetFlowRunsResponse
  property_count: 1
  slug: tableflow-get-flow-runs-response
- name: GetFlowsResponse
  property_count: 1
  slug: tableflow-get-flows-response
- name: RunFlowResponse
  property_count: 1
  slug: tableflow-run-flow-response
- name: UploadFileForExtractionResponse
  property_count: 1
  slug: tableflow-upload-file-for-extraction-response
jsonld:
- class_count: 9
  name: Tableflow Context
  property_count: 2
  slug: tableflow-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.tableflow.com; 3 tools listed.
  name: TableFlow Docs MCP
  slug: tableflow-docs-mcp
modified: '2026-12-24'
name: TableFlow
nav: Providers
network: true
overview: 'TableFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Extraction, Automation, Wholesale, Manufacturing, and Financial Services.


  The TableFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TableFlow''s developer surface includes pricing, authentication, documentation, API reference, engineering blog, support, and 33 more developer resources.'
plans:
- name: TableFlow Plans Pricing
  plan_count: 0
  slug: tableflow-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: TableFlow Rate Limits
  slug: tableflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: TableFlow API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: tableflow-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    base: 41.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.13
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 32.2
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TableFlow Authentication
  slug: tableflow-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TableFlow Domain Security
  slug: tableflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TableFlow Vulnerability Disclosure
  slug: tableflow-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: TableFlow Trust Center
  slug: tableflow-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: tableflow-extract-document-data
  slug: tableflow-extract-document-data
  url: https://artifacts.apis.io/tableflow/skills/tableflow-extract-document-data.md
- name: tableflow
  slug: tableflow-provider-published-skill
  url: https://artifacts.apis.io/tableflow/skills/tableflow-provider-published-skill.md
- name: tableflow-run-flow
  slug: tableflow-run-flow
  url: https://artifacts.apis.io/tableflow/skills/tableflow-run-flow.md
slug: tableflow
tags:
- Document Extraction
- Automation
- Wholesale
- Manufacturing
- Financial Services
- Document Processing
- Data Extraction
- Webhook
website: https://tableflow.com
---
