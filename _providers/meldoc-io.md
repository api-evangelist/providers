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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.meldoc.io
  baseurl_source: declared
  description: 'The Meldoc REST API reads the document tree of a project, fetches single documents or batches with hash-based delta sync, pulls incremental changes by cursor, pushes, archives, unarchives and deletes '
  name: Meldoc REST API
  slug: meldoc-io-api
- description: The official Meldoc MCP server, a hosted Streamable HTTP endpoint that lets AI assistants search, read, create, update and audit documentation, manage comments, custom fields, glossary terms and proje
  name: Meldoc MCP Server
  slug: meldoc-io-mcp
artifact_total: 15
asyncapis:
- description: ''
  name: Meldoc Io Webhooks
  slug: meldoc-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/meldoc-io/rate-limits/meldoc-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meldoc-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meldoc-io/plans/meldoc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meldoc-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/rules/meldoc-io-rules.yml
  title: ''
  type: Spectral
  url: rules/meldoc-io-rules.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/json-ld/meldoc-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meldoc-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/meldoc-io/vocabulary/meldoc-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meldoc-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/meldoc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/asyncapi/meldoc-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/meldoc-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/data-model/meldoc-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meldoc-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/meldoc-io/cli/meldoc-io-cli.yml
  title: ''
  type: CLI
  url: cli/meldoc-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/meldoc-io/changelog/meldoc-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meldoc-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/conventions/meldoc-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/meldoc-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/conventions/meldoc-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meldoc-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/meldoc-io/authentication/meldoc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meldoc-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meldoc-io/scopes/meldoc-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meldoc-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/lifecycle/meldoc-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meldoc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/errors/meldoc-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meldoc-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meldoc-io/conformance/meldoc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meldoc-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meldoc-io/llms/meldoc-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meldoc-io-llms.txt
- group: build
  href: https://artifacts.apis.io/meldoc-io/mcp/meldoc-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/meldoc-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/meldoc-io/mcp/meldoc-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meldoc-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meldoc-io/well-known/meldoc-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meldoc-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/meldoc-io/hosts/meldoc-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meldoc-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/meldoc-io/integrations/meldoc-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/meldoc-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/meldoc-io/vendors/meldoc-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meldoc-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/meldoc-io/packages/meldoc-io-packages.yml
  title: ''
  type: SDKs
  url: packages/meldoc-io-packages.yml
- group: build
  href: https://artifacts.apis.io/meldoc-io/packages/meldoc-io-packages.yml
  title: ''
  type: Packages
  url: packages/meldoc-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://meldoc.io/
- group: auth
  href: https://artifacts.apis.io/meldoc-io/security/meldoc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meldoc-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://meldoc.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://meldoc.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://meldoc.io/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://meldoc.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://meldoc.io/changelog/
- group: operate
  title: ''
  type: Roadmap
  url: https://meldoc.io/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://meldoc.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.meldoc.io/start?plan=free
- group: start
  title: ''
  type: Login
  url: https://app.meldoc.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meldoc.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meldoc.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://meldoc.io/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meldoc-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://meldoc.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://meldoc.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://meldoc.io/privacy
created: '2026-12-25'
description: Meldoc is a docs-as-code documentation platform for engineering teams, operated from the Czech Republic. Documentation lives as .meldoc.md files in a Git repository or in the browser editor, kept in step through two-way GitHub and GitLab sync, with documentation review that flags sentences a merged pull request made untrue. It exposes the documentation to developers and AI agents through a REST API at api.meldoc.io, a hosted remote MCP server with OAuth sign-in, a stdio proxy package, the meldoc command-line tool, signed webhooks, and an llms.txt index. Pricing is per workspace rather than per seat, with a Free plan and a Pro plan.
image: https://meldoc.io/images/og-e4ab427355.png
jsonld:
- class_count: 4
  name: Meldoc Io Context
  property_count: 15
  slug: meldoc-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.meldoc.io over streamable HTTP requiring OAuth; 42 tools listed.
  name: Meldoc MCP Server
  slug: io-meldoc-mcp
modified: '2026-12-25'
name: Meldoc
nav: Providers
network: true
overview: 'Meldoc is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Documentation, Docs as Code, Knowledge Management, and MCP.


  The Meldoc catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Meldoc''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 37 more developer resources.'
plans:
- name: Meldoc Plans Pricing
  plan_count: 2
  slug: meldoc-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Meldoc Rate Limits
  slug: meldoc-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Meldoc API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: meldoc-io-rules
scopes:
- name: Meldoc Scopes
  scope_count: 4
  slug: meldoc-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 50.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.46
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 20.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 25.7
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 59.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Meldoc Authentication
  slug: meldoc-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Meldoc Domain Security
  slug: meldoc-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: meldoc-io-archive-documents
  slug: meldoc-io-archive-documents
  url: https://artifacts.apis.io/meldoc-io/skills/meldoc-io-archive-documents.md
- name: meldoc-format
  slug: meldoc-io-meldoc-format
  url: https://artifacts.apis.io/meldoc-io/skills/meldoc-io-meldoc-format.md
- name: meldoc-writing
  slug: meldoc-io-meldoc-writing
  url: https://artifacts.apis.io/meldoc-io/skills/meldoc-io-meldoc-writing.md
- name: meldoc-io-sync-documents
  slug: meldoc-io-sync-documents
  url: https://artifacts.apis.io/meldoc-io/skills/meldoc-io-sync-documents.md
slug: meldoc-io
tags:
- Company
- Documentation
- Docs as Code
- Knowledge Management
- MCP
- Version Control
- Developer Tools
- Technical Writing
website: https://meldoc.io/
---
