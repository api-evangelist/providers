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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: DocQuery Agentic Access
  operation_count: 15
  slug: docquery-io-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 2
apis:
- description: Absinthe-based GraphQL endpoint where every workspace table is a typed object and configured relations are nested fields. Requires a workspace API key; the public demo key is refused with 403 read_onl
  name: DocQuery GraphQL API
  slug: docquery-graphql-api
- description: Hosted remote MCP server (Streamable HTTP) scoped to one workspace, exposing read-only tools list_tables, list_relations, query_table and related_rows, a schema resource and prompts. Authenticates wit
  name: DocQuery MCP Server
  slug: docquery-mcp-server
- baseURL: https://docquery.io/api/v1
  baseurl_source: declared
  description: Example customers
  name: DocQuery Example Customers API
  slug: docquery-io-example-customers-api
- baseURL: https://docquery.io/api/v1
  baseurl_source: declared
  description: Example invoices
  name: DocQuery Example Invoices API
  slug: docquery-io-example-invoices-api
- baseURL: https://docquery.io/api/v1
  baseurl_source: declared
  description: API discovery
  name: DocQuery Schema API
  slug: docquery-io-schema-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/docquery-io/agentic-access/docquery-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docquery-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/docquery-io/plans/docquery-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docquery-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docquery-io/rules/docquery-io-rules.yml
  title: ''
  type: Spectral
  url: rules/docquery-io-rules.yml
- group: design
  href: https://artifacts.apis.io/docquery-io/json-ld/docquery-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docquery-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/docquery-io/vocabulary/docquery-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docquery-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docquery-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docquery-io/data-model/docquery-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docquery-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/docquery-io/conventions/docquery-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/docquery-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/docquery-io/sandbox/docquery-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/docquery-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/docquery-io/scopes/docquery-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/docquery-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/docquery-io/lifecycle/docquery-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docquery-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docquery-io/errors/docquery-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docquery-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docquery-io/conformance/docquery-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docquery-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docquery-io/llms/docquery-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docquery-io-llms.txt
- group: build
  href: https://artifacts.apis.io/docquery-io/mcp/docquery-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/docquery-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/docquery-io/mcp/docquery-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docquery-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/docquery-io/well-known/docquery-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docquery-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/docquery-io/hosts/docquery-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docquery-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/docquery-io/integrations/docquery-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/docquery-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/docquery-io/vendors/docquery-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/docquery-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/docquery-io/authentication/docquery-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docquery-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/docquery-io/security/docquery-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docquery-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docquery.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docquery.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docquery.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docquery.io/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://docquery.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://docquery.io/users/register
- group: start
  title: ''
  type: Login
  url: https://docquery.io/users/log_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docquery.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docquery.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://docquery.io/integrations
- group: company
  title: ''
  type: About
  url: https://docquery.io/about
- group: other
  title: ''
  type: Subprocessors
  url: https://docquery.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docquery.io/privacy
created: '2026-12-24'
description: DocQuery turns a living spreadsheet (Excel or Airtable) and the PDFs that sit beside it into one relational document-to-API layer. AI extracts tables from documents (PDF, Word, PowerPoint, scanned forms), users link them to spreadsheet rows with foreign keys, and DocQuery serves every workspace as a REST API with a generated OpenAPI 3.1 spec, a typed GraphQL endpoint, and a hosted read-only MCP server for AI agents. Excel (Microsoft 365) and Airtable sources keep a live two-way sync.
image: https://docquery.io/images/og.png
json_schemas:
- name: example_customers_Row
  property_count: 5
  slug: docquery-io-example-customers-row
- name: example_invoices_NewRow
  property_count: 6
  slug: docquery-io-example-invoices-new-row
- name: example_invoices_Row
  property_count: 5
  slug: docquery-io-example-invoices-row
- name: PageMeta
  property_count: 4
  slug: docquery-io-page-meta
- name: Relation
  property_count: 5
  slug: docquery-io-relation
- name: Table
  property_count: 7
  slug: docquery-io-table
jsonld:
- class_count: 13
  name: Docquery Io Context
  property_count: 33
  slug: docquery-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docquery.io over streamable HTTP requiring an API key; 4 tools listed.
  name: DocQuery MCP Server
  slug: docquery-mcp-server
modified: '2026-12-25'
name: DocQuery
nav: Providers
network: true
overview: 'DocQuery publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Example Customers API, Example Invoices API, Schema API, and 2 more. Tagged areas include Company, Document Extraction, Spreadsheets, PDF, and REST.


  The DocQuery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DocQuery''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 28 more developer resources.'
plans:
- name: DocQuery Plans Pricing
  plan_count: 4
  slug: docquery-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: DocQuery Rate Limits
  slug: docquery-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: DocQuery API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 2
  slug: docquery-io-rules
scopes:
- name: DocQuery Scopes
  scope_count: 1
  slug: docquery-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.4
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DocQuery Authentication
  slug: docquery-io-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: DocQuery Domain Security
  slug: docquery-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: query-linked-tables
  slug: docquery-io-query-linked-tables
  url: https://artifacts.apis.io/docquery-io/skills/docquery-io-query-linked-tables.md
slug: docquery-io
tags:
- Company
- Document Extraction
- Spreadsheets
- PDF
- REST
- GraphQL
- MCP
- Airtable
- Excel
- AI Agents
website: https://docquery.io/
---
