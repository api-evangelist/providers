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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 28.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://hiremarco.com/public/api/v1
  baseurl_source: declared
  description: 'JSON-over-HTTPS REST API for a HireMarco workspace: list projects, list and create outreach campaigns (targeting planned from a plain-words audience), page through the people or companies in a campaig'
  name: HireMarco Public API
  slug: hiremarco-public-api
- description: Remote Model Context Protocol server (Streamable HTTP, POST only) that lets an AI agent use HireMarco directly; each documented tool runs the matching REST endpoint with the caller's workspace API key
  name: HireMarco MCP Server
  slug: hiremarco-mcp-server
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/hiremarco-com/integrations/hiremarco-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hiremarco-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/hiremarco-com/rate-limits/hiremarco-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hiremarco-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hiremarco-com/plans/hiremarco-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiremarco-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/rules/hiremarco-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hiremarco-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/json-ld/hiremarco-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hiremarco-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hiremarco-com/vocabulary/hiremarco-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hiremarco-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hiremarco-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/data-model/hiremarco-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hiremarco-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/conventions/hiremarco-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hiremarco-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hiremarco-com/authentication/hiremarco-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hiremarco-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/lifecycle/hiremarco-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hiremarco-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/errors/hiremarco-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hiremarco-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/errors/hiremarco-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hiremarco-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hiremarco-com/conformance/hiremarco-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hiremarco-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/hiremarco-com/mcp/hiremarco-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hiremarco-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hiremarco-com/mcp/hiremarco-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hiremarco-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/hiremarco-com/hosts/hiremarco-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hiremarco-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hiremarco-com/vendors/hiremarco-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hiremarco-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/hiremarco-com/packages/hiremarco-com-packages.yml
  title: ''
  type: Packages
  url: packages/hiremarco-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://hiremarco.com/sdk/hiremarco.ts
- group: company
  title: ''
  type: Website
  url: https://hiremarco.com/
- group: auth
  href: https://artifacts.apis.io/hiremarco-com/security/hiremarco-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiremarco-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hiremarco.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://hiremarco.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://hiremarco.com/developers#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://hiremarco.com/#pricing
- group: start
  title: ''
  type: Login
  url: https://hiremarco.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hiremarco.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiremarco.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@hiremarco.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hiremarco.com/privacy
created: '2026-12-23'
description: HireMarco (Hire Marco) is an AI sales rep built by Storygame Tech Ltd (DIFC, Dubai) that researches a customer's market, finds decision makers, writes personal cold emails and LinkedIn messages, handles replies and books calls. Developers connect to it through a remote MCP server for AI agents, a JSON REST API at hiremarco.com/public/api/v1 for projects, campaigns, campaign leads and hot leads, and single-file TypeScript and Python clients, all authenticated with a workspace API key.
json_schemas:
- name: GetCampaignsIdLeadsResponse
  property_count: 3
  slug: hiremarco-com-get-campaigns-id-leads-response
- name: GetHotLeadsResponse
  property_count: 12
  slug: hiremarco-com-get-hot-leads-response
- name: GetProjectsIdCampaignsResponse
  property_count: 6
  slug: hiremarco-com-get-projects-id-campaigns-response
- name: GetProjectsResponse
  property_count: 4
  slug: hiremarco-com-get-projects-response
- name: PostProjectsIdCampaignsRequest
  property_count: 2
  slug: hiremarco-com-post-projects-id-campaigns-request
- name: PostProjectsIdCampaignsResponse
  property_count: 6
  slug: hiremarco-com-post-projects-id-campaigns-response
jsonld:
- class_count: 8
  name: Hiremarco Com Context
  property_count: 22
  slug: hiremarco-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at hiremarco.com over streamable HTTP requiring an API key; 5 tools listed.
  name: HireMarco MCP Server
  slug: hiremarco-mcp-server
modified: '2026-12-23'
name: HireMarco
nav: Providers
network: true
overview: 'HireMarco is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Public API, and 1 more. Tagged areas include Company, Sales, Lead Generation, Email Outreach, and AI Agents.


  The HireMarco catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HireMarco''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 26 more developer resources.'
plans:
- name: HireMarco Plans Pricing
  plan_count: 3
  slug: hiremarco-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: HireMarco Rate Limits
  slug: hiremarco-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: HireMarco API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: hiremarco-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 42.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 29.6
    developer_ergonomics: 55.2
    discoverability: 65.0
    operational_transparency: 19.0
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
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HireMarco Authentication
  slug: hiremarco-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: HireMarco Domain Security
  slug: hiremarco-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: hiremarco-com-projects-create-campaign
  slug: hiremarco-com-projects-create-campaign
  url: https://artifacts.apis.io/hiremarco-com/skills/hiremarco-com-projects-create-campaign.md
- name: hiremarco-com-sync-hot-leads-to-crm
  slug: hiremarco-com-sync-hot-leads-to-crm
  url: https://artifacts.apis.io/hiremarco-com/skills/hiremarco-com-sync-hot-leads-to-crm.md
slug: hiremarco-com
tags:
- Company
- Sales
- Lead Generation
- Email Outreach
- AI Agents
- MCP
- Sales Automation
- CRM Integration
website: https://hiremarco.com/
---
