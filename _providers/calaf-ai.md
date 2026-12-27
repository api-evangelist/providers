---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Unauthenticated remote MCP server (Streamable HTTP) exposing get_seed_format and validate_seed so any AI assistant can author calaf_seed: 1 JSON workspace seeds and check them against the parser the C'
  name: Calaf Seed Tools MCP Server
  slug: calaf-seed-tools-mcp
- description: Account-connected remote MCP server (Streamable HTTP, OAuth with dynamic client registration and PKCE) that adds workspace, seed import/export, firm-research, network and pipeline tools so an assistan
  name: Calaf Account MCP Server
  slug: calaf-account-mcp
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/calaf-ai/plans/calaf-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calaf-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/calaf-ai/components/calaf-ai-components.yml
  title: ''
  type: Components
  url: components/calaf-ai-components.yml
- group: operate
  href: https://artifacts.apis.io/calaf-ai/changelog/calaf-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/calaf-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/calaf-ai/conventions/calaf-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/calaf-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/calaf-ai/conventions/calaf-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/calaf-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/calaf-ai/sandbox/calaf-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/calaf-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/calaf-ai/authentication/calaf-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calaf-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/calaf-ai/scopes/calaf-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/calaf-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/calaf-ai/lifecycle/calaf-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/calaf-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/calaf-ai/errors/calaf-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/calaf-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/calaf-ai/conformance/calaf-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calaf-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/calaf-ai/llms/calaf-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calaf-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/calaf-ai/mcp/calaf-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calaf-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/calaf-ai/well-known/calaf-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calaf-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/calaf-ai/hosts/calaf-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/calaf-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/calaf-ai/integrations/calaf-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/calaf-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/calaf-ai/vendors/calaf-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/calaf-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://calaf.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://calaf.ai/seed-format.md
- group: start
  title: ''
  type: GettingStarted
  url: https://calaf.ai/connect.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://calaf.ai/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://calaf.ai/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://calaf.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://calaf.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calaf.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calaf.ai/privacy
- group: auth
  href: https://artifacts.apis.io/calaf-ai/security/calaf-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calaf-ai-domain-security.yml
created: '2026-12-24'
description: Calaf (Calaf, Inc., a Delaware corporation) is an MBA recruiting manager at calaf.ai that keeps an MBA candidate's network, firm profiles, applications, deadlines, calendar and interview prep in one recruiting book, with dedicated investment-banking, consulting and technology workspaces plus a general MBA path. Its Ask Calaf assistant draws on that context, and Calaf exposes MCP servers so Claude, ChatGPT and other assistants can author and validate JSON workspace seeds and import them into a user's book.
examples:
- key_count: 10
  name: Calaf Seed Example
  slug: calaf-ai-seed-example
image: https://calaf.ai/brand/calaf-og-card.png?v=2
json_schemas:
- name: Calaf Ai Validate Seed Input
  property_count: 1
  slug: calaf-ai-validate-seed-input
- name: Calaf Ai Validate Seed Output
  property_count: 5
  slug: calaf-ai-validate-seed-output
layout: provider
mcp_servers:
- description: Remote MCP server at calaf.ai.
  name: Calaf MCP Servers
  slug: calaf-mcp-servers
modified: '2026-12-24'
name: Calaf
nav: Providers
network: true
overview: 'Calaf is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MBA Recruiting, Career Management, Recruiting, and Education.


  Calaf''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Calaf Plans Pricing
  plan_count: 4
  slug: calaf-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Calaf Rate Limits
  slug: calaf-ai-rate-limits
scopes:
- name: Calaf Scopes
  scope_count: 5
  slug: calaf-ai-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 18.4
      score: 27.1
      weight: 0.15
    base: 37.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.0
    catalog_earned_first_party: 12.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 22.1
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Calaf Authentication
  slug: calaf-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Calaf Domain Security
  slug: calaf-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calaf-ai
tags:
- Company
- MBA Recruiting
- Career Management
- Recruiting
- Education
- Artificial Intelligence
- MCP
- Networking
website: https://calaf.ai/
---
