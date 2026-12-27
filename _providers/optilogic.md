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
  - sandbox
  trial: false
  try_now: false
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Optilogic operates a hosted, remote Model Context Protocol server that backs the Ada connector for Claude. An MCP client points at https://mcp.optilogic.app/mcp and authenticates over OAuth 2.1 agains
  name: Optilogic MCP Server (Ada Connector)
  slug: optilogic-mcp-server-ada-connector
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Get authentication keys and client credentials
  name: Optilogic Authentication API
  slug: optilogic-authentication-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Get information about Andromeda jobs
  name: Optilogic Job API
  slug: optilogic-job-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Get storage information
  name: Optilogic Storage API
  slug: optilogic-storage-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Manage database custom columns
  name: 'Optilogic storage : custom columns API'
  slug: optilogic-storage-custom-columns-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Manage database custom tables
  name: 'Optilogic storage : custom tables API'
  slug: optilogic-storage-custom-tables-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Manage custom key/value attributes on a storage record
  name: 'Optilogic storage : labels API'
  slug: optilogic-storage-labels-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Share, send, and clone databases
  name: 'Optilogic storage : sharing API'
  slug: optilogic-storage-sharing-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Manage custom tags on a storage record
  name: 'Optilogic storage : tags API'
  slug: optilogic-storage-tags-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Get database template information
  name: 'Optilogic storage : templates API'
  slug: optilogic-storage-templates-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: A library of tools that solve specific problems
  name: Optilogic Utility API
  slug: optilogic-utility-api
- baseURL: https://api.optilogic.app/v0
  baseurl_source: declared
  description: Get information about a workspace, including job and file information
  name: Optilogic Workspace API
  slug: optilogic-workspace-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/optilogic/capabilities/optilogic-capability-edges.yml
  title: Optilogic Business Capability Map
  type: CapabilityMap
  url: capabilities/optilogic-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/optilogic/security/optilogic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/optilogic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/optilogic/security/optilogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optilogic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optilogic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.optilogic.app/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.optilogic.app/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.optilogic.app/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://optilogic.com/help-center/connecting-via-api
- group: operate
  title: ''
  type: Support
  url: https://optilogic.com/help-center/
- group: operate
  title: ''
  type: HelpCenter
  url: https://optilogic.com/help-center/
- group: company
  title: ''
  type: Blog
  url: https://optilogic.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/optilogic
- group: start
  title: ''
  type: SignUp
  url: https://www.optilogic.com/create-an-account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optilogic.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optilogic.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://optilogic.com/resources/latest-updates
- group: agent
  href: https://artifacts.apis.io/optilogic/llms/optilogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optilogic-llms.txt
- group: build
  href: https://artifacts.apis.io/optilogic/packages/optilogic-packages.yml
  title: ''
  type: Packages
  url: packages/optilogic-packages.yml
- group: build
  href: https://artifacts.apis.io/optilogic/packages/optilogic-packages.yml
  title: ''
  type: SDKs
  url: packages/optilogic-packages.yml
- group: agent
  href: https://artifacts.apis.io/optilogic/well-known/optilogic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optilogic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/optilogic/mcp/optilogic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/optilogic-mcp.yml
- group: build
  href: https://artifacts.apis.io/optilogic/mcp/optilogic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/optilogic-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/optilogic/overlays/optilogic-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optilogic-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/optilogic/conformance/optilogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optilogic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/optilogic/security/optilogic-trust-center.yml
  title: ''
  type: Compliance
  url: security/optilogic-trust-center.yml
- group: design
  href: https://artifacts.apis.io/optilogic/errors/optilogic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optilogic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optilogic/lifecycle/optilogic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optilogic-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/optilogic/authentication/optilogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optilogic-authentication.yml
- group: design
  href: https://artifacts.apis.io/optilogic/conventions/optilogic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optilogic-conventions.yml
- group: design
  href: https://artifacts.apis.io/optilogic/data-model/optilogic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optilogic-data-model.yml
- group: start
  href: https://artifacts.apis.io/optilogic/sandbox/optilogic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/optilogic-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/optilogic/plans/optilogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optilogic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/optilogic/rate-limits/optilogic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optilogic-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/optilogic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/optilogic/openapi/_original/optilogic-rest-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/optilogic-rest-api-openapi.json
created: '2026-08-26'
description: Optilogic is a cloud-native supply chain design company headquartered in Ann Arbor, Michigan, whose Cosmic Frog platform lets teams model, optimize, simulate and risk-score supply chain networks in one environment, alongside DataStar for AI-assisted data preparation, Ada agentic AI, the Lumina Tariff Optimizer and the Atlas Python coding workspace. Its developer surface is the Optilogic REST API (Swagger 2.0, 67 operations across authentication, workspace, job, storage and utility) served from api.optilogic.app/v0 with X-API-KEY authentication, an OptiPy Python client and an OptiJS browser client, plus an OAuth-protected remote MCP server at mcp.optilogic.app/mcp that powers the Ada connector for Claude.
finops:
- has_sources: true
  method: derived
  name: Optilogic Finops
  primary_unit: ''
  service_category: ''
  slug: optilogic-finops
  template: true
image: https://cdn.prod.website-files.com/682c88de65bdb86ec53f8277/687fd1599d7415ecd00e4908_Optilogic_logo_2025.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.optilogic.app requiring OAuth.
  name: Optilogic MCP Server (Ada Connector)
  slug: optilogic-mcp-server-ada-connector
modified: '2026-09-16'
name: Optilogic
nav: Providers
network: true
overview: 'Optilogic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Authentication API, Job API, Storage API, and 9 more. Tagged areas include Supply Chain, Supply Chain Design, Network Optimization, Simulation, and Optimization.


  The Optilogic catalog on APIs.io includes 1 Spectral governance ruleset.


  Optilogic''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 28 more developer resources.'
plans:
- name: Optilogic Plans Pricing
  plan_count: 0
  slug: optilogic-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Optilogic Rate Limits
  slug: optilogic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Optilogic API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 11
  slug: optilogic-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.99
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 51.6
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: cmmc
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/optilogic/optilogic-2026-09-02T150852.png
security:
- kind: authentication
  name: Optilogic Authentication
  slug: optilogic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Optilogic Domain Security
  slug: optilogic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Optilogic Trust Center
  slug: optilogic-trust-center
  summary_line: SOC 2 Type II, CMMC Level 1
skill_count: 3
skills:
- name: optilogic-authenticate-and-handle-errors
  slug: optilogic-authenticate-and-handle-errors
  url: https://artifacts.apis.io/optilogic/skills/optilogic-authenticate-and-handle-errors.md
- name: optilogic-manage-model-storage
  slug: optilogic-manage-model-storage
  url: https://artifacts.apis.io/optilogic/skills/optilogic-manage-model-storage.md
- name: optilogic-run-and-monitor-a-job
  slug: optilogic-run-and-monitor-a-job
  url: https://artifacts.apis.io/optilogic/skills/optilogic-run-and-monitor-a-job.md
slug: optilogic
tags:
- Supply Chain
- Supply Chain Design
- Network Optimization
- Simulation
- Optimization
- Logistics
- Analytics
- Artificial Intelligence
- Job
- Cloud
website: https://optilogic.com/
---
