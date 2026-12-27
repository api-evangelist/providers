---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Optional HTTPS problem-report API: an MCP client POSTs a consented JSON report (version 1 schema) about a BIMwright gateway problem to the maintainer and receives a 202 with a receipt_id. Supports an '
  name: BIMwright Feedback API
  slug: feedback-api
- description: 'Local MCP server plus Revit add-in for Autodesk Revit 2022-2027: query and edit BIM elements, views, schedules, sheets and families, with clash checks and reports.'
  name: BIMwright rvt-mcp (MCP server for Autodesk Revit)
  slug: rvt-mcp
- description: 'Local MCP server plus AutoCAD add-in for Autodesk AutoCAD 2022-2027: query, draft and edit DWG drawings, layers, blocks, dimensions, text and translation, view capture and DXF export. AutoLISP is neve'
  name: BIMwright dwg-mcp (MCP server for Autodesk AutoCAD)
  slug: dwg-mcp
- description: 'Local MCP server plus Navisworks add-in for Autodesk Navisworks Manage 2022-2027: read coordination models, model tree, properties, search and selection sets, viewpoints and visibility.'
  name: BIMwright nwd-mcp (MCP server for Autodesk Navisworks Manage)
  slug: nwd-mcp
- description: 'Local MCP server plus Inventor add-in for Autodesk Inventor 2022-2027: build parametric parts and assemblies, drawings, sheet metal and iParts, with iLogic and STEP/STL export.'
  name: BIMwright ipt-mcp (MCP server for Autodesk Inventor)
  slug: ipt-mcp
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/bimwright-dev/rate-limits/bimwright-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bimwright-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bimwright-dev/plans/bimwright-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bimwright-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bimwright-dev/changelog/bimwright-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bimwright-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/bimwright-dev/conventions/bimwright-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bimwright-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/bimwright-dev/conventions/bimwright-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bimwright-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bimwright-dev/security/bimwright-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bimwright-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bimwright-dev/authentication/bimwright-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bimwright-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/bimwright-dev/lifecycle/bimwright-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bimwright-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bimwright-dev/errors/bimwright-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bimwright-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bimwright-dev/conformance/bimwright-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bimwright-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bimwright-dev/llms/bimwright-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bimwright-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/bimwright-dev/mcp/bimwright-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bimwright-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bimwright-dev/well-known/bimwright-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bimwright-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/bimwright-dev/well-known/bimwright-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bimwright-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/bimwright-dev/hosts/bimwright-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bimwright-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/bimwright-dev/integrations/bimwright-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bimwright-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bimwright-dev/vendors/bimwright-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bimwright-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/bimwright-dev/packages/bimwright-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/bimwright-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/bimwright-dev/packages/bimwright-dev-packages.yml
  title: ''
  type: Packages
  url: packages/bimwright-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://bimwright.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://bimwright.dev/home
- group: start
  title: ''
  type: GettingStarted
  url: https://bimwright.dev/install
- group: operate
  title: ''
  type: ChangeLog
  url: https://bimwright.dev/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bimwright
- group: operate
  title: ''
  type: Support
  url: https://bimwright.dev/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bimwright.dev/privacy
- group: auth
  href: https://artifacts.apis.io/bimwright-dev/security/bimwright-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bimwright-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bimwright-dev/security/bimwright-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bimwright-dev-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bimwright.dev/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://bimwright.dev/privacy
created: '2026-12-24'
description: BIMwright makes free, open-source (Apache-2.0) C# Model Context Protocol gateways that let Claude, Codex, Cursor and other MCP clients work inside Autodesk Revit (rvt-mcp), AutoCAD (dwg-mcp), Navisworks Manage (nwd-mcp) and Inventor (ipt-mcp) 2022 to 2027 on the user's own Windows PC. Each gateway is a local stdio MCP server plus an add-in for the Autodesk app, distributed as GitHub release setup ZIPs, Claude Desktop .mcpb extensions and NuGet packages. BIMwright also publishes an optional HTTPS problem-report (feedback) API with a JSON Schema for agents to send consented reports to the maintainer.
image: https://bimwright.dev/share.jpg
json_schemas:
- name: bimwright problem report, version 1
  property_count: 17
  slug: bimwright-dev-problem-report
layout: provider
mcp_servers:
- description: MCP server; 550 tools listed.
  name: BIMwright MCP gateways
  slug: bimwright-mcp-gateways
modified: '2026-12-24'
name: BIMwright
nav: Providers
network: true
overview: 'BIMwright is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, BIM, CAD, and Autodesk.


  BIMwright''s developer surface includes changelog, authentication, documentation, getting-started guide, support, and 25 more developer resources.'
plans:
- name: BIMwright Plans Pricing
  plan_count: 1
  slug: bimwright-dev-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: BIMwright Rate Limits
  slug: bimwright-dev-rate-limits
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 15.1
      score: 38.0
      weight: 0.15
    base: 35.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.0
    catalog_earned_first_party: 16.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 51.2
    discoverability: 86.7
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BIMwright Authentication
  slug: bimwright-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BIMwright Domain Security
  slug: bimwright-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BIMwright Vulnerability Disclosure
  slug: bimwright-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bimwright-dev
tags:
- Company
- MCP
- BIM
- CAD
- Autodesk
- Revit
- AutoCAD
- Open Source
- AEC
website: https://bimwright.dev/
---
