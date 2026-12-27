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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://hub.fixyourdocs.io
  baseurl_source: declared
  description: 'The FixYourDocs Hub implements the Docs Feedback Protocol v0 transport: a public, anonymous, rate-limited POST /v1/reports endpoint that accepts a structured JSON report about a documentation page, de'
  name: FixYourDocs Hub API
  slug: docs-feedback-hub-api
artifact_total: 11
common:
- group: build
  href: https://artifacts.apis.io/fixyourdocs-io/integrations/fixyourdocs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fixyourdocs-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/fixyourdocs-io/rate-limits/fixyourdocs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fixyourdocs-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fixyourdocs-io/rules/fixyourdocs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fixyourdocs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fixyourdocs-io/vocabulary/fixyourdocs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixyourdocs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fixyourdocs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/fixyourdocs-io/cli/fixyourdocs-io-cli.yml
  title: ''
  type: CLI
  url: cli/fixyourdocs-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/fixyourdocs-io/changelog/fixyourdocs-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fixyourdocs-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fixyourdocs-io/conventions/fixyourdocs-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fixyourdocs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixyourdocs-io/conventions/fixyourdocs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fixyourdocs-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fixyourdocs-io/sandbox/fixyourdocs-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fixyourdocs-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fixyourdocs-io/security/fixyourdocs-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fixyourdocs-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixyourdocs-io/authentication/fixyourdocs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixyourdocs-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fixyourdocs-io/lifecycle/fixyourdocs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fixyourdocs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fixyourdocs-io/errors/fixyourdocs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixyourdocs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixyourdocs-io/conformance/fixyourdocs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixyourdocs-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/fixyourdocs-io/overlays/fixyourdocs-io-hub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fixyourdocs-io-hub-overlay.yaml
- group: build
  href: https://artifacts.apis.io/fixyourdocs-io/mcp/fixyourdocs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fixyourdocs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fixyourdocs-io/mcp/fixyourdocs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fixyourdocs-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fixyourdocs-io/well-known/fixyourdocs-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixyourdocs-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fixyourdocs-io/well-known/fixyourdocs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixyourdocs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixyourdocs-io/hosts/fixyourdocs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fixyourdocs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixyourdocs-io/vendors/fixyourdocs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fixyourdocs-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fixyourdocs-io/packages/fixyourdocs-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fixyourdocs-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fixyourdocs-io/packages/fixyourdocs-io-packages.yml
  title: ''
  type: Packages
  url: packages/fixyourdocs-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fixyourdocs-io/security/fixyourdocs-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fixyourdocs-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixyourdocs-io/security/fixyourdocs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixyourdocs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixyourdocs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fixyourdocs.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fixyourdocs.io/v0/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fixyourdocs
- group: start
  title: ''
  type: SignUp
  url: https://fixyourdocs.io/signup
- group: start
  title: ''
  type: Login
  url: https://fixyourdocs.io/signin
- group: operate
  title: ''
  type: Support
  url: https://github.com/fixyourdocs/fixyourdocs/issues/new
- group: docs
  title: ''
  type: Specification
  url: https://docsfeedback.org/
created: '2026-12-25'
description: FixYourDocs runs the Hub for the Docs Feedback Protocol, an open, minimal standard that lets AI agents (or humans) file structured reports about broken, incorrect, outdated, missing or unclear documentation pages. Agents submit a report to a single public endpoint, the Hub matches the doc URL to a maintainer who has verified ownership of that docs domain, and it opens a GitHub Issue in the maintainer's repo. FixYourDocs ships reference TypeScript and Python SDKs, a CLI, an AGENTS.md snippet and a stdio MCP server exposing a file_doc_feedback tool.
json_schemas:
- name: Docs Feedback Report
  property_count: 10
  slug: fixyourdocs-io-report
- name: Docs Feedback well-known document
  property_count: 8
  slug: fixyourdocs-io-well-known
layout: provider
mcp_servers:
- description: MCP server; 1 tool listed.
  name: FixYourDocs MCP server
  slug: fixyourdocs-mcp-server
modified: '2026-12-25'
name: FixYourDocs
nav: Providers
network: true
overview: 'FixYourDocs is listed with 1 API on the [APIs.io](https://apis.io/) network: Hub API. Tagged areas include Company, Documentation, AI Agents, Developer Tools, and Feedback.


  The FixYourDocs catalog on APIs.io includes 1 Spectral governance ruleset.


  FixYourDocs'' developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, signup flow, and 27 more developer resources.'
plans:
- name: FixYourDocs Plans Pricing
  plan_count: 0
  slug: fixyourdocs-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: FixYourDocs Rate Limits
  slug: fixyourdocs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: FixYourDocs API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: fixyourdocs-io-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 37.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.74
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 8.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 18.9
    developer_ergonomics: 69.2
    discoverability: 61.7
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FixYourDocs Authentication
  slug: fixyourdocs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FixYourDocs Domain Security
  slug: fixyourdocs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FixYourDocs Vulnerability Disclosure
  slug: fixyourdocs-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: file-doc-feedback
  slug: fixyourdocs-io-file-doc-feedback
  url: https://artifacts.apis.io/fixyourdocs-io/skills/fixyourdocs-io-file-doc-feedback.md
slug: fixyourdocs-io
tags:
- Company
- Documentation
- AI Agents
- Developer Tools
- Feedback
- MCP
- Open Standard
- GitHub
website: https://fixyourdocs.io/
---
