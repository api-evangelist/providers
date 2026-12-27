---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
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
  score: 47.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.tilo.sh
  baseurl_source: declared
  description: 'The Tilo /v1 HTTP API: list and read a workspace''s resources, run their typed actions, follow, cancel and undo invocations, stream workspace events, upload and fetch files by content reference, run ti'
  name: Tilo API
  slug: tilo-api
- description: 'Tilo''s hosted remote MCP server: one endpoint for the account and one per workspace, exposing tools to list, read, find, link, run and watch a workspace''s resources and actions and to run tilolang pro'
  name: Tilo MCP Server
  slug: tilo-mcp-server
- baseURL: https://apps.tilo.so
  baseurl_source: declared
  description: 'The Tilo App Registry REST API, publicly reachable at apps.tilo.so: a semi-federated, signed catalogue of .tapp app bundles and bot programs that clients browse, install and update from. Read routes s'
  name: Tilo App Registry
  slug: tilo-app-registry
artifact_total: 19
common:
- group: design
  href: https://artifacts.apis.io/tilo/rules/tilo-rules.yml
  title: ''
  type: Spectral
  url: rules/tilo-rules.yml
- group: design
  href: https://artifacts.apis.io/tilo/json-ld/tilo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tilo-context.jsonld
- group: design
  href: https://artifacts.apis.io/tilo/vocabulary/tilo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tilo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tilo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tilo/data-model/tilo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tilo-data-model.yml
- group: build
  href: https://artifacts.apis.io/tilo/cli/tilo-cli.yml
  title: ''
  type: CLI
  url: cli/tilo-cli.yml
- group: design
  href: https://artifacts.apis.io/tilo/conventions/tilo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tilo-conventions.yml
- group: design
  href: https://artifacts.apis.io/tilo/conventions/tilo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tilo-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://code.tilo.so/tilo/tilo/src/branch/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/tilo/authentication/tilo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tilo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tilo/scopes/tilo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tilo-scopes.yml
- group: design
  href: https://artifacts.apis.io/tilo/lifecycle/tilo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tilo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tilo/errors/tilo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tilo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tilo/conformance/tilo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tilo-conformance.yml
- group: build
  href: https://artifacts.apis.io/tilo/mcp/tilo-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tilo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tilo/mcp/tilo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tilo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tilo/well-known/tilo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tilo-security.txt
- group: auth
  href: https://artifacts.apis.io/tilo/well-known/tilo-docs-tilo-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tilo-docs-tilo-sh-security.txt
- group: auth
  href: https://artifacts.apis.io/tilo/well-known/tilo-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tilo-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/tilo/well-known/tilo-code-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tilo-code-security.txt
- group: auth
  href: https://artifacts.apis.io/tilo/well-known/tilo-apps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tilo-apps-security.txt
- group: auth
  href: https://artifacts.apis.io/tilo/well-known/tilo-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tilo-api-security.txt
- group: agent
  href: https://artifacts.apis.io/tilo/well-known/tilo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tilo-well-known.yml
- group: other
  href: https://artifacts.apis.io/tilo/hosts/tilo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tilo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tilo/vendors/tilo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tilo-vendors.yml
- group: build
  href: https://artifacts.apis.io/tilo/packages/tilo-packages.yml
  title: ''
  type: SDKs
  url: packages/tilo-packages.yml
- group: build
  href: https://artifacts.apis.io/tilo/packages/tilo-packages.yml
  title: ''
  type: Packages
  url: packages/tilo-packages.yml
- group: company
  title: ''
  type: Website
  url: https://tilo.so/
- group: auth
  href: https://artifacts.apis.io/tilo/security/tilo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tilo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tilo/security/tilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tilo-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tilo.so/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tilo.sh/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tilo.sh/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://tilo.so/blog
- group: build
  title: ''
  type: SourceCode
  url: https://code.tilo.so/tilo/tilo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tilo-os
- group: operate
  title: ''
  type: Support
  url: https://code.tilo.so/tilo/tilo/issues
- group: company
  title: ''
  type: About
  url: https://tilo.so/about/
- group: other
  title: ''
  type: ExitAssistance
  url: https://docs.tilo.sh/docs/data-portability/
created: '2026-12-24'
description: Tilo (styled tilo) builds Tilo OS, an open-source (AGPL-3.0), AI-native Linux operating system and hosted workspace service where AI agents and people share one computer and work in the same live, collaborative apps. Every app publishes typed resources and actions that people press as buttons and agents call, every change lands in history and can be undone, and the same model is exposed through a remote MCP server (OAuth), a /v1 REST API at api.tilo.sh, Python and TypeScript SDKs (tilo-sdk), the tilo CLI, the tilolang scripting language, Rust crates for building apps, and a signed, self-hostable app registry at apps.tilo.so. Backed by Y Combinator.
image: https://tilo.so/social.png
json_schemas:
- name: GetMetricsResponse
  property_count: 4
  slug: tilo-get-metrics-response
- name: GetRegistryResponse
  property_count: 3
  slug: tilo-get-registry-response
- name: PostEntriesRequest
  property_count: 5
  slug: tilo-post-entries-request
- name: PostEntriesResponse
  property_count: 2
  slug: tilo-post-entries-response
- name: PostPublishersApplicationsRequest
  property_count: 5
  slug: tilo-post-publishers-applications-request
- name: PostPublishersApplicationsResponse
  property_count: 2
  slug: tilo-post-publishers-applications-response
jsonld:
- class_count: 7
  name: Tilo Context
  property_count: 20
  slug: tilo-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tilo.sh requiring OAuth; 8 tools listed.
  name: Tilo MCP Server
  slug: tilo-mcp-server
modified: '2026-12-24'
name: Tilo
nav: Providers
network: true
overview: 'Tilo is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including App Registry, and 2 more. Tagged areas include Company, Operating System, AI Agents, MCP, and Collaboration.


  The Tilo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tilo''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, support, and 33 more developer resources.'
plans:
- name: Tilo Plans Pricing
  plan_count: 0
  slug: tilo-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Tilo Rate Limits
  slug: tilo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Tilo API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: tilo-rules
scopes:
- name: Tilo Scopes
  scope_count: 1
  slug: tilo-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 32.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 27.3
    developer_ergonomics: 57.6
    discoverability: 83.3
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tilo Authentication
  slug: tilo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Tilo Domain Security
  slug: tilo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tilo Vulnerability Disclosure
  slug: tilo-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: tilo-create-and-list-entries
  slug: tilo-create-and-list-entries
  url: https://artifacts.apis.io/tilo/skills/tilo-create-and-list-entries.md
slug: tilo
tags:
- Company
- Operating System
- AI Agents
- MCP
- Collaboration
- Open Source
- Developer Tools
- Workspace
- Linux
website: https://tilo.so/
---
