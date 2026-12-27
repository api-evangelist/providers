---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Basalt Agentic Access
  operation_count: 16
  slug: basaltarch-io-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- description: 'A remote, OAuth-protected Model Context Protocol server that lets Claude, ChatGPT, Gemini, VS Code, Cursor and other MCP clients generate architecture diagrams, import a GitHub repository, refine and '
  name: Basalt MCP Connector
  slug: basalt-mcp-connector
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Generate API from Basalt, for generate.
  name: Basalt Generate API
  slug: basaltarch-io-generate-api
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Generate From Repo API from Basalt, for generate from repo.
  name: Basalt Generate From Repo API
  slug: basaltarch-io-generate-from-repo-api
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Github API from Basalt, for github.
  name: Basalt GitHub API
  slug: basaltarch-io-github-api
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Health API from Basalt, for health.
  name: Basalt Health API
  slug: basaltarch-io-health-api
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Public API from Basalt, for public.
  name: Basalt Public API
  slug: basaltarch-io-public-api
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Redeem API from Basalt, for redeem.
  name: Basalt Redeem API
  slug: basaltarch-io-redeem-api
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Refine API from Basalt, for refine.
  name: Basalt Refine API
  slug: basaltarch-io-refine-api
- baseURL: https://api.basaltarch.io
  baseurl_source: declared
  description: The Validate API from Basalt, for validate.
  name: Basalt Validate API
  slug: basaltarch-io-validate-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/basaltarch-io/agentic-access/basaltarch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/basaltarch-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/basaltarch-io/plans/basaltarch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/basaltarch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/basaltarch-io/rules/basaltarch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/basaltarch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/basaltarch-io/json-ld/basaltarch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/basaltarch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/basaltarch-io/vocabulary/basaltarch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/basaltarch-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/basaltarch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/basaltarch-io/data-model/basaltarch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/basaltarch-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/basaltarch-io/changelog/basaltarch-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/basaltarch-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/basaltarch-io/conventions/basaltarch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/basaltarch-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/basaltarch-io/lifecycle/basaltarch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/basaltarch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/basaltarch-io/errors/basaltarch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/basaltarch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/basaltarch-io/conformance/basaltarch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/basaltarch-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/basaltarch-io/overlays/basaltarch-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/basaltarch-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/basaltarch-io/mcp/basaltarch-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/basaltarch-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/basaltarch-io/mcp/basaltarch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/basaltarch-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/basaltarch-io/well-known/basaltarch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/basaltarch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/basaltarch-io/hosts/basaltarch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/basaltarch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/basaltarch-io/integrations/basaltarch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/basaltarch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/basaltarch-io/vendors/basaltarch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/basaltarch-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/basaltarch-io/authentication/basaltarch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/basaltarch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/basaltarch-io/security/basaltarch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basaltarch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://basaltarch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://basaltarch.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://basaltarch.io/dsl
- group: operate
  title: ''
  type: ChangeLog
  url: https://basaltarch.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://basaltarch.io/pricing
- group: start
  title: ''
  type: Login
  url: https://basaltarch.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://basaltarch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://basaltarch.io/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://api.basaltarch.io/docs
- group: company
  title: ''
  type: About
  url: https://basaltarch.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://basaltarch.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://basaltarch.io/privacy
created: '2026-12-24'
description: Basalt is an AI-assisted architecture-diagramming service for cloud, OT and industrial control systems. Engineers describe a system in plain language or in the Basalt DSL and get a diagram that is validated against frameworks such as ISA/IEC 62443, the Purdue model / ISA-95 and NIST SP 800-82. Basalt offers a GitHub connector that keeps diagrams as versioned DSL files in repositories, and a remote Model Context Protocol (MCP) connector at api.basaltarch.io/mcp that lets AI assistants generate, refine, validate and share diagrams.
image: https://basaltarch.io/brand/basalt-mark.png
json_schemas:
- name: GitHubCommitIn
  property_count: 7
  slug: basaltarch-io-git-hub-commit-in
- name: GitHubCreateRepoIn
  property_count: 7
  slug: basaltarch-io-git-hub-create-repo-in
- name: GitHubCreateRepoOut
  property_count: 5
  slug: basaltarch-io-git-hub-create-repo-out
- name: GitHubRepo
  property_count: 4
  slug: basaltarch-io-git-hub-repo
- name: GitHubSaveIn
  property_count: 6
  slug: basaltarch-io-git-hub-save-in
- name: RepoGenerateRequest
  property_count: 4
  slug: basaltarch-io-repo-generate-request
jsonld:
- class_count: 20
  name: Basaltarch Io Context
  property_count: 37
  slug: basaltarch-io-context
layout: provider
mcp_servers:
- description: Basalt's remote MCP server ("MCP connector, beta") for generating, refining, validating, saving and sharing architecture diagrams from AI assistants.
  name: Basalt MCP Connector
  slug: basalt-mcp-connector
modified: '2026-12-24'
name: Basalt
nav: Providers
network: true
overview: 'Basalt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Generate API, Generate From Repo API, GitHub API, and 6 more. Tagged areas include Artificial Intelligence, System Architecture, Compliance, Diagramming, and Industrial Control.


  The Basalt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Basalt''s developer surface includes changelog, authentication, documentation, pricing, API reference, and 28 more developer resources.'
plans:
- name: Basalt Plans Pricing
  plan_count: 3
  slug: basaltarch-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Basalt Rate Limits
  slug: basaltarch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Basalt API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 3
  slug: basaltarch-io-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.85
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 29.7
    discoverability: 68.3
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Basalt Authentication
  slug: basaltarch-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Basalt Domain Security
  slug: basaltarch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: generate-validated-diagram
  slug: basaltarch-io-generate-validated-diagram
  url: https://artifacts.apis.io/basaltarch-io/skills/basaltarch-io-generate-validated-diagram.md
- name: repo-to-diagram-in-github
  slug: basaltarch-io-repo-to-diagram-in-github
  url: https://artifacts.apis.io/basaltarch-io/skills/basaltarch-io-repo-to-diagram-in-github.md
slug: basaltarch-io
tags:
- Artificial Intelligence
- System Architecture
- Compliance
- Diagramming
- Industrial Control
website: https://basaltarch.io/
---
