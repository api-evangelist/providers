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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Coupler.io Agentic Access
  operation_count: 42
  slug: coupler-io-agentic-access
  summary_line: 42 operations · 17 acting
api_count: 2
apis:
- description: Hosted Model Context Protocol server (streamable HTTP) that lets AI tools such as Claude, ChatGPT, Gemini and Copilot Studio query Coupler.io data flows and datasets with read-only SQL, inspect schema
  name: Coupler.io Remote MCP Server
  slug: couplerio-remote-mcp-server
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Actions API from Coupler.io, for actions.
  name: Coupler.io Actions API
  slug: coupler-io-actions-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Agent Skills API from Coupler.io, for agent skills.
  name: Coupler.io Agent Skills API
  slug: coupler-io-agent-skills-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Credentials API from Coupler.io, for credentials.
  name: Coupler.io Credentials API
  slug: coupler-io-credentials-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Custom Dashboards API from Coupler.io, for custom dashboards.
  name: Coupler.io Custom Dashboards API
  slug: coupler-io-custom-dashboards-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Dataflows API from Coupler.io, for dataflows.
  name: Coupler.io Dataflows API
  slug: coupler-io-dataflows-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Datasets API from Coupler.io, for datasets.
  name: Coupler.io Datasets API
  slug: coupler-io-datasets-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Integrations API from Coupler.io, for integrations.
  name: Coupler.io Integrations API
  slug: coupler-io-integrations-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Templates API from Coupler.io, for templates.
  name: Coupler.io Templates API
  slug: coupler-io-templates-api
- baseURL: https://api.coupler.io
  baseurl_source: declared
  description: The Workspaces API from Coupler.io, for workspaces.
  name: Coupler.io Workspaces API
  slug: coupler-io-workspaces-api
artifact_total: 29
asyncapis:
- description: ''
  name: Coupler Io Webhooks
  slug: coupler-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/coupler-io/agentic-access/coupler-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupler-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupler-io/rate-limits/coupler-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupler-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coupler-io/plans/coupler-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coupler-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/rules/coupler-io-rules.yml
  title: ''
  type: Spectral
  url: rules/coupler-io-rules.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/json-ld/coupler-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coupler-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/coupler-io/vocabulary/coupler-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupler-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coupler-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/asyncapi/coupler-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coupler-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/data-model/coupler-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coupler-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/coupler-io/cli/coupler-io-cli.yml
  title: ''
  type: CLI
  url: cli/coupler-io-cli.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/conventions/coupler-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupler-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.coupler.io/security
- group: design
  href: https://artifacts.apis.io/coupler-io/lifecycle/coupler-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coupler-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/errors/coupler-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupler-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/errors/coupler-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupler-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupler-io/conformance/coupler-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupler-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupler-io/overlays/coupler-io-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupler-io-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coupler-io/llms/coupler-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupler-io-llms.txt
- group: build
  href: https://artifacts.apis.io/coupler-io/mcp/coupler-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/coupler-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupler-io/mcp/coupler-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coupler-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coupler-io/well-known/coupler-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupler-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupler-io/hosts/coupler-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coupler-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/coupler-io/integrations/coupler-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coupler-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coupler-io/vendors/coupler-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coupler-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/coupler-io/packages/coupler-io-packages.yml
  title: ''
  type: SDKs
  url: packages/coupler-io-packages.yml
- group: build
  href: https://artifacts.apis.io/coupler-io/packages/coupler-io-packages.yml
  title: ''
  type: Packages
  url: packages/coupler-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.coupler.io:443/security
- group: auth
  href: https://artifacts.apis.io/coupler-io/authentication/coupler-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupler-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupler-io/security/coupler-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coupler-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coupler-io/security/coupler-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupler-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coupler.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coupler.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coupler.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coupler.io/getting-started/how-to-set-up-coupler-io
- group: company
  title: ''
  type: Blog
  url: https://blog.coupler.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coupler-io
- group: start
  title: ''
  type: Login
  url: https://app.coupler.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.coupler.io/register/sign_up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coupler.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coupler.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coupler.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.coupler.io/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.coupler.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.coupler.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://docs.coupler.io/help-and-support/security-and-privacy/gdpr-and-security-compliance
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.coupler.io/api
created: '2026-12-24'
description: Coupler.io is a data integration and AI analytics platform from Railsware that connects 400+ business data sources (ads, CRM, e-commerce, finance, analytics) to spreadsheets, BI tools, warehouses and AI assistants. It publishes a REST Public API at api.coupler.io for managing workspaces, dataflows, sources, destinations, datasets, custom dashboards and connector actions, a hosted OAuth-protected remote MCP server at mcp.coupler.io, a self-hostable MCP server, a Go CLI and an open library of AI agent skills.
image: https://www.coupler.io/favicon.ico
json_schemas:
- name: custom_dashboards.member.response
  property_count: 7
  slug: coupler-io-custom-dashboards-member-response
- name: dataflow_versions.member.response
  property_count: 11
  slug: coupler-io-dataflow-versions-member-response
- name: dataset_snapshots.member.response
  property_count: 5
  slug: coupler-io-dataset-snapshots-member-response
- name: datasets.collection.response
  property_count: 3
  slug: coupler-io-datasets-collection-response
- name: datasets.member.response
  property_count: 17
  slug: coupler-io-datasets-member-response
- name: public_api.integrations.member.response
  property_count: 5
  slug: coupler-io-public-api-integrations-member-response
jsonld:
- class_count: 49
  name: Coupler Io Context
  property_count: 102
  slug: coupler-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coupler.io requiring OAuth; 22 tools listed.
  name: Coupler.io MCP Server
  slug: coupler-io-mcp-server
modified: '2026-12-24'
name: Coupler.io
nav: Providers
network: true
overview: 'Coupler.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Actions API, Agent Skills API, Credentials API, and 7 more. Tagged areas include Company, Data Integration, ETL, Analytics, and Business Intelligence.


  The Coupler.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coupler.io''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 39 more developer resources.'
plans:
- name: Coupler.io Plans Pricing
  plan_count: 5
  slug: coupler-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Coupler.io Rate Limits
  slug: coupler-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Coupler.io API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 15
  slug: coupler-io-rules
score:
  band: exemplar
  composite: 70.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.23
      facet: regulatory
      mean: 15.1
      score: 43.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.47
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 81.0
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coupler.io Authentication
  slug: coupler-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Coupler.io Domain Security
  slug: coupler-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coupler.io Trust Center
  slug: coupler-io-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, HIPAA, GDPR, DORA
skill_count: 3
skills:
- name: coupler-io-build-and-run-dataflow
  slug: coupler-io-build-and-run-dataflow
  url: https://artifacts.apis.io/coupler-io/skills/coupler-io-build-and-run-dataflow.md
- name: coupler-io-manage-custom-dashboards
  slug: coupler-io-manage-custom-dashboards
  url: https://artifacts.apis.io/coupler-io/skills/coupler-io-manage-custom-dashboards.md
- name: coupler-io-query-dataset
  slug: coupler-io-query-dataset
  url: https://artifacts.apis.io/coupler-io/skills/coupler-io-query-dataset.md
slug: coupler-io
tags:
- Company
- Data Integration
- ETL
- Analytics
- Business Intelligence
- Reporting
- Dashboards
- MCP
- AI Agents
- No-Code
website: https://www.coupler.io/
---
