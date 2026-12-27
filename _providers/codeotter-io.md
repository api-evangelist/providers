---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_card: flavored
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Model Context Protocol server for CodeOtter reviews. Local mode runs over stdio from the codeotter npm package (npx -y codeotter mcp) and reviews the repository it is started in; server mode is statel
  name: CodeOtter MCP Server
  slug: codeotter-mcp-server
- baseURL: https://{your-codeotter}
  baseurl_source: declared
  description: HTTP endpoints served by a self-hosted CodeOtter web app, as documented in the CodeOtter docs - the review-next queue, analytics, on-demand CI triage, inline review suggestions, audit log export and g
  name: CodeOtter Self-Hosted Server HTTP Endpoints
  slug: codeotter-server-http-api
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/codeotter-io/integrations/codeotter-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/codeotter-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/codeotter-io/plans/codeotter-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeotter-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codeotter-io/rules/codeotter-io-rules.yml
  title: ''
  type: Spectral
  url: rules/codeotter-io-rules.yml
- group: design
  href: https://artifacts.apis.io/codeotter-io/vocabulary/codeotter-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codeotter-io-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/codeotter-io/cli/codeotter-io-cli.yml
  title: ''
  type: CLI
  url: cli/codeotter-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/codeotter-io/changelog/codeotter-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codeotter-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/codeotter-io/conventions/codeotter-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codeotter-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codeotter-io/authentication/codeotter-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeotter-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/codeotter-io/lifecycle/codeotter-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codeotter-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codeotter-io/conformance/codeotter-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codeotter-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codeotter-io/llms/codeotter-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeotter-io-llms.txt
- group: other
  href: https://artifacts.apis.io/codeotter-io/a2a/codeotter-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/codeotter-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/codeotter-io/mcp/codeotter-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/codeotter-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codeotter-io/mcp/codeotter-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codeotter-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codeotter-io/well-known/codeotter-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeotter-io-security.txt
- group: agent
  href: https://artifacts.apis.io/codeotter-io/well-known/codeotter-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codeotter-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/codeotter-io/hosts/codeotter-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/codeotter-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/codeotter-io/vendors/codeotter-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/codeotter-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/codeotter-io/packages/codeotter-io-packages.yml
  title: ''
  type: SDKs
  url: packages/codeotter-io-packages.yml
- group: build
  href: https://artifacts.apis.io/codeotter-io/packages/codeotter-io-packages.yml
  title: ''
  type: Packages
  url: packages/codeotter-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://codeotter.io/security/
- group: auth
  href: https://artifacts.apis.io/codeotter-io/security/codeotter-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codeotter-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codeotter-io/security/codeotter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeotter-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codeotter.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codeotter.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codeotter.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://codeotter.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://codeotter.io/releases/
- group: commercial
  title: ''
  type: Pricing
  url: https://codeotter.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codeotter.io/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codeotter.io/legal/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dharmeshgurnani
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dharmeshgurnani/CodeOtter
- group: operate
  title: ''
  type: Support
  url: https://github.com/dharmeshgurnani/CodeOtter/issues
- group: build
  title: ''
  type: Integrations
  url: https://codeotter.io/integrations/
- group: commercial
  title: ''
  type: License
  url: https://github.com/dharmeshgurnani/CodeOtter/blob/main/LICENSE
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://codeotter.io/legal/privacy/
created: '2026-12-24'
description: CodeOtter is an open-source (AGPL-3.0), self-hosted AI pull request reviewer. A dual engine pairs a language model that writes the review with a decision model ("System One") that returns calibrated 0-100 gauges and binary merge gates. It reviews GitHub, GitLab, Forgejo, Gitea, Bitbucket and Azure DevOps pull requests, runs with your own model keys (BYOK) or fully offline local GGUF models, and ships an npm CLI/TUI, GitHub Actions and a Model Context Protocol server (local stdio, or the HTTP /mcp endpoint every self-hosted server answers).
image: https://codeotter.io/og/default-1200x630.png
layout: provider
mcp_servers:
- description: ''
  name: CodeOtter MCP Server
  slug: codeotter-mcp-server
modified: '2026-12-24'
name: CodeOtter
nav: Providers
network: true
overview: 'CodeOtter is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Self-Hosted Server HTTP Endpoints, and 1 more. Tagged areas include Company, Code Review, Pull Requests, Developer Tools, and Artificial Intelligence.


  The CodeOtter catalog on APIs.io includes 1 Spectral governance ruleset.


  CodeOtter''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: CodeOtter Plans Pricing
  plan_count: 2
  slug: codeotter-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: CodeOtter Rate Limits
  slug: codeotter-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: CodeOtter API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: codeotter-io-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.92
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 12.6
    developer_ergonomics: 55.8
    discoverability: 81.7
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodeOtter Authentication
  slug: codeotter-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CodeOtter Domain Security
  slug: codeotter-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: CodeOtter Vulnerability Disclosure
  slug: codeotter-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: codeotter-fix
  slug: codeotter-io-codeotter-fix
  url: https://artifacts.apis.io/codeotter-io/skills/codeotter-io-codeotter-fix.md
- name: codeotter-gates
  slug: codeotter-io-codeotter-gates
  url: https://artifacts.apis.io/codeotter-io/skills/codeotter-io-codeotter-gates.md
- name: codeotter-review
  slug: codeotter-io-codeotter-review
  url: https://artifacts.apis.io/codeotter-io/skills/codeotter-io-codeotter-review.md
slug: codeotter-io
tags:
- Company
- Code Review
- Pull Requests
- Developer Tools
- Artificial Intelligence
- MCP
- Self-Hosted
- Open Source
website: https://codeotter.io/
---
