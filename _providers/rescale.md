---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Rescale's token-authenticated REST API (v2) for creating, submitting, monitoring and managing simulation jobs, uploading and downloading files, listing available software (analyses) and hardware (core
  name: Rescale REST API
  slug: rescale-rest-api
- description: Rescale's high-throughput computing (HTC) REST API for batch container workloads, organized around projects, tasks, job batches and a container registry, with bearer/JWT token authentication managed v
  name: Rescale HTC API
  slug: rescale-htc-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://rescale.com/feed/
- group: auth
  href: https://artifacts.apis.io/rescale/security/rescale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rescale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rescale.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rescale.com/documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://rescale.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://engineering.rescale.com/api-docs/
- group: company
  title: ''
  type: Blog
  url: https://rescale.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://rescale.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://rescale.com/rescale-signup/
- group: start
  title: ''
  type: Login
  url: https://rescale.com/rescale-login/
- group: operate
  title: ''
  type: Support
  url: https://rescale.com/rescale-support-request/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rescale.com/company/legal/customer-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rescale.com/company/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rescale-labs
- group: agent
  href: https://artifacts.apis.io/rescale/mcp/rescale-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rescale-mcp.yml
- group: build
  href: https://artifacts.apis.io/rescale/packages/rescale-packages.yml
  title: ''
  type: Packages
  url: packages/rescale-packages.yml
- group: build
  href: https://artifacts.apis.io/rescale/packages/rescale-packages.yml
  title: ''
  type: SDKs
  url: packages/rescale-packages.yml
- group: build
  href: https://artifacts.apis.io/rescale/cli/rescale-cli.yml
  title: ''
  type: CLI
  url: cli/rescale-cli.yml
- group: auth
  href: https://artifacts.apis.io/rescale/authentication/rescale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rescale-authentication.yml
- group: design
  href: https://artifacts.apis.io/rescale/conventions/rescale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rescale-conventions.yml
- group: design
  href: https://artifacts.apis.io/rescale/lifecycle/rescale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rescale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rescale/conformance/rescale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rescale-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://rescale.com/platform/security-compliance/
- group: design
  href: https://artifacts.apis.io/rescale/data-model/rescale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rescale-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rescale/llms/rescale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rescale-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rescale/terms/rescale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rescale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rescale/privacy/rescale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rescale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rescale/compliance/rescale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rescale-compliance.yml
- group: other
  href: https://artifacts.apis.io/rescale/eligibility/rescale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rescale-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rescale/ai-preferences/rescale-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rescale-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rescale/data-license/rescale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rescale-data-license.yml
created: '2026-07-17'
description: Rescale is a high-performance computing (HPC) and simulation platform that gives R&D and engineering teams a unified, cloud-based environment to run modeling, simulation, and AI-physics workloads across CPU and GPU infrastructure. Engineers submit and orchestrate jobs against hundreds of packaged engineering applications (Ansys, STAR-CCM+, Abaqus, COMSOL, OpenFOAM and more), manage data and results, and increasingly automate workflows with agentic tooling. Rescale exposes a token-authenticated REST API (v2), a high-throughput computing (HTC) API with Python and Go clients, a first-party CLI, and a hosted Model Context Protocol (MCP) server so agents and automation can create, submit, monitor, and manage simulation jobs, files, workstations, and clusters programmatically. The platform is FedRAMP-authorized, SOC 2 Type II, ISO 27001, ITAR-registered, and FIPS-aligned for aerospace, automotive, energy, life-sciences and defense engineering teams.
image: https://rescale.com/wp-content/uploads/LinkedIn-Header-Employee.png
layout: provider
mcp_servers:
- description: Rescale hosts an official remote MCP server over HTTP, letting any MCP-compatible client (Claude Code, Claude Desktop, Cursor, VS Code Copilot, Windsurf, Gemini CLI) drive the Rescale platform in natu
  name: Rescale MCP Server
  slug: rescale
modified: '2026-10-06'
name: Rescale
nav: Providers
network: true
overview: 'Rescale is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, High Performance Computing, Simulation, Cloud, and Engineering.


  Rescale''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, support, CLI, and 24 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 34.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.32
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 36.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rescale/rescale-2026-09-02T153521.png
security:
- kind: authentication
  name: Rescale Authentication
  slug: rescale-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Rescale Domain Security
  slug: rescale-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rescale
tags:
- Company
- High Performance Computing
- Simulation
- Cloud
- Engineering
- CAE
- HPC
- AI Physics
- Job
- Compute
website: https://rescale.com
---
