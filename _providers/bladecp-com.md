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
  - scopes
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
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 6
  name: BladeCP Agentic Access
  operation_count: 150
  slug: bladecp-com-agentic-access
  summary_line: 150 operations · 88 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.bladecp.com/api/v1
  baseurl_source: declared
  description: The BladeCP Customer API manages servers, domains, apps and WordPress, cPanel migrations and Fast Deploy, GPU machines, AI model keys and usage, prepaid balance, Vibe accounts, partner catalog, market
  name: BladeCP Customer API
  slug: bladecp-customer-api
- description: A remote MCP server giving AI agents the BladeCP documentation, live GPU and AI model prices and, after BladeCP sign-in or with an API key, read-only access to the account, servers, migrations, GPU ma
  name: BladeCP MCP
  slug: bladecp-mcp
artifact_total: 20
asyncapis:
- description: ''
  name: Bladecp Com Webhooks
  slug: bladecp-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bladecp-com/agentic-access/bladecp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bladecp-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bladecp-com/rate-limits/bladecp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bladecp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bladecp-com/plans/bladecp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bladecp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/rules/bladecp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bladecp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/json-ld/bladecp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bladecp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bladecp-com/vocabulary/bladecp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bladecp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bladecp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/asyncapi/bladecp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bladecp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/data-model/bladecp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bladecp-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/bladecp-com/cli/bladecp-com-cli.yml
  title: ''
  type: CLI
  url: cli/bladecp-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/bladecp-com/changelog/bladecp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bladecp-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/conventions/bladecp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bladecp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/conventions/bladecp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bladecp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bladecp-com/scopes/bladecp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bladecp-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/errors/bladecp-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bladecp-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/errors/bladecp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bladecp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bladecp-com/conformance/bladecp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bladecp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bladecp-com/llms/bladecp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bladecp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/bladecp-com/mcp/bladecp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bladecp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bladecp-com/mcp/bladecp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bladecp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bladecp-com/well-known/bladecp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bladecp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bladecp-com/hosts/bladecp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bladecp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bladecp-com/vendors/bladecp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bladecp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/bladecp-com/packages/bladecp-com-packages.yml
  title: ''
  type: SDKs
  url: packages/bladecp-com-packages.yml
- group: build
  href: https://artifacts.apis.io/bladecp-com/packages/bladecp-com-packages.yml
  title: ''
  type: Packages
  url: packages/bladecp-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bladecp.com/terms-and-conditions
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/bladecp/bladecp-whmcs/releases
- group: auth
  href: https://artifacts.apis.io/bladecp-com/authentication/bladecp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bladecp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bladecp-com/security/bladecp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bladecp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bladecp.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bladecp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bladecp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bladecp.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bladecp.com/getting-started/api-keys
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bladecp/
- group: commercial
  title: ''
  type: Pricing
  url: https://bladecp.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bladecp.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://hub.bladecp.com
- group: operate
  title: ''
  type: Support
  url: https://bladecp.com/support/
created: '2026-12-17'
description: 'BladeCP is a hosting and cloud platform positioned as a modern alternative to cPanel and Plesk: a hosting panel, managed WordPress, Fast Deploy and self-service cPanel migrations, the Vibe AI app builder, GPU machines on demand billed by the minute, and an OpenAI-compatible AI models API. Developers reach it through the Customer API (bearer bcp_* keys), the BladeCP CLI, a remote MCP server, Agent Skills and a WHMCS module for hosting partners.'
image: https://bladecp.com/images/og/en.jpg
json_schemas:
- name: CreateMigrationBody
  property_count: 14
  slug: bladecp-com-create-migration-body
- name: GpuInstance
  property_count: 30
  slug: bladecp-com-gpu-instance
- name: MigrationDetail
  property_count: 12
  slug: bladecp-com-migration-detail
- name: PartnerPlan
  property_count: 20
  slug: bladecp-com-partner-plan
- name: ProvisionRef
  property_count: 18
  slug: bladecp-com-provision-ref
- name: UsageAccount
  property_count: 16
  slug: bladecp-com-usage-account
jsonld:
- class_count: 87
  name: Bladecp Com Context
  property_count: 366
  slug: bladecp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bladecp.com requiring OAuth; 24 tools listed.
  name: BladeCP MCP
  slug: bladecp-mcp
modified: '2026-12-17'
name: BladeCP
nav: Providers
network: true
overview: 'BladeCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Customer API, and 1 more. Tagged areas include Company, Web Hosting, cPanel, GPU, and AI Models.


  The BladeCP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BladeCP''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: BladeCP Plans Pricing
  plan_count: 5
  slug: bladecp-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: BladeCP Rate Limits
  slug: bladecp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: BladeCP API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 11
  slug: bladecp-com-rules
scopes:
- name: BladeCP Scopes
  scope_count: 14
  slug: bladecp-com-scopes
  summary_line: 14 scopes
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 17.9
      score: 28.2
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 64.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.69
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.8
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: BladeCP Authentication
  slug: bladecp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BladeCP Domain Security
  slug: bladecp-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: bladecp-gpu-machines
  slug: bladecp-com-gpu-machines
  url: https://artifacts.apis.io/bladecp-com/skills/bladecp-com-gpu-machines.md
- name: bladecp-migrate-cpanel
  slug: bladecp-com-migrate-cpanel
  url: https://artifacts.apis.io/bladecp-com/skills/bladecp-com-migrate-cpanel.md
slug: bladecp-com
tags:
- Company
- Web Hosting
- cPanel
- GPU
- AI Models
- OpenAI-Compatible
- WordPress
- Migrations
- WHMCS
- MCP
website: https://bladecp.com
---
