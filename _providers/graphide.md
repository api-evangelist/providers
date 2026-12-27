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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Graphide Agentic Access
  operation_count: 2
  slug: graphide-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.graphide.com
  baseurl_source: declared
  description: The Public API from Graphide, for public.
  name: Graphide Public API
  slug: graphide-public-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/graphide/agentic-access/graphide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/graphide-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/graphide/plans/graphide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graphide-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/graphide/rules/graphide-rules.yml
  title: ''
  type: Spectral
  url: rules/graphide-rules.yml
- group: agent
  href: https://artifacts.apis.io/graphide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/graphide/cli/graphide-cli.yml
  title: ''
  type: CLI
  url: cli/graphide-cli.yml
- group: operate
  href: https://artifacts.apis.io/graphide/changelog/graphide-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/graphide-changelog.yml
- group: design
  href: https://artifacts.apis.io/graphide/conventions/graphide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/graphide-conventions.yml
- group: auth
  href: https://artifacts.apis.io/graphide/authentication/graphide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graphide-authentication.yml
- group: design
  href: https://artifacts.apis.io/graphide/lifecycle/graphide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/graphide-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/graphide/errors/graphide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/graphide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/graphide/conformance/graphide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graphide-conformance.yml
- group: other
  href: https://artifacts.apis.io/graphide/overlays/graphide-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/graphide-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/graphide/llms/graphide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphide-llms.txt
- group: build
  href: https://artifacts.apis.io/graphide/mcp/graphide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/graphide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/graphide/mcp/graphide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/graphide-mcp.yml
- group: auth
  href: https://artifacts.apis.io/graphide/well-known/graphide-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/graphide-security.txt
- group: agent
  href: https://artifacts.apis.io/graphide/well-known/graphide-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graphide-well-known.yml
- group: other
  href: https://artifacts.apis.io/graphide/hosts/graphide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graphide-hosts.yml
- group: build
  href: https://artifacts.apis.io/graphide/integrations/graphide-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/graphide-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/graphide/packages/graphide-packages.yml
  title: ''
  type: SDKs
  url: packages/graphide-packages.yml
- group: build
  href: https://artifacts.apis.io/graphide/packages/graphide-packages.yml
  title: ''
  type: Packages
  url: packages/graphide-packages.yml
- group: company
  title: ''
  type: Website
  url: https://graphide.com
- group: docs
  title: ''
  type: Documentation
  url: https://graphide.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://graphide.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://graphide.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://graphide.com/pricing
- group: start
  title: ''
  type: Login
  url: https://graphide.com/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graphide.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graphide.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://graphide.com/releases/
- group: auth
  title: ''
  type: Security
  url: https://graphide.com/docs/security/
- group: operate
  title: ''
  type: Support
  url: https://graphide.com/docs/troubleshooting/
- group: other
  title: ''
  type: Leadership
  url: https://graphide.com/team
- group: agent
  title: ''
  type: LLMsTxt
  url: https://graphide.com/llms.txt
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/2HPDWyVskn
- group: other
  title: ''
  type: X
  url: https://x.com/GraphideDev
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/graphide
- group: auth
  href: https://artifacts.apis.io/graphide/security/graphide-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/graphide-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/graphide/security/graphide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphide-domain-security.yml
created: '2026-12-16'
description: 'Graphide is a Y Combinator-backed company that runs GitHub Actions CI jobs faster: teams switch a workflow''s runs-on line to graphide and keep their existing workflows, while Graphide''s adaptive runners add vCPUs as a build needs them, keep toolchains, dependencies and build outputs on a persistent disk, and split tests across cores. Usage is billed per second by the CPU and memory a job actually uses. Graphide also ships the gr command line tool, a machine-readable pricing JSON, a public CI cost estimator API and a public MCP server for pricing and estimates.'
examples:
- key_count: 12
  name: Graphide Ci Estimate Spec Response
  slug: graphide-ci-estimate-spec-response
image: https://graphide.com/og.png
json_schemas:
- name: Graphide Ci Estimate Request
  property_count: 10
  slug: graphide-ci-estimate-request
layout: provider
mcp_servers:
- description: Graphide documents two hosted (remote, streamable HTTP) MCP servers. The hosted server at https://mcp.graphide.com is OAuth-gated (sign in through the browser) and lets a coding agent see where each r
  name: Graphide MCP servers
  slug: graphide-mcp-servers
modified: '2026-12-16'
name: Graphide
nav: Providers
network: true
overview: 'Graphide publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Continuous Integration, GitHub Actions, CI Runners, and Developer Tools.


  The Graphide catalog on APIs.io includes 1 Spectral governance ruleset.


  Graphide''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Graphide Plans Pricing
  plan_count: 3
  slug: graphide-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Graphide Rate Limits
  slug: graphide-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Graphide API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: graphide-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 58.9
    catalog_earned_first_party: 12.0
    catalog_gap: 56.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 58.8
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Graphide Authentication
  slug: graphide-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Graphide Domain Security
  slug: graphide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Graphide Vulnerability Disclosure
  slug: graphide-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: graphide-estimate-ci-cost
  slug: graphide-estimate-ci-cost
  url: https://artifacts.apis.io/graphide/skills/graphide-estimate-ci-cost.md
slug: graphide
tags:
- Company
- Continuous Integration
- GitHub Actions
- CI Runners
- Developer Tools
- Build Acceleration
- Y Combinator
website: https://graphide.com
---
