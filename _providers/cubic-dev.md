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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: cubic Agentic Access
  operation_count: 5
  slug: cubic-dev-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- baseURL: https://www.cubic.dev
  baseurl_source: declared
  description: The Analytics API from cubic — 1 operation(s) for analytics.
  name: cubic Analytics API
  slug: cubic-dev-analytics-api
- baseURL: https://www.cubic.dev
  baseurl_source: spec
  description: The Organizations API from cubic — 3 operation(s) for organizations.
  name: cubic Organizations API
  slug: cubic-dev-organizations-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/cubic-dev/capabilities/cubic-dev-capability-edges.yml
  title: cubic Business Capability Map
  type: CapabilityMap
  url: capabilities/cubic-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cubic-dev/agentic-access/cubic-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cubic-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cubic-dev/rate-limits/cubic-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cubic-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cubic-dev/plans/cubic-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cubic-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/rules/cubic-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/cubic-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/json-ld/cubic-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cubic-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/cubic-dev/vocabulary/cubic-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cubic-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cubic-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/data-model/cubic-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cubic-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/cubic-dev/cli/cubic-dev-cli.yml
  title: ''
  type: CLI
  url: cli/cubic-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/cubic-dev/changelog/cubic-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cubic-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/conventions/cubic-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cubic-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/conventions/cubic-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cubic-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/lifecycle/cubic-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cubic-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/errors/cubic-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubic-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/errors/cubic-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubic-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cubic-dev/conformance/cubic-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cubic-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/cubic-dev/overlays/cubic-dev-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cubic-dev-analytics-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cubic-dev/llms/cubic-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cubic-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/cubic-dev/a2a/cubic-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cubic-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/cubic-dev/mcp/cubic-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cubic-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cubic-dev/mcp/cubic-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cubic-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cubic-dev/well-known/cubic-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cubic-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/cubic-dev/hosts/cubic-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cubic-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/cubic-dev/integrations/cubic-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cubic-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cubic-dev/vendors/cubic-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cubic-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/cubic-dev/packages/cubic-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/cubic-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/cubic-dev/packages/cubic-dev-packages.yml
  title: ''
  type: Packages
  url: packages/cubic-dev-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cubic.dev\
- group: auth
  href: https://artifacts.apis.io/cubic-dev/authentication/cubic-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cubic-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cubic-dev/security/cubic-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubic-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cubic.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cubic.dev/ai-review/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cubic.dev/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cubic.dev/ai-review/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cubic.dev/changelog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.cubic.dev/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://docs.cubic.dev/account/support
- group: company
  title: ''
  type: Blog
  url: https://www.cubic.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cubic-dev-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cubic.dev/pricing-plans
- group: start
  title: ''
  type: SignUp
  url: https://www.cubic.dev/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.cubic.dev/sign-in
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cubic.dev/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cubic.dev/
- group: auth
  title: ''
  type: Security
  url: https://docs.cubic.dev/account/privacy-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubic.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubic.dev/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/cubic_dev_
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cubic-dev
- group: commercial
  href: https://artifacts.apis.io/cubic-dev/terms/cubic-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cubic-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cubic-dev/privacy/cubic-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cubic-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cubic-dev/compliance/cubic-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cubic-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/cubic-dev/eligibility/cubic-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cubic-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cubic-dev/ai-preferences/cubic-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cubic-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cubic-dev/data-license/cubic-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cubic-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cubic.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cubic.dev/.well-known/skills/index.json
created: '2026-11-04'
description: cubic (cubic.dev) is an AI code review platform for GitHub that reviews pull requests to catch bugs and suggest improvements in complex codebases. It generates PR summaries, auto-resolves review threads once issues are fixed, learns from team feedback, enforces team coding standards through custom agents, and can generate fixes via coding agents. Developers can also run local reviews from a CLI, connect coding agents through an MCP server, and use the Members and Analytics APIs to manage seats and export pull request analytics.
image: https://framerusercontent.com/assets/06JcMbuFGLKw6guvY6a83iInY58.jpg
json_schemas:
- name: AnalyticsPrPage
  property_count: 2
  slug: cubic-dev-analytics-pr-page
- name: MemberList
  property_count: 2
  slug: cubic-dev-member-list
- name: MemberUpdateResult
  property_count: 6
  slug: cubic-dev-member-update-result
- name: MemberUpdate
  property_count: 4
  slug: cubic-dev-member-update
- name: OrganizationList
  property_count: 2
  slug: cubic-dev-organization-list
- name: OrganizationMember
  property_count: 6
  slug: cubic-dev-organization-member
jsonld:
- class_count: 9
  name: Cubic Dev Context
  property_count: 31
  slug: cubic-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.cubic.dev over streamable HTTP requiring OAuth; 23 tools listed.
  name: cubic MCP server
  slug: cubic
modified: '2026-11-04'
name: cubic
nav: Providers
network: true
overview: 'cubic publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Analytics API and Organizations API. Tagged areas include Company, Artificial Intelligence, Code Review, Developer Tools, and GitHub.


  The cubic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cubic''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 51 more developer resources.'
plans:
- name: cubic Plans Pricing
  plan_count: 5
  slug: cubic-dev-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: cubic Rate Limits
  slug: cubic-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: cubic API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: cubic-dev-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.37
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 69.2
    discoverability: 66.7
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: cubic Authentication
  slug: cubic-dev-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: cubic Domain Security
  slug: cubic-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: check-pr-comments
  slug: check-pr-comments
- name: codebase-context
  slug: codebase-context
- name: cubic-loop
  slug: cubic-loop
- name: handle-codebase-scan
  slug: handle-codebase-scan
- name: review-patterns
  slug: review-patterns
- name: run-review
  slug: run-review
slug: cubic-dev
tags:
- Company
- Artificial Intelligence
- Code Review
- Developer Tools
- GitHub
- Pull Requests
- MCP
- Analytics
website: https://www.cubic.dev/
---
