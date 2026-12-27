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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: SpringRoll Agentic Access
  operation_count: 63
  slug: springroll-dev-agentic-access
  summary_line: 63 operations · 30 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: Register and inspect applications.
  name: SpringRoll Applications API
  slug: springroll-dev-applications-api
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: Decisions that require a person.
  name: SpringRoll Approvals API
  slug: springroll-dev-approvals-api
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: The append-only record of governed actions.
  name: SpringRoll Audit API
  slug: springroll-dev-audit-api
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: Governed access to company data.
  name: SpringRoll Data access API
  slug: springroll-dev-data-access-api
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: Deploy, promote, and roll back.
  name: SpringRoll Deployments API
  slug: springroll-dev-deployments-api
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: Unauthenticated endpoints describing this deployment.
  name: SpringRoll Discovery API
  slug: springroll-dev-discovery-api
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: The Model Context Protocol surface.
  name: SpringRoll MCP API
  slug: springroll-dev-mcp-api
- baseURL: https://springroll.dev
  baseurl_source: declared
  description: Immutable release bundles.
  name: SpringRoll Releases API
  slug: springroll-dev-releases-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/springroll-dev/capabilities/springroll-dev-capability-edges.yml
  title: SpringRoll Business Capability Map
  type: CapabilityMap
  url: capabilities/springroll-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/springroll-dev/agentic-access/springroll-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/springroll-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/springroll-dev/rate-limits/springroll-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/springroll-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/springroll-dev/plans/springroll-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/springroll-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/springroll-dev/rules/springroll-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/springroll-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/springroll-dev/json-ld/springroll-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/springroll-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/springroll-dev/vocabulary/springroll-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/springroll-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/springroll-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/springroll-dev/data-model/springroll-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/springroll-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/springroll-dev/changelog/springroll-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/springroll-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/springroll-dev/conventions/springroll-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/springroll-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/springroll-dev/conventions/springroll-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/springroll-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/springroll-dev/authentication/springroll-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/springroll-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/springroll-dev/errors/springroll-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/springroll-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/springroll-dev/conformance/springroll-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/springroll-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/springroll-dev/llms/springroll-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/springroll-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/springroll-dev/mcp/springroll-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/springroll-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/springroll-dev/well-known/springroll-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/springroll-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/springroll-dev/well-known/springroll-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/springroll-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/springroll-dev/hosts/springroll-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/springroll-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/springroll-dev/vendors/springroll-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/springroll-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/springroll-dev/security/springroll-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/springroll-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/springroll-dev/security/springroll-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/springroll-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://springroll.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://springroll.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://springroll.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://springroll.dev/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://springroll.dev/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://springroll.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://springroll.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://springroll.dev/privacy
- group: auth
  title: ''
  type: Security
  url: https://springroll.dev/security
- group: start
  title: ''
  type: SignUp
  url: https://springroll.dev/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://springroll.dev/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://springroll.dev/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://springroll.dev/changelog
created: '2026-11-25'
description: SpringRoll provides a platform to deploy and share internal applications built with AI coding agents such as ChatGPT, Claude, Code, and Cursor. It enables secure app deployment, permission management, and integration with services like Vercel and Cloudflare. Users can start as guests without an account, connect their coding agents, and manage app releases through an App Portal, ensuring data governance and compliance.
image: https://springroll.dev/opengraph-image.png
jsonld:
- class_count: 7
  name: Springroll Dev Context
  property_count: 32
  slug: springroll-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at springroll.dev requiring OAuth.
  name: SpringRoll MCP Server
  slug: springroll-dev-mcp-yml
modified: '2026-11-25'
name: SpringRoll
nav: Providers
network: true
overview: 'SpringRoll publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Applications API, Approvals API, Audit API, and 5 more. Tagged areas include Platform, Artificial Intelligence, Deployment, Internal Apps, and Security.


  The SpringRoll catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SpringRoll''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: SpringRoll Plans Pricing
  plan_count: 2
  slug: springroll-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: SpringRoll Rate Limits
  slug: springroll-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 122
  extends:
  - spectral:oas
  name: SpringRoll API Rules
  rule_count: 81
  severity_counts:
    error: 65
    hint: 0
    info: 3
    warn: 13
  slug: springroll-dev-rules
scopes:
- name: SpringRoll Scopes
  scope_count: 0
  slug: springroll-dev-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 16.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 62.7
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: SpringRoll Authentication
  slug: springroll-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SpringRoll Domain Security
  slug: springroll-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SpringRoll Vulnerability Disclosure
  slug: springroll-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-api-index
  slug: springroll-dev-getapiindex
  url: https://artifacts.apis.io/springroll-dev/skills/springroll-dev-getapiindex.md
slug: springroll-dev
tags:
- Platform
- Artificial Intelligence
- Deployment
- Internal Apps
- Security
website: https://springroll.dev/
---
