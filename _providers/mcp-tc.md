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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MCP Agentic Access
  operation_count: 13
  slug: mcp-tc-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.tc
  baseurl_source: declared
  description: 'mcp.tc''s own formats: search index, listing JSON and Markdown, change feeds.'
  name: MCP Directory API
  slug: mcp-tc-directory-api
- baseURL: https://mcp.tc
  baseurl_source: declared
  description: MCP-Registry-compatible read API (official openapi v0.1).
  name: MCP Registry API
  slug: mcp-tc-registry-api
- baseURL: https://mcp.tc
  baseurl_source: declared
  description: Suggest a server for the directory from a script, then follow its status.
  name: MCP Submit API
  slug: mcp-tc-submit-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/mcp-tc/agentic-access/mcp-tc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcp-tc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mcp-tc/rules/mcp-tc-rules.yml
  title: ''
  type: Spectral
  url: rules/mcp-tc-rules.yml
- group: design
  href: https://artifacts.apis.io/mcp-tc/json-ld/mcp-tc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcp-tc-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcp-tc/vocabulary/mcp-tc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcp-tc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mcp-tc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcp-tc/data-model/mcp-tc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcp-tc-data-model.yml
- group: build
  href: https://artifacts.apis.io/mcp-tc/cli/mcp-tc-cli.yml
  title: ''
  type: CLI
  url: cli/mcp-tc-cli.yml
- group: operate
  href: https://artifacts.apis.io/mcp-tc/changelog/mcp-tc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mcp-tc-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mcp-tc/authentication/mcp-tc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcp-tc-authentication.yml
- group: operate
  href: https://artifacts.apis.io/mcp-tc/lifecycle/mcp-tc-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mcp-tc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mcp-tc/lifecycle/mcp-tc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mcp-tc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mcp-tc/errors/mcp-tc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcp-tc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcp-tc/conformance/mcp-tc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcp-tc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcp-tc/llms/mcp-tc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcp-tc-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcp-tc/mcp/mcp-tc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcp-tc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mcp-tc/well-known/mcp-tc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcp-tc-security.txt
- group: agent
  href: https://artifacts.apis.io/mcp-tc/well-known/mcp-tc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcp-tc-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcp-tc/hosts/mcp-tc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-tc-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcp-tc/vendors/mcp-tc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcp-tc-vendors.yml
- group: build
  href: https://artifacts.apis.io/mcp-tc/packages/mcp-tc-packages.yml
  title: ''
  type: SDKs
  url: packages/mcp-tc-packages.yml
- group: build
  href: https://artifacts.apis.io/mcp-tc/packages/mcp-tc-packages.yml
  title: ''
  type: Packages
  url: packages/mcp-tc-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp.tc/terms
- group: auth
  title: ''
  type: Security
  url: https://mcp.tc/c/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp.tc/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mcptc
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.tc/docs
- group: company
  title: ''
  type: Blog
  url: https://mcp.tc/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.tc/i/ezoic-setup-assistant
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.tc/docs/api
- group: auth
  href: https://artifacts.apis.io/mcp-tc/security/mcp-tc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcp-tc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcp-tc/security/mcp-tc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-tc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp.tc/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mcp.tc/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MCP is a directory of Model Context Protocol (MCP) servers, providing a searchable list of AI tool integrations such as Claude, ChatGPT, Cursor, and VS Code extensions. It lists over 1,500 servers, each with detailed pages describing capabilities, setup commands, and sign‑in requirements. The service is run by Marco Costantino in Italy and does not host, audit, or vouch for the listed servers. Users can submit servers without an account, and the platform offers Markdown outputs for machine consumption, a CLI, and a blog for updates.
image: https://mcp.tc/og/default.png?v=238e069f
json_schemas:
- name: IndexEntry
  property_count: 10
  slug: mcp-tc-index-entry
- name: ListingJson
  property_count: 20
  slug: mcp-tc-listing-json
- name: SubmissionStatus
  property_count: 7
  slug: mcp-tc-submission-status
- name: SubmitAccepted
  property_count: 7
  slug: mcp-tc-submit-accepted
- name: SubmitDuplicate
  property_count: 3
  slug: mcp-tc-submit-duplicate
- name: SubmitRequest
  property_count: 3
  slug: mcp-tc-submit-request
jsonld:
- class_count: 19
  name: Mcp Tc Context
  property_count: 75
  slug: mcp-tc-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tc.
  name: MCP MCP Server
  slug: mcp-tc-mcp-yml
modified: '2026-11-18'
name: MCP
nav: Providers
network: true
overview: 'MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Directory API, Registry API, and Submit API. Tagged areas include Directory, Artificial Intelligence, Tools, Open Source, and Community.


  The MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCP''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, getting-started guide, API reference, and 26 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: MCP API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: mcp-tc-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.26
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 35.7
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcp-tc/mcp-tc-2026-12-08T230422.png
security:
- kind: authentication
  name: MCP Authentication
  slug: mcp-tc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MCP Domain Security
  slug: mcp-tc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MCP Vulnerability Disclosure
  slug: mcp-tc-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-health
  slug: mcp-tc-get-health
  url: https://artifacts.apis.io/mcp-tc/skills/mcp-tc-get-health.md
slug: mcp-tc
tags:
- Directory
- Artificial Intelligence
- Tools
- Open Source
- Community
website: https://mcp.tc/
---
