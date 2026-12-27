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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 28.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://darkmatterhub.ai
  baseurl_source: declared
  description: REST API for committing AI agent decisions as tamper-evident Context Passport records and for verifying, replaying, forking, exporting and tracing them, plus unauthenticated endpoints for the signed t
  name: DarkMatter API
  slug: darkmatterhub-ai-api
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/darkmatterhub-ai/integrations/darkmatterhub-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/darkmatterhub-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/darkmatterhub-ai/rate-limits/darkmatterhub-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/darkmatterhub-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/darkmatterhub-ai/plans/darkmatterhub-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/darkmatterhub-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/rules/darkmatterhub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/darkmatterhub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/json-ld/darkmatterhub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/darkmatterhub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/vocabulary/darkmatterhub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/darkmatterhub-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/darkmatterhub-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/data-model/darkmatterhub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/darkmatterhub-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/darkmatterhub-ai/cli/darkmatterhub-ai-cli.yml
  title: ''
  type: CLI
  url: cli/darkmatterhub-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/conventions/darkmatterhub-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/darkmatterhub-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/darkmatterhub-ai/authentication/darkmatterhub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/darkmatterhub-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/lifecycle/darkmatterhub-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/darkmatterhub-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/errors/darkmatterhub-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/darkmatterhub-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/darkmatterhub-ai/conformance/darkmatterhub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/darkmatterhub-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/darkmatterhub-ai/mcp/darkmatterhub-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/darkmatterhub-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/darkmatterhub-ai/mcp/darkmatterhub-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/darkmatterhub-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/darkmatterhub-ai/hosts/darkmatterhub-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/darkmatterhub-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/darkmatterhub-ai/vendors/darkmatterhub-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/darkmatterhub-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/darkmatterhub-ai/packages/darkmatterhub-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/darkmatterhub-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/darkmatterhub-ai/packages/darkmatterhub-ai-packages.yml
  title: ''
  type: Packages
  url: packages/darkmatterhub-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/darkmatterhub-ai/security/darkmatterhub-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/darkmatterhub-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/darkmatterhub-ai/security/darkmatterhub-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/darkmatterhub-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/darkmatterhub-ai/security/darkmatterhub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darkmatterhub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://darkmatterhub.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://darkmatterhub.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://darkmatterhub.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://darkmatterhub.ai/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://darkmatterhub.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/darkmatter-hub
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/darkmatter-hub/darkmatter
- group: commercial
  title: ''
  type: Pricing
  url: https://darkmatterhub.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://darkmatterhub.ai/signup
- group: start
  title: ''
  type: Login
  url: https://darkmatterhub.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://darkmatterhub.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://darkmatterhub.ai/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://darkmatterhub.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://darkmatterhub.ai/compliance
- group: company
  title: ''
  type: About
  url: https://darkmatterhub.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://darkmatterhub.ai/privacy
created: '2026-12-24'
description: 'DarkMatter is a proof engine for AI agents: it records each consequential agent decision as a tamper-evident, hash-chained commit stored outside the customer''s infrastructure, with witnessed Ed25519-signed Merkle checkpoints (L2) and optional customer-held signing keys for non-repudiation (L3). Records follow the open Context Passport v2.0 format, can be replayed, forked and exported as proof bundles that verify offline, and are captured through a REST API, Python and TypeScript SDKs, Anthropic/OpenAI SDK wrappers, framework integrations and a local MCP server.'
image: https://avatars.githubusercontent.com/u/270052796?v=4
json_schemas:
- name: GetApiLogProofCommitidResponse
  property_count: 4
  slug: darkmatterhub-ai-get-api-log-proof-commitid-response
- name: GetApiLogPubkeyResponse
  property_count: 2
  slug: darkmatterhub-ai-get-api-log-pubkey-response
- name: GetApiMeResponse
  property_count: 2
  slug: darkmatterhub-ai-get-api-me-response
- name: GetApiVerifyCtxidResponse
  property_count: 5
  slug: darkmatterhub-ai-get-api-verify-ctxid-response
- name: PostApiCommitRequest
  property_count: 2
  slug: darkmatterhub-ai-post-api-commit-request
- name: PostApiForkCtxidResponse
  property_count: 4
  slug: darkmatterhub-ai-post-api-fork-ctxid-response
jsonld:
- class_count: 21
  name: Darkmatterhub Ai Context
  property_count: 36
  slug: darkmatterhub-ai-context
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: DarkMatter MCP server
  slug: darkmatter-mcp-server
modified: '2026-12-24'
name: DarkMatter
nav: Providers
network: true
overview: 'DarkMatter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Audit Trail, Provenance, and Cryptography.


  The DarkMatter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DarkMatter''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: DarkMatter Plans Pricing
  plan_count: 4
  slug: darkmatterhub-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: DarkMatter Rate Limits
  slug: darkmatterhub-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: DarkMatter API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: darkmatterhub-ai-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    base: 50.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 59.9
    discoverability: 65.0
    operational_transparency: 42.9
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
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DarkMatter Authentication
  slug: darkmatterhub-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: DarkMatter Domain Security
  slug: darkmatterhub-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: DarkMatter Vulnerability Disclosure
  slug: darkmatterhub-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: DarkMatter Trust Center
  slug: darkmatterhub-ai-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: commit-and-verify-decision
  slug: darkmatterhub-ai-commit-and-verify-decision
  url: https://artifacts.apis.io/darkmatterhub-ai/skills/darkmatterhub-ai-commit-and-verify-decision.md
- name: export-and-pin-proof
  slug: darkmatterhub-ai-export-and-pin-proof
  url: https://artifacts.apis.io/darkmatterhub-ai/skills/darkmatterhub-ai-export-and-pin-proof.md
slug: darkmatterhub-ai
tags:
- Company
- AI Agents
- Audit Trail
- Provenance
- Cryptography
- Compliance
- MCP
- Observability
website: https://darkmatterhub.ai/
---
