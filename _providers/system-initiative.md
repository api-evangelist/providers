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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Workspace-scoped REST API (the "luminork" server) for automating System Initiative: create and apply change sets, model/discover/import components, run functions, and manage actions and secrets. Beare'
  name: System Initiative Public API
  slug: system-initiative-public-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/system-initiative/security/system-initiative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/system-initiative-domain-security.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/systeminit/si/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/systeminit/si/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/systeminit/si/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/systeminit/si/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/systeminit/si/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.systeminit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.systeminit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.systeminit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.systeminit.com/reference/public-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.systeminit.com/how-tos/use-public-api
- group: company
  title: ''
  type: Blog
  url: https://www.systeminit.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.systeminit.com/changelog/
- group: operate
  href: https://artifacts.apis.io/system-initiative/changelog/system-initiative-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/system-initiative-changelog.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/systeminit
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/systeminit/si
- group: auth
  href: https://artifacts.apis.io/system-initiative/authentication/system-initiative-authentication.yml
  title: ''
  type: Authentication
  url: authentication/system-initiative-authentication.yml
- group: build
  href: https://artifacts.apis.io/system-initiative/packages/system-initiative-packages.yml
  title: ''
  type: Packages
  url: packages/system-initiative-packages.yml
- group: build
  href: https://artifacts.apis.io/system-initiative/packages/system-initiative-packages.yml
  title: ''
  type: SDKs
  url: packages/system-initiative-packages.yml
- group: agent
  href: https://artifacts.apis.io/system-initiative/mcp/system-initiative-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/system-initiative-mcp.yml
- group: agent
  href: https://artifacts.apis.io/system-initiative/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/system-initiative/conventions/system-initiative-conventions.yml
  title: ''
  type: Conventions
  url: conventions/system-initiative-conventions.yml
- group: design
  href: https://artifacts.apis.io/system-initiative/lifecycle/system-initiative-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/system-initiative-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/system-initiative/data-model/system-initiative-data-model.yml
  title: ''
  type: DataModel
  url: data-model/system-initiative-data-model.yml
- group: agent
  href: https://artifacts.apis.io/system-initiative/llms/system-initiative-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/system-initiative-llms.txt
- group: commercial
  href: https://artifacts.apis.io/system-initiative/data-license/system-initiative-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/system-initiative-data-license.yml
created: '2026-07-17'
description: System Initiative is an AI-native infrastructure automation platform. It builds an interactive digital twin of your cloud infrastructure — modeling every resource as a "component" inside reviewable "change sets" — so that engineers and AI agents can discover, simulate, and safely apply changes to production. It works alongside Terraform, Pulumi, and GitOps and can be adopted incrementally. System Initiative exposes a workspace-scoped Public API (the "luminork" server) with bearer-token auth, first-party Python and JavaScript/TypeScript SDKs, and a first-party Model Context Protocol (MCP) server so agents can model and automate infrastructure programmatically. Backed by Amplify Partners and Battery Ventures.
image: https://github.com/systeminit.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 20 tools listed.
  name: System Initiative MCP Server
  slug: system-initiative
modified: '2026-07-21'
name: System Initiative
nav: Providers
network: true
overview: 'System Initiative is listed with 1 API on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Developer Tools, Infrastructure Automation, DevOps, and Infrastructure as Code.


  System Initiative''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, authentication, and 20 more developer resources.'
random_paper: 0
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    - against: base
      contribution: 4.05
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 24.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 40.1
    discoverability: 73.2
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 65.0
  previous_composite: 27.6
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: System Initiative Authentication
  slug: system-initiative-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: System Initiative Domain Security
  slug: system-initiative-domain-security
  summary_line: no transport/DNS hardening detected
skill_count: 2
skills:
- name: Discover existing infrastructure and import it
  slug: system-initiative-discover-and-import
  url: https://artifacts.apis.io/system-initiative/skills/system-initiative-discover-and-import.md
- name: Model infrastructure and apply a change set
  slug: system-initiative-model-and-apply
  url: https://artifacts.apis.io/system-initiative/skills/system-initiative-model-and-apply.md
slug: system-initiative
tags:
- Company
- Developer Tools
- Infrastructure Automation
- DevOps
- Infrastructure as Code
- AI Agents
- Cloud
- MCP
website: https://www.systeminit.com/
---
