---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.rilldata.com
  baseurl_source: declared
  description: The Orgs API from Rill Data — 17 operation(s) for orgs.
  name: Rill Data Orgs API
  phrasing_intents:
  - id: AdminService_ListOrganizations
    intent: List organizations
    question: Which organizations does the admin currently manage?
  - id: AdminService_CreateOrganization
    intent: Create an organization
    question: How do I create a new organization for my Rill Cloud account?
  - id: AdminService_DeleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: AdminService_GetOrganization
    intent: Get an organization
    question: What are the details of one organization?
  - id: AdminService_UpdateOrganization
    intent: Update an organization
    question: How do I change an organization's billing email or default role?
  - id: AdminService_ListOrganizationInvites
    intent: List pending organization invites
    question: Who has been invited to an organization but not accepted yet?
  - id: AdminService_ListOrganizationMemberUsers
    intent: List members of an organization
    question: Which users are members of an organization?
  - id: AdminService_AddOrganizationMemberUser
    intent: Invite a user to an organization
    question: How do I invite a user to an organization?
  phrasing_ops: 33
  slug: rill-data-orgs-api
artifact_total: 13
collections:
- collection_type: open
  name: Rill Admin Orgs API
  slug: open-rill-data-orgs-api
common:
- group: commercial
  href: https://artifacts.apis.io/rill-data/plans/rill-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rill-data-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/rill-data/capabilities/rill-data-capability-edges.yml
  title: Rill Data Business Capability Map
  type: CapabilityMap
  url: capabilities/rill-data-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rill-data/overlays/rill-data-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rill-data-admin-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.rilldata.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rilldata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rilldata.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rilldata.com/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rilldata.com/home/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.rilldata.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rilldata.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ui.rilldata.com
- group: start
  title: ''
  type: Login
  url: https://ui.rilldata.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rilldata.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/2ubRfjC7Rh
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rilldata
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rilldata.com
- group: design
  href: https://artifacts.apis.io/rill-data/lifecycle/rill-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rill-data-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rill-data/changelog/rill-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rill-data-changelog.yml
- group: build
  href: https://artifacts.apis.io/rill-data/cli/rill-data-cli.yml
  title: ''
  type: CLI
  url: cli/rill-data-cli.yml
- group: build
  href: https://artifacts.apis.io/rill-data/packages/rill-data-packages.yml
  title: ''
  type: Packages
  url: packages/rill-data-packages.yml
- group: agent
  href: https://artifacts.apis.io/rill-data/mcp/rill-data-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rill-data-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rill-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/rill-data/sandbox/rill-data-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rill-data-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/rill-data/llms/rill-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rill-data-llms.txt
- group: agent
  href: https://artifacts.apis.io/rill-data/well-known/rill-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rill-data-well-known.yml
- group: design
  href: https://artifacts.apis.io/rill-data/conformance/rill-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rill-data-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rilldata.com/
- group: auth
  href: https://artifacts.apis.io/rill-data/security/rill-data-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rill-data-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rill-data/security/rill-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rill-data-domain-security.yml
- group: other
  href: https://artifacts.apis.io/rill-data/privacy/rill-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rill-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rill-data/compliance/rill-data-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rill-data-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rilldata/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rilldata/claude-usage
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rilldata/rill
created: '2026-07-17'
description: Rill Data builds Rill, an operational business-intelligence tool for fast, exploratory dashboards on large event and time-series data. Developers connect data sources, model last-mile transformations in SQL/YAML, define a governed metrics layer, and publish interactive dashboards — locally with the free Rill Developer app or hosted on Rill Cloud. Rill is open source (Go/TypeScript) and exposes a Protobuf-defined admin API over gRPC/Connect and JSON/HTTP at api.rilldata.com, a first-party CLI, embeddable dashboards, custom data APIs, and an official hosted Model Context Protocol (MCP) server that lets LLMs query its governed metrics views. Rill Data is a portfolio company of Bloomberg Beta, DCVC, and Sierra Ventures.
finops:
- has_sources: true
  method: derived
  name: Rill Data Finops
  primary_unit: seat
  service_category: ''
  slug: rill-data-finops
  template: false
image: https://www.rilldata.com/favicon.ico
layout: provider
mcp_servers:
- description: Official hosted Rill Model Context Protocol server. Exposes Rill's governed metrics views and project files to LLMs so analysts can query predefined measures and dimensions through natural language. A
  name: Rill Data MCP Server
  slug: rill
modified: '2026-07-21'
name: Rill Data
nav: Providers
network: true
overview: 'Rill Data publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Orgs API. Tagged areas include Company, Analytics, Business Intelligence, Dashboards, and Metrics.


  The Rill Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Rill Data''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: Rill Data Plans Pricing
  plan_count: 3
  slug: rill-data-plans-pricing
- name: Rill Data Price Estimates
  plan_count: 0
  slug: rill-data-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Rill Data API Rules
  rule_count: 37
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 3
  slug: rill-data-rules
scopes:
- name: Rill Data Scopes
  scope_count: 1
  slug: rill-data-scopes
  summary_line: 1 scope · authorizationCode/deviceCode
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.55
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 47.7
    developer_ergonomics: 66.9
    discoverability: 68.3
    operational_transparency: 31.0
  previous_composite: 55.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rill-data/rill-data-2026-08-17T081604.png
security:
- kind: authentication
  name: Rill Data Authentication
  slug: rill-data-authentication
  summary_line: http-bearer/oauth2 · 2 schemes
- kind: domain-security
  name: Rill Data Domain Security
  slug: rill-data-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Rill Data Trust Center
  slug: rill-data-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Provision a Rill org, project, and members
  slug: rill-data-manage-project
  url: https://artifacts.apis.io/rill-data/skills/rill-data-manage-project.md
- name: Query Rill metrics views
  slug: rill-data-query-metrics
  url: https://artifacts.apis.io/rill-data/skills/rill-data-query-metrics.md
slug: rill-data
tags:
- Company
- Analytics
- Business Intelligence
- Dashboards
- Metrics
- Data
- OLAP
- Open Source
- Developer Tools
website: https://www.rilldata.com
---
