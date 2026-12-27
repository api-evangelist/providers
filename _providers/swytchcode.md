---
access_model:
  confidence: high
  label: Freemium · self-service (free tier 1,000 execution calls/mo, no credit card; Pro $29/mo)
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://www.swytchcode.com/pricing
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Swytchcode''s publicly consumable surfaces: developer documentation and a published llms.txt. The primary interface is an npm-installable CLI (`swy`) plus a local MCP server (stdio/localhost, not a hos'
  name: Swytchcode Documentation & Agent Surfaces
  slug: swytchcode-documentation-agent-surfaces
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://www.swytchcode.com/blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://www.swytchcode.com/blogs/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.swytchcode.com/
- group: auth
  href: https://artifacts.apis.io/swytchcode/security/swytchcode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swytchcode-domain-security.yml
- group: build
  href: https://artifacts.apis.io/swytchcode/packages/swytchcode-packages.yml
  title: ''
  type: Packages
  url: packages/swytchcode-packages.yml
- group: build
  href: https://artifacts.apis.io/swytchcode/packages/swytchcode-packages.yml
  title: ''
  type: SDKs
  url: packages/swytchcode-packages.yml
- group: agent
  href: https://artifacts.apis.io/swytchcode/mcp/swytchcode-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swytchcode-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swytchcode/llms/swytchcode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swytchcode-llms.txt
- group: design
  href: https://artifacts.apis.io/swytchcode/conformance/swytchcode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swytchcode-conformance.yml
- group: design
  href: https://artifacts.apis.io/swytchcode/lifecycle/swytchcode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swytchcode-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/swytchcode/cli/swytchcode-cli.yml
  title: ''
  type: CLI
  url: cli/swytchcode-cli.yml
- group: design
  href: https://artifacts.apis.io/swytchcode/conventions/swytchcode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swytchcode-conventions.yml
- group: design
  href: https://artifacts.apis.io/swytchcode/conventions/swytchcode-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/swytchcode-conventions.yml
- group: auth
  href: https://artifacts.apis.io/swytchcode/authentication/swytchcode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swytchcode-authentication.yml
- group: design
  href: https://artifacts.apis.io/swytchcode/errors/swytchcode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swytchcode-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/swytchcode/plans/swytchcode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swytchcode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swytchcode/rate-limits/swytchcode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swytchcode-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/swytchcode/changelog/swytchcode-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swytchcode-changelog.yml
- group: start
  href: https://artifacts.apis.io/swytchcode/sandbox/swytchcode-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/swytchcode-sandbox.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.swytchcode.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swytchcode.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swytchcode.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swytchcodehq
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.swytchcode.com/quickstarts/getting-started/cli-only/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.swytchcode.com/reference/commands/
- group: operate
  title: ''
  type: Support
  url: https://docs.swytchcode.com/reference/troubleshooting/
- group: start
  title: ''
  type: Login
  url: https://app.swytchcode.com/
- group: commercial
  href: https://artifacts.apis.io/swytchcode/terms/swytchcode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swytchcode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swytchcode/privacy/swytchcode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swytchcode-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/swytchcodehq/api-key-leak-check
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/swytchcodehq/agent-policies
created: '2026-07-02'
description: Self-hosted AI agent execution layer that sits between an agent and production APIs, handling auth, retries, idempotency, policy enforcement, and audit logging across 2,000+ APIs. Consumable via a public npm-installable CLI (`swy`), an embedded local MCP server, and Runtime SDKs for JavaScript/TypeScript, Python, and Go, with a published llms.txt.
finops:
- has_sources: true
  method: derived
  name: Swytchcode Finops
  primary_unit: subscription
  service_category: ''
  slug: swytchcode-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swytchcode.png
layout: provider
mcp_servers:
- description: Local MCP server embedded in the Swytchcode CLI (npm package `swytchcode`). Runs on the developer's machine over stdio (default) or HTTP/SSE — there is no hosted/remote endpoint. Registered into edito
  name: Swytchcode MCP Server
  slug: swytchcode
modified: '2026-10-06'
name: Swytchcode
nav: Providers
network: true
overview: 'Swytchcode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI / Agent Tooling, agentic middleware, API Integration, API Orchestration, and API execution layer.


  Swytchcode''s developer surface includes engineering blog, CLI, authentication, changelog, sandbox, pricing, getting-started guide, and 24 more developer resources.'
plans:
- name: Swytchcode Plans Pricing
  plan_count: 4
  slug: swytchcode-plans-pricing
- name: Swytchcode Price Estimates
  plan_count: 0
  slug: swytchcode-price-estimates
random_paper: 5
rate_limits:
- limit_count: 2
  name: Swytchcode Rate Limits
  slug: swytchcode-rate-limits
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 44.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.0
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 45.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swytchcode/swytchcode-2026-09-02T161429.png
security:
- kind: authentication
  name: Swytchcode Authentication
  slug: swytchcode-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Swytchcode Domain Security
  slug: swytchcode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swytchcode
tags:
- AI / Agent Tooling
- agentic middleware
- API Integration
- API Orchestration
- API execution layer
- LLM tool execution
- MCP Server
- Developer Tools
- API Documentation
- API playground
website: https://www.swytchcode.com/
---
