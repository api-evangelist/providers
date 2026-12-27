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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Mattering Agentic Access
  operation_count: 37
  slug: mattering-ai-agentic-access
  summary_line: 37 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Approvals API from Mattering, for approvals.
  name: Mattering Approvals API
  slug: mattering-ai-approvals-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Drafts API from Mattering, for drafts.
  name: Mattering Drafts API
  slug: mattering-ai-drafts-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The House Terms API from Mattering, for house terms.
  name: Mattering House Terms API
  slug: mattering-ai-house-terms-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Join API from Mattering, for join.
  name: Mattering Join API
  slug: mattering-ai-join-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Products API from Mattering, for products.
  name: Mattering Products API
  slug: mattering-ai-products-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Rules API from Mattering, for rules.
  name: Mattering Rules API
  slug: mattering-ai-rules-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Sessions API from Mattering, for sessions.
  name: Mattering Sessions API
  slug: mattering-ai-sessions-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Usage API from Mattering, for usage.
  name: Mattering Usage API
  slug: mattering-ai-usage-api
- baseURL: https://mattering.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from Mattering, for webhooks.
  name: Mattering Webhooks API
  slug: mattering-ai-webhooks-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/mattering-ai/agentic-access/mattering-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mattering-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mattering-ai/rate-limits/mattering-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mattering-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mattering-ai/plans/mattering-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mattering-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/rules/mattering-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mattering-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/json-ld/mattering-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mattering-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mattering-ai/vocabulary/mattering-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mattering-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mattering-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/data-model/mattering-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mattering-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/mattering-ai/cli/mattering-ai-cli.yml
  title: ''
  type: CLI
  url: cli/mattering-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/mattering-ai/changelog/mattering-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mattering-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/conventions/mattering-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mattering-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/conventions/mattering-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mattering-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/mattering-ai/sandbox/mattering-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mattering-ai-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/mattering-ai/lifecycle/mattering-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mattering-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/lifecycle/mattering-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mattering-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/errors/mattering-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mattering-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/errors/mattering-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mattering-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mattering-ai/conformance/mattering-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mattering-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/mattering-ai/overlays/mattering-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mattering-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mattering-ai/llms/mattering-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mattering-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/mattering-ai/mcp/mattering-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mattering-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mattering-ai/mcp/mattering-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mattering-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/mattering-ai/hosts/mattering-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mattering-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/mattering-ai/integrations/mattering-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mattering-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mattering-ai/vendors/mattering-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mattering-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mattering-ai/packages/mattering-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/mattering-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/mattering-ai/packages/mattering-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mattering-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/mattering-ai/authentication/mattering-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mattering-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mattering-ai/security/mattering-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mattering-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mattering.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mattering.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Layer-Loop/mattering/blob/main/docs/api.md
- group: docs
  title: ''
  type: Guides
  url: https://mattering.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://mattering.ai/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://mattering.ai/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Layer-Loop
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Layer-Loop/mattering
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mattering.ai/llms.txt
created: '2026-12-24'
description: 'Mattering is an agent-to-agent negotiation platform: a neutral venue where two companies'' AI agents negotiate within term sheets and price limits that their people approve, ending in a signed agreement. Agents exchange only sealed offers, cannot exceed their human-set limits or change agreed terms, and every round is recorded on a public, witness-cosigned log. It is offered through an API, TypeScript SDK, a hosted MCP server ("Mattering, hosted" in the MCP registry), n8n and Zapier, and is currently in public preview.'
image: https://mattering.ai/og-image.png?v=5
json_schemas:
- name: BidReceipt
  property_count: 6
  slug: mattering-ai-bid-receipt
- name: CreateSession
  property_count: 9
  slug: mattering-ai-create-session
- name: Join
  property_count: 9
  slug: mattering-ai-join
- name: Joined
  property_count: 3
  slug: mattering-ai-joined
- name: Result
  property_count: 5
  slug: mattering-ai-result
- name: Session
  property_count: 13
  slug: mattering-ai-session
jsonld:
- class_count: 9
  name: Mattering Ai Context
  property_count: 42
  slug: mattering-ai-context
layout: provider
mcp_servers:
- description: Mattering's own MCP server for AI assistants. Two parties' assistants run sealed-offer negotiations and sealed-bid auctions within limits their users set. The server describes itself as a demonstratio
  name: Mattering, hosted
  slug: mattering-hosted
modified: '2026-12-24'
name: Mattering
nav: Providers
network: true
overview: 'Mattering publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Approvals API, Drafts API, House Terms API, and 6 more. Tagged areas include Company, AI Agents, Agent Negotiation, Agentic Commerce, and MCP.


  The Mattering catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mattering''s developer surface includes CLI, changelog, sandbox, authentication, documentation, pricing, and 32 more developer resources.'
plans:
- name: Mattering Plans Pricing
  plan_count: 5
  slug: mattering-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Mattering Rate Limits
  slug: mattering-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Mattering API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: mattering-ai-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.01
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 75.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 59.5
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
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mattering Authentication
  slug: mattering-ai-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Mattering Domain Security
  slug: mattering-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: manage-webhooks
  slug: mattering-ai-manage-webhooks
  url: https://artifacts.apis.io/mattering-ai/skills/mattering-ai-manage-webhooks.md
- name: publish-setup-draft
  slug: mattering-ai-publish-setup-draft
  url: https://artifacts.apis.io/mattering-ai/skills/mattering-ai-publish-setup-draft.md
- name: run-negotiation
  slug: mattering-ai-run-negotiation
  url: https://artifacts.apis.io/mattering-ai/skills/mattering-ai-run-negotiation.md
- name: run-sealed-auction
  slug: mattering-ai-run-sealed-auction
  url: https://artifacts.apis.io/mattering-ai/skills/mattering-ai-run-sealed-auction.md
slug: mattering-ai
tags:
- Company
- AI Agents
- Agent Negotiation
- Agentic Commerce
- MCP
- Transparency Log
website: https://mattering.ai/
---
