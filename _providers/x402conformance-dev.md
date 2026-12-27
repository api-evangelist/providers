---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: x402 Conformance Agentic Access
  operation_count: 24
  slug: x402conformance-dev-agentic-access
  summary_line: 24 operations · 5 acting
api_count: 1
apis:
- baseURL: https://mcp.x402conformance.dev
  baseurl_source: declared
  description: Grades the 402 answer of a paid URL with one unpaid GET and returns a JSON report naming each check that passed or failed. It also serves the check catalogue, usage totals, agent discovery documents a
  name: x402 Conformance Hosted API
  slug: hosted-checks
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/x402conformance-dev/llms/x402conformance-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x402conformance-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/x402conformance-dev/agentic-access/x402conformance-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x402conformance-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/x402conformance-dev/rate-limits/x402conformance-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/x402conformance-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/x402conformance-dev/plans/x402conformance-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/x402conformance-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/rules/x402conformance-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/x402conformance-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/json-ld/x402conformance-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/x402conformance-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/vocabulary/x402conformance-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x402conformance-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/x402conformance-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/data-model/x402conformance-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/x402conformance-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/x402conformance-dev/cli/x402conformance-dev-cli.yml
  title: ''
  type: CLI
  url: cli/x402conformance-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/x402conformance-dev/changelog/x402conformance-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/x402conformance-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/conventions/x402conformance-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/x402conformance-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/conventions/x402conformance-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/x402conformance-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/x402conformance-dev/sandbox/x402conformance-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/x402conformance-dev-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/atsp-protocol/x402-conformance/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/x402conformance-dev/security/x402conformance-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/x402conformance-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/lifecycle/x402conformance-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/x402conformance-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/errors/x402conformance-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x402conformance-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x402conformance-dev/conformance/x402conformance-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x402conformance-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/x402conformance-dev/overlays/x402conformance-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/x402conformance-dev-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/x402conformance-dev/a2a/x402conformance-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/x402conformance-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/x402conformance-dev/mcp/x402conformance-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/x402conformance-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/x402conformance-dev/mcp/x402conformance-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/x402conformance-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/x402conformance-dev/well-known/x402conformance-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/x402conformance-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/x402conformance-dev/hosts/x402conformance-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/x402conformance-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/x402conformance-dev/integrations/x402conformance-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/x402conformance-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/x402conformance-dev/vendors/x402conformance-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/x402conformance-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/x402conformance-dev/packages/x402conformance-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/x402conformance-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/x402conformance-dev/packages/x402conformance-dev-packages.yml
  title: ''
  type: Packages
  url: packages/x402conformance-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/x402conformance-dev/authentication/x402conformance-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/x402conformance-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/x402conformance-dev/security/x402conformance-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x402conformance-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atsp-protocol.github.io/x402-conformance/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/atsp-protocol/x402-conformance/blob/main/docs/USING.md
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.x402conformance.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/atsp-protocol/x402-conformance/blob/main/docs/RUN-IT-YOURSELF.md
- group: operate
  title: ''
  type: Support
  url: https://atsp-protocol.github.io/x402-conformance/legal/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atsp-protocol
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/atsp-protocol/x402-conformance
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/atsp-protocol/x402-conformance/blob/main/docs/ROADMAP.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/atsp-protocol/x402-conformance/blob/main/CHANGELOG.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atsp-protocol.github.io/x402-conformance/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atsp-protocol.github.io/x402-conformance/legal/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://atsp-protocol.github.io/x402-conformance/legal/privacy/
created: '2026-12-25'
description: x402 Conformance checks an x402 endpoint's 402 answer before anyone pays it. One unpaid request returns a report with a clear result for each rule, and a public catalogue explains every check and how to fix a failure. The same checks are available over plain HTTP, a hosted MCP server, Python and Node command lines, a GitHub Action and a container image. The suite is open source under Apache-2.0, is run by Optitransfer, and is marked experimental by its authors.
image: https://atsp-protocol.github.io/x402-conformance/og.png
json_schemas:
- name: x402-conformance.report/1
  property_count: 13
  slug: x402conformance-dev-report
jsonld:
- class_count: 4
  name: X402Conformance Dev Context
  property_count: 22
  slug: x402conformance-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.x402conformance.dev over HTTP; 5 tools listed.
  name: x402 Conformance MCP Server
  slug: x402-conformance
modified: '2026-12-25'
name: x402 Conformance
nav: Providers
network: true
overview: 'x402 Conformance publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Hosted API. Tagged areas include Agentic Commerce, Conformance, HTTP 402, MCP, and Open Source.


  The x402 Conformance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  x402 Conformance''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 36 more developer resources.'
plans:
- name: x402 Conformance Plans Pricing
  plan_count: 2
  slug: x402conformance-dev-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: x402 Conformance Rate Limits
  slug: x402conformance-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: x402 Conformance API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: x402conformance-dev-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 19.5
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.01
  coverage:
    artifact_dirs: 30
    catalog_earned: 72.2
    catalog_earned_first_party: 16.0
    catalog_gap: 42.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 67.7
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: x402 Conformance Authentication
  slug: x402conformance-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: x402 Conformance Domain Security
  slug: x402conformance-dev-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: x402 Conformance Vulnerability Disclosure
  slug: x402conformance-dev-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: check-before-paying
  slug: x402conformance-dev-check-before-paying
  url: https://artifacts.apis.io/x402conformance-dev/skills/x402conformance-dev-check-before-paying.md
- name: run-full-assessment
  slug: x402conformance-dev-full-assessment
  url: https://artifacts.apis.io/x402conformance-dev/skills/x402conformance-dev-full-assessment.md
- name: x402-conformance
  slug: x402conformance-dev-x402-conformance
  url: https://artifacts.apis.io/x402conformance-dev/skills/x402conformance-dev-x402-conformance.md
slug: x402conformance-dev
tags:
- Agentic Commerce
- Conformance
- HTTP 402
- MCP
- Open Source
- Payments
- Testing
- x402
website: https://atsp-protocol.github.io/x402-conformance/
---
