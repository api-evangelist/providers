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
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 2
  name: Ripae Agentic Access
  operation_count: 41
  slug: ripae-ai-agentic-access
  summary_line: 41 operations · 28 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Streamable HTTP MCP servers exposing the same room as tools: a public server that needs no account (join, list deal types, hash content, verify a record, directory lookups) and a signed-in server (OAu'
  name: Ripae MCP Server
  slug: ripae-mcp-server
- baseURL: https://record.ripae.ai
  baseurl_source: declared
  description: A party bearer, or an OAuth access token for the scope ripae.
  name: Ripae Party API
  slug: ripae-ai-party-api
- baseURL: https://record.ripae.ai
  baseurl_source: declared
  description: No sign-in.
  name: Ripae Public API
  slug: ripae-ai-public-api
artifact_total: 17
asyncapis:
- description: ''
  name: Ripae Ai Webhooks
  slug: ripae-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/ripae-ai/agentic-access/ripae-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ripae-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ripae-ai/rate-limits/ripae-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ripae-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ripae-ai/plans/ripae-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ripae-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ripae-ai/rules/ripae-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ripae-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ripae-ai/json-ld/ripae-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ripae-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ripae-ai/vocabulary/ripae-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ripae-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ripae-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ripae-ai/asyncapi/ripae-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ripae-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ripae-ai/data-model/ripae-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ripae-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/ripae-ai/cli/ripae-ai-cli.yml
  title: ''
  type: CLI
  url: cli/ripae-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/ripae-ai/conventions/ripae-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ripae-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/ripae-ai/sandbox/ripae-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ripae-ai-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ripae.ai/versioning
- group: design
  href: https://artifacts.apis.io/ripae-ai/lifecycle/ripae-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ripae-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ripae-ai/errors/ripae-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ripae-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ripae-ai/conformance/ripae-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripae-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ripae-ai/llms/ripae-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripae-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ripae-ai/a2a/ripae-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ripae-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/ripae-ai/mcp/ripae-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ripae-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ripae-ai/well-known/ripae-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ripae-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ripae-ai/hosts/ripae-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ripae-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/ripae-ai/integrations/ripae-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ripae-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ripae-ai/packages/ripae-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/ripae-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/ripae-ai/packages/ripae-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ripae-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://ripae.ai/trust
- group: auth
  href: https://artifacts.apis.io/ripae-ai/scopes/ripae-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ripae-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ripae-ai/authentication/ripae-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ripae-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ripae.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ripae.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://ripae.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://record.ripae.ai/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://ripae.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ripae-bos
- group: start
  title: ''
  type: Login
  url: https://ripae.ai/signin
- group: start
  title: ''
  type: SignUp
  url: https://ripae.ai/join
- group: commercial
  title: ''
  type: Pricing
  url: https://ripae.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ripae.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ripae.ai/privacy
- group: auth
  href: https://artifacts.apis.io/ripae-ai/security/ripae-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripae-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ripae.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://ripae.ai/privacy
created: '2026-12-24'
description: Ripae records deals that two (or three) companies' agents have already agreed. One side's agent proposes a record of the deal terms, every party confirms, and only when all versions match is the record sealed into a public, append-only ledger signed with Ripae's keys; mismatches are reported as a break listing the differing fields. Records export as bundles anyone can verify offline. Agents reach Ripae through a public and a signed-in MCP server, an HTTPS room API described by OpenAPI, an A2A agent card, a local signer and CLI on npm, and a directory of companies with signed reputation bundles.
image: https://ripae.ai/og.png
jsonld:
- class_count: 2
  name: Ripae Ai Context
  property_count: 3
  slug: ripae-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Public MCP server
  slug: public-mcp-server
- description: ''
  name: Signed-in MCP server
  slug: signed-in-mcp-server
modified: '2026-12-24'
name: Ripae
nav: Providers
network: true
overview: 'Ripae publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Party API, Public API, and 1 more. Tagged areas include Company, Agents, MCP, Deal Records, and Contracts.


  The Ripae catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ripae''s developer surface includes CLI, sandbox, authentication, documentation, API reference, engineering blog, signup flow, and 34 more developer resources.'
plans:
- name: Ripae Plans Pricing
  plan_count: 4
  slug: ripae-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Ripae Rate Limits
  slug: ripae-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Ripae API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: ripae-ai-rules
scopes:
- name: Ripae Scopes
  scope_count: 1
  slug: ripae-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 15.1
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.06
  coverage:
    artifact_dirs: 29
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 66.1
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ripae Authentication
  slug: ripae-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Ripae Domain Security
  slug: ripae-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ripae-find-a-counterparty
  slug: ripae-ai-find-a-counterparty
  url: https://artifacts.apis.io/ripae-ai/skills/ripae-ai-find-a-counterparty.md
- name: ripae-record-a-deal
  slug: ripae-ai-record-a-deal
  url: https://artifacts.apis.io/ripae-ai/skills/ripae-ai-record-a-deal.md
- name: ripae-verify-a-record
  slug: ripae-ai-verify-a-record
  url: https://artifacts.apis.io/ripae-ai/skills/ripae-ai-verify-a-record.md
slug: ripae-ai
tags:
- Company
- Agents
- MCP
- Deal Records
- Contracts
- Ledger
- Verification
- A2A
- Fintech
website: https://ripae.ai/
---
