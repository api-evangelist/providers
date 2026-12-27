---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 3
  name: Diversion Agentic Access
  operation_count: 72
  slug: diversion-agentic-access
  summary_line: 72 operations · 38 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Analytics API from Diversion, for analytics.
  name: Diversion Analytics API
  slug: diversion-analytics-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Authentication API from Diversion, for authentication.
  name: Diversion Authentication API
  slug: diversion-authentication-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Collaborators API from Diversion, for collaborators.
  name: Diversion Collaborators API
  slug: diversion-collaborators-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Debug API from Diversion, for debug.
  name: Diversion Debug API
  slug: diversion-debug-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The File Mutation API from Diversion, for file mutation.
  name: Diversion File Mutation API
  slug: diversion-file-mutation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Github App Integration API from Diversion, for github app integration.
  name: Diversion Github App Integration API
  slug: diversion-github-app-integration-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Branch Manipulation API from Diversion, for repository branch manipulation.
  name: Diversion Repository Branch Manipulation API
  slug: diversion-repository-branch-manipulation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Commit Manipulation API from Diversion, for repository commit manipulation.
  name: Diversion Repository Commit Manipulation API
  slug: diversion-repository-commit-manipulation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Content Comparison API from Diversion, for repository content comparison.
  name: Diversion Repository Content Comparison API
  slug: diversion-repository-content-comparison-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Management API from Diversion, for repository management.
  name: Diversion Repository Management API
  slug: diversion-repository-management-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Manipulation API from Diversion, for repository manipulation.
  name: Diversion Repository Manipulation API
  slug: diversion-repository-manipulation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Merge Manipulation API from Diversion, for repository merge manipulation.
  name: Diversion Repository Merge Manipulation API
  slug: diversion-repository-merge-manipulation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Shelves Manipulation API from Diversion, for repository shelves manipulation.
  name: Diversion Repository Shelves Manipulation API
  slug: diversion-repository-shelves-manipulation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Tag Manipulation API from Diversion, for repository tag manipulation.
  name: Diversion Repository Tag Manipulation API
  slug: diversion-repository-tag-manipulation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Repository Workspace Manipulation API from Diversion, for repository workspace manipulation.
  name: Diversion Repository Workspace Manipulation API
  slug: diversion-repository-workspace-manipulation-api
- baseURL: https://api.diversion.dev/v0
  baseurl_source: declared
  description: The Support API from Diversion, for support.
  name: Diversion Support API
  slug: diversion-support-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/diversion/agentic-access/diversion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/diversion-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/diversion/rules/diversion-rules.yml
  title: ''
  type: Spectral
  url: rules/diversion-rules.yml
- group: design
  href: https://artifacts.apis.io/diversion/json-ld/diversion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/diversion-context.jsonld
- group: design
  href: https://artifacts.apis.io/diversion/vocabulary/diversion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/diversion-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/diversion/conformance/diversion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diversion-conformance.yml
- group: auth
  href: https://artifacts.apis.io/diversion/scopes/diversion-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/diversion-scopes.yml
- group: auth
  href: https://artifacts.apis.io/diversion/authentication/diversion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diversion-authentication.yml
- group: design
  href: https://artifacts.apis.io/diversion/data-model/diversion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diversion-data-model.yml
- group: design
  href: https://artifacts.apis.io/diversion/errors/diversion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/diversion-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/diversion/llms/diversion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diversion-llms.txt
- group: other
  href: https://artifacts.apis.io/diversion/a2a/diversion-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/diversion-a2a.yml
- group: build
  href: https://artifacts.apis.io/diversion/mcp/diversion-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/diversion-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/diversion/mcp/diversion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/diversion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/diversion/well-known/diversion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diversion-well-known.yml
- group: other
  href: https://artifacts.apis.io/diversion/hosts/diversion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diversion-hosts.yml
- group: other
  href: https://artifacts.apis.io/diversion/vendors/diversion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diversion-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.diversion.dev/news/diversion-partners-with-cg-pro
- group: company
  title: ''
  type: Website
  url: https://www.diversion.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.diversion.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.diversion.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.diversion.dev/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.diversion.dev/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.diversion.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.diversion.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.diversion.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.diversion.dev/support
- group: operate
  title: ''
  type: Contact
  url: https://www.diversion.dev/contact-us
- group: auth
  title: ''
  type: Security
  url: https://www.diversion.dev/security-hub
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.diversion.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.diversion.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diversion.dev/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DiversionCompany
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/diversion_hq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diversion-company-inc/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/9UtVyDkPS2
- group: auth
  href: https://artifacts.apis.io/diversion/security/diversion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diversion-domain-security.yml
created: '2026-12-15'
description: Diversion builds scalable, cloud-native version control for game development, Unreal Engine, Unity, 3D and AI workloads, positioned as a modern alternative to Perforce, Git and SVN. It offers a desktop app, CLI, bi-directional GitHub mirroring, webhooks and a public REST API for managing repositories, branches, commits, workspaces and webhooks programmatically. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/65a692daff091fd7cd094903/6a2e99e0ba9edcf2efbdbfba_og_home-page.jpg
json_schemas:
- name: FileEntry
  property_count: 6
  slug: diversion-file-entry
- name: PresignedUploadUrl
  property_count: 2
  slug: diversion-presigned-upload-url
- name: Repo
  property_count: 9
  slug: diversion-repo
- name: Shelf
  property_count: 4
  slug: diversion-shelf
- name: WorkspaceStatus
  property_count: 5
  slug: diversion-workspace-status
- name: WorkspaceUpdates
  property_count: 5
  slug: diversion-workspace-updates
jsonld:
- class_count: 44
  name: Diversion Context
  property_count: 82
  slug: diversion-context
layout: provider
mcp_servers:
- description: Hosted, read-only documentation MCP server for docs.diversion.dev (served by the Mintlify docs platform; the docs site config carries the WEB_MCP entitlement as ENABLED). It searches and reads Diversi
  name: Diversion Documentation MCP Server
  slug: diversion-documentation-mcp-server
modified: '2026-12-15'
name: Diversion
nav: Providers
network: true
overview: 'Diversion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Analytics API, Authentication API, Collaborators API, and 13 more. Tagged areas include Company, Version Control, Game Development, Developer Tools, and Unreal Engine.


  The Diversion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Diversion''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, engineering blog, pricing, and 29 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Diversion API Rules
  rule_count: 44
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 5
  slug: diversion-rules
scopes:
- name: Diversion Scopes
  scope_count: 3
  slug: diversion-scopes
  summary_line: 3 scopes · implicit
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 15.1
      score: 41.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.1
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 55.8
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Diversion Authentication
  slug: diversion-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Diversion Domain Security
  slug: diversion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: diversion
  slug: diversion
slug: diversion
tags:
- Company
- Version Control
- Game Development
- Developer Tools
- Unreal Engine
- Unity
- Cloud
website: https://www.diversion.dev/
---
