---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Kugu Agentic Access
  operation_count: 16
  slug: kugu-ai-agentic-access
  summary_line: 16 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets AI agents quote, generate, check, list and download App Store screenshot jobs. Clients sign in with OAuth 2.1 + PKCE; the estimate tool works before sign-in
  name: Kugu MCP Server
  slug: kugu-mcp-server
- baseURL: https://kugu.ai
  baseurl_source: declared
  description: The Billing API from Kugu, for billing.
  name: Kugu Billing API
  slug: kugu-ai-billing-api
- baseURL: https://kugu.ai
  baseurl_source: declared
  description: The Generations API from Kugu, for generations.
  name: Kugu Generations API
  slug: kugu-ai-generations-api
- baseURL: https://kugu.ai
  baseurl_source: declared
  description: The Health API from Kugu, for health.
  name: Kugu Health API
  slug: kugu-ai-health-api
- baseURL: https://kugu.ai
  baseurl_source: declared
  description: The Keys API from Kugu, for keys.
  name: Kugu Keys API
  slug: kugu-ai-keys-api
- baseURL: https://kugu.ai
  baseurl_source: declared
  description: The Usage API from Kugu, for usage.
  name: Kugu Usage API
  slug: kugu-ai-usage-api
- baseURL: https://kugu.ai
  baseurl_source: declared
  description: The .well Known API from Kugu, for .well known.
  name: Kugu .well Known API
  slug: kugu-ai-well-known-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/kugu-ai/agentic-access/kugu-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kugu-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kugu-ai/rate-limits/kugu-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kugu-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kugu-ai/plans/kugu-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kugu-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/rules/kugu-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kugu-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/json-ld/kugu-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kugu-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kugu-ai/vocabulary/kugu-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kugu-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kugu-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/data-model/kugu-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kugu-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/kugu-ai/cli/kugu-ai-cli.yml
  title: ''
  type: CLI
  url: cli/kugu-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/kugu-ai/changelog/kugu-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kugu-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/conventions/kugu-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kugu-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/conventions/kugu-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kugu-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kugu-ai/security/kugu-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kugu-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kugu-ai/scopes/kugu-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kugu-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/lifecycle/kugu-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kugu-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/errors/kugu-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kugu-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/errors/kugu-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kugu-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kugu-ai/conformance/kugu-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kugu-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kugu-ai/llms/kugu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kugu-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/kugu-ai/a2a/kugu-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kugu-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/kugu-ai/mcp/kugu-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/kugu-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kugu-ai/mcp/kugu-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kugu-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kugu-ai/well-known/kugu-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kugu-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kugu-ai/hosts/kugu-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kugu-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/kugu-ai/integrations/kugu-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kugu-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/kugu-ai/packages/kugu-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/kugu-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/kugu-ai/packages/kugu-ai-packages.yml
  title: ''
  type: Packages
  url: packages/kugu-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/kugu-ai/kugu-cli/security/advisories/new
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/kugu-ai/kugu-cli/releases/tag/v1.5.0
- group: auth
  href: https://artifacts.apis.io/kugu-ai/authentication/kugu-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kugu-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kugu-ai/security/kugu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kugu-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kugu.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kugu.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://kugu.ai/learn/
- group: docs
  title: ''
  type: APIReference
  url: https://kugu.ai/developers/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://kugu.ai/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kugu-ai
- group: operate
  title: ''
  type: Support
  url: https://kugu.ai/contact/
- group: start
  title: ''
  type: SignUp
  url: https://kugu.ai/developers/keys/
created: '2026-12-24'
description: Kugu (kugu.ai) is an independent App Store screenshot platform that designs portrait iPhone App Store screenshots at 1320 x 2868 from a public App Store listing or a set of portrait app captures, using an AI art-direction workflow (Custom v1). It is offered through a web Studio, an HTTP API with a published OpenAPI 3.1 contract, an open-source MIT-licensed CLI (@kuguai/cli) that also ships a local stdio MCP server, and a remote Streamable HTTP MCP server at https://kugu.ai/mcp authorized with OAuth 2.1 + PKCE. Pricing is prepaid credit at $0.97 per generated image with a one-time $5 welcome credit.
image: https://kugu.ai/home/kugu-image.jpg
json_schemas:
- name: Job
  property_count: 10
  slug: kugu-ai-job
- name: JobSummary
  property_count: 9
  slug: kugu-ai-job-summary
- name: Key
  property_count: 11
  slug: kugu-ai-key
- name: NewKey
  property_count: 3
  slug: kugu-ai-new-key
jsonld:
- class_count: 4
  name: Kugu Ai Context
  property_count: 21
  slug: kugu-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at kugu.ai over streamable HTTP requiring OAuth; 6 tools listed.
  name: Kugu MCP Server
  slug: kugu-mcp-server
modified: '2026-12-24'
name: Kugu
nav: Providers
network: true
overview: 'Kugu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Billing API, Generations API, Health API, and 4 more. Tagged areas include Company, App Store, Screenshots, App Store Optimization, and Mobile App.


  The Kugu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kugu''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, support, and 32 more developer resources.'
plans:
- name: Kugu Plans Pricing
  plan_count: 2
  slug: kugu-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Kugu Rate Limits
  slug: kugu-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Kugu API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 4
  slug: kugu-ai-rules
scopes:
- name: Kugu Scopes
  scope_count: 1
  slug: kugu-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 17.9
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.49
  coverage:
    artifact_dirs: 29
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kugu Authentication
  slug: kugu-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Kugu Domain Security
  slug: kugu-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Kugu Vulnerability Disclosure
  slug: kugu-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: kugu-billing-credits
  slug: kugu-ai-billing-credits
  url: https://artifacts.apis.io/kugu-ai/skills/kugu-ai-billing-credits.md
- name: kugu-generate-screenshots
  slug: kugu-ai-generate-screenshots
  url: https://artifacts.apis.io/kugu-ai/skills/kugu-ai-generate-screenshots.md
- name: kugu-manage-api-keys
  slug: kugu-ai-manage-api-keys
  url: https://artifacts.apis.io/kugu-ai/skills/kugu-ai-manage-api-keys.md
slug: kugu-ai
tags:
- Company
- App Store
- Screenshots
- App Store Optimization
- Mobile App
- Image Generation
- Design
- MCP
- Artificial Intelligence
website: https://kugu.ai/
---
