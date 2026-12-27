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
    event_surface_described: false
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
    pagination_ratio: false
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
  score: 39.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.apper.io
  baseurl_source: declared
  description: 'Programmatic access to Apper apps, their table and field metadata, and table records: list apps, list tables and fields, list, search and filter records, and create, update and delete records in bulk.'
  name: Apper REST API
  slug: apper-rest-api
- description: 'Remote Model Context Protocol server (Streamable HTTP, OAuth 2.0) that lets ChatGPT, Claude and other AI assistants create, edit, preview and deploy Apper apps, manage project files, database schema, '
  name: Apper MCP Connector
  slug: apper-mcp-connector
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/apper-io/plans/apper-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apper-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apper-io/rules/apper-io-rules.yml
  title: ''
  type: Spectral
  url: rules/apper-io-rules.yml
- group: design
  href: https://artifacts.apis.io/apper-io/json-ld/apper-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apper-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/apper-io/vocabulary/apper-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apper-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apper-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apper-io/data-model/apper-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apper-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/apper-io/conventions/apper-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apper-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.companyhub.com/
- group: auth
  href: https://artifacts.apis.io/apper-io/security/apper-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apper-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apper-io/authentication/apper-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apper-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apper-io/scopes/apper-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apper-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/apper-io/lifecycle/apper-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apper-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apper-io/errors/apper-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apper-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apper-io/conformance/apper-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apper-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/apper-io/mcp/apper-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/apper-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apper-io/mcp/apper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apper-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apper-io/well-known/apper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/apper-io/hosts/apper-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/apper-io/integrations/apper-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/apper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apper-io/vendors/apper-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/apper-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/apper-io/packages/apper-io-packages.yml
  title: ''
  type: SDKs
  url: packages/apper-io-packages.yml
- group: build
  href: https://artifacts.apis.io/apper-io/packages/apper-io-packages.yml
  title: ''
  type: Packages
  url: packages/apper-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/apper-io/security/apper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://apper.io/learn/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://apper.io/learn/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://apper.io/learn/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.apper.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://apper.io/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://apper.io/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apper.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apper.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://apper.io/learn/docs/api/need-more-help
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://apper.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.companyhub.com/subprocessors
created: '2026-12-24'
description: Apper is an AI app builder from Integrately that generates fully functional apps from natural-language prompts, bundling UI and design generation, a built-in database and backend, no-code billing and monetization, edge functions and integrations. Developers can manage apps, tables and records programmatically through the Apper REST API at api.apper.io using an API key, and can build and edit apps from ChatGPT, Claude or other AI assistants through the Apper MCP Connector, a remote Streamable HTTP MCP server secured with OAuth 2.0.
image: https://apper.io/images/social-sharing-image-v2.png
json_schemas:
- name: GetV1MetaAppsResponse
  property_count: 5
  slug: apper-io-get-v1-meta-apps-response
- name: PostV1DataAppidTablesTablenameRecordsDeleteRequest
  property_count: 1
  slug: apper-io-post-v1-data-appid-tables-tablename-records-delete-request
- name: PostV1DataAppidTablesTablenameRecordsDeleteResponse
  property_count: 3
  slug: apper-io-post-v1-data-appid-tables-tablename-records-delete-response
- name: PostV1DataAppidTablesTablenameRequest
  property_count: 7
  slug: apper-io-post-v1-data-appid-tables-tablename-request
- name: PostV1DataAppidTablesTablenameResponse
  property_count: 5
  slug: apper-io-post-v1-data-appid-tables-tablename-response
- name: PutV1DataAppidTablesTablenameRecordsRequest
  property_count: 1
  slug: apper-io-put-v1-data-appid-tables-tablename-records-request
jsonld:
- class_count: 11
  name: Apper Io Context
  property_count: 17
  slug: apper-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.apper.io over streamable HTTP requiring OAuth; 32 tools listed.
  name: Apper MCP Connector
  slug: apper-mcp-connector
modified: '2026-12-24'
name: Apper
nav: Providers
network: true
overview: 'Apper is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, AI App Builder, No-Code, Low-Code, and Database.


  The Apper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apper''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 28 more developer resources.'
plans:
- name: Apper Plans Pricing
  plan_count: 3
  slug: apper-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Apper Rate Limits
  slug: apper-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Apper API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: apper-io-rules
scopes:
- name: Apper Scopes
  scope_count: 1
  slug: apper-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    base: 41.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.18
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.2
    discoverability: 68.3
    operational_transparency: 4.8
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
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Apper Authentication
  slug: apper-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Apper Domain Security
  slug: apper-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Apper Trust Center
  slug: apper-io-trust-center
  summary_line: SOC 2, ISO 27001:2022, GDPR, CPRA
skill_count: 1
skills:
- name: manage-table-records
  slug: apper-io-manage-table-records
  url: https://artifacts.apis.io/apper-io/skills/apper-io-manage-table-records.md
slug: apper-io
tags:
- Company
- AI App Builder
- No-Code
- Low-Code
- Database
- Backend-as-a-Service
- MCP
- App Development
website: https://apper.io/
---
