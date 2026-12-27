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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.docmake.io/api/v1
  baseurl_source: declared
  description: REST API for rendering DOCX and PDF documents from stored templates and a JSON data payload, with template management (create, update, duplicate, validate, form schema, DOCX import and blank proposals
  name: DocMake API
  slug: docmake-api
- description: 'Official Model Context Protocol server for DocMake, hosted at app.docmake.io/mcp/v1 over streamable HTTP with OAuth 2.1 and PKCE (or a dm_ API key as a bearer token), and published as the open-source '
  name: DocMake MCP Server
  slug: docmake-mcp-server
artifact_total: 20
asyncapis:
- description: ''
  name: Docmake Io Webhooks
  slug: docmake-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/docmake-io/rate-limits/docmake-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docmake-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docmake-io/plans/docmake-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docmake-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docmake-io/rules/docmake-io-rules.yml
  title: ''
  type: Spectral
  url: rules/docmake-io-rules.yml
- group: design
  href: https://artifacts.apis.io/docmake-io/json-ld/docmake-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docmake-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/docmake-io/vocabulary/docmake-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docmake-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docmake-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docmake-io/asyncapi/docmake-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/docmake-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/docmake-io/data-model/docmake-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docmake-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/docmake-io/conventions/docmake-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/docmake-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://app.docmake.io/privacy
- group: auth
  href: https://artifacts.apis.io/docmake-io/security/docmake-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docmake-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docmake-io/authentication/docmake-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docmake-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/docmake-io/scopes/docmake-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/docmake-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://app.docmake.io/up
- group: design
  href: https://artifacts.apis.io/docmake-io/lifecycle/docmake-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docmake-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docmake-io/errors/docmake-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docmake-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docmake-io/conformance/docmake-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docmake-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docmake-io/llms/docmake-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docmake-io-llms.txt
- group: build
  href: https://artifacts.apis.io/docmake-io/mcp/docmake-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/docmake-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/docmake-io/mcp/docmake-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docmake-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/docmake-io/well-known/docmake-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docmake-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/docmake-io/hosts/docmake-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docmake-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/docmake-io/integrations/docmake-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/docmake-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/docmake-io/vendors/docmake-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/docmake-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/docmake-io/packages/docmake-io-packages.yml
  title: ''
  type: SDKs
  url: packages/docmake-io-packages.yml
- group: build
  href: https://artifacts.apis.io/docmake-io/packages/docmake-io-packages.yml
  title: ''
  type: Packages
  url: packages/docmake-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://docmake.io/
- group: auth
  href: https://artifacts.apis.io/docmake-io/security/docmake-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docmake-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docmake.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docmake.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/57847135/2sBYAuTX2J
- group: start
  title: ''
  type: GettingStarted
  url: https://docmake.io/developers#quickstart
- group: company
  title: ''
  type: Blog
  url: https://docmake.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docmake.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.docmake.io/register
- group: start
  title: ''
  type: Login
  url: https://app.docmake.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.docmake.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.docmake.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/docmake/docmake/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docmake-io
- group: operate
  title: ''
  type: Support
  url: mailto:support@docmake.io
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docmake.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.docmake.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.docmake.io/mcp/v1
  - status: 200
    url: https://docmake.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'DocMake is a document generation platform: teams design DOCX and PDF templates in a visual Word-like editor, with blanks to fill, conditional (Only when) sections and repeating (One per item) blocks, then make finished documents in the app, through shareable fill-in form links, through a REST API that takes a template id plus JSON data and returns the DOCX or PDF file, or through an official MCP server (hosted with OAuth 2.1, or the open-source @docmake/mcp npm package) for AI assistants.'
image: https://docmake.io/og/home.png
json_schemas:
- name: GetApiV1TemplatesIdFormSchemaResponse
  property_count: 4
  slug: docmake-io-get-api-v1-templates-id-form-schema-response
- name: PatchApiV1TemplatesIdRequest
  property_count: 2
  slug: docmake-io-patch-api-v1-templates-id-request
- name: PostApiV1RenderRequest
  property_count: 3
  slug: docmake-io-post-api-v1-render-request
- name: PostApiV1TemplatesIdComputeAggregationsRequest
  property_count: 1
  slug: docmake-io-post-api-v1-templates-id-compute-aggregations-request
- name: PostApiV1TemplatesIdValidateResponse
  property_count: 2
  slug: docmake-io-post-api-v1-templates-id-validate-response
- name: PostApiV1TemplatesRequest
  property_count: 2
  slug: docmake-io-post-api-v1-templates-request
jsonld:
- class_count: 12
  name: Docmake Io Context
  property_count: 24
  slug: docmake-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.docmake.io requiring OAuth; 6 tools listed.
  name: DocMake MCP Server
  slug: io-docmake-mcp
modified: '2026-12-25'
name: DocMake
nav: Providers
network: true
overview: 'DocMake is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Generation, PDF, DOCX, and Templates.


  The DocMake catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DocMake''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: DocMake Plans Pricing
  plan_count: 3
  slug: docmake-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: DocMake Rate Limits
  slug: docmake-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: DocMake API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: docmake-io-rules
scopes:
- name: DocMake Scopes
  scope_count: 1
  slug: docmake-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    base: 53.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 64.3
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
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DocMake Authentication
  slug: docmake-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: DocMake Domain Security
  slug: docmake-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DocMake Vulnerability Disclosure
  slug: docmake-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: docmake-batch-render
  slug: docmake-io-batch-render
  url: https://artifacts.apis.io/docmake-io/skills/docmake-io-batch-render.md
- name: docmake-render-document
  slug: docmake-io-render-document
  url: https://artifacts.apis.io/docmake-io/skills/docmake-io-render-document.md
slug: docmake-io
tags:
- Company
- Document Generation
- PDF
- DOCX
- Templates
- MCP
- Documents
website: https://docmake.io/
---
