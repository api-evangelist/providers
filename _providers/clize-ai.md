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
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
  score: 33.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.clize.ai
  baseurl_source: declared
  description: HTTP endpoint for sending transactional email from a backend through Clize with a send-only scoped key (clize_sk_...) issued by clize email key create. Supports Idempotency-Key replay protection, one-
  name: Clize Transactional Email API
  slug: clize-email-send-api
artifact_total: 10
asyncapis:
- description: ''
  name: Clize Ai Webhooks Docs
  slug: clize-ai-webhooks-docs
common:
- group: company
  title: ''
  type: Newsroom
  url: https://clize.ai/media/
- group: build
  href: https://artifacts.apis.io/clize-ai/integrations/clize-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clize-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/clize-ai/rate-limits/clize-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clize-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clize-ai/plans/clize-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clize-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/rules/clize-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/clize-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/json-ld/clize-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clize-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/clize-ai/vocabulary/clize-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clize-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clize-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/asyncapi/clize-ai-webhooks-docs.yml
  title: ''
  type: Webhooks
  url: asyncapi/clize-ai-webhooks-docs.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/data-model/clize-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clize-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/clize-ai/cli/clize-ai-cli.yml
  title: ''
  type: CLI
  url: cli/clize-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/conventions/clize-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clize-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/conventions/clize-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clize-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clize-ai/authentication/clize-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clize-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/lifecycle/clize-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clize-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clize-ai/conformance/clize-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clize-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clize-ai/llms/clize-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clize-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/clize-ai/mcp/clize-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clize-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clize-ai/mcp/clize-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clize-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/clize-ai/hosts/clize-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clize-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/clize-ai/vendors/clize-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clize-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/clize-ai/packages/clize-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/clize-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/clize-ai/packages/clize-ai-packages.yml
  title: ''
  type: Packages
  url: packages/clize-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/clize-ai/security/clize-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clize-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clize.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://clize.ai/docs/commands/
- group: start
  title: ''
  type: GettingStarted
  url: https://clize.ai/get-started/
- group: company
  title: ''
  type: Blog
  url: https://clize.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://clize.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clize.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cooldk
- group: start
  title: ''
  type: Login
  url: https://clize.ai/app/
created: '2026-12-24'
description: 'Clize is a hosted CLI and MCP server (@clize/clize on npm) that gives AI coding agents such as Claude Code, Codex and Pi real-world actions: a free <slug>.clize.app handle with a static site and an inbox the agent can sign up for services with and read verification codes from, outbound email held in an approval outbox until a person releases it, domain search, purchase and DNS, static-site deploys, a storefront with Stripe checkout and an order layer, and pay-per-use image, video, music and SEO/GEO data. Backends can send transactional email through a scoped-key HTTP endpoint with idempotency keys and signed delivery webhooks.'
image: https://clize.ai/assets/og.png
json_schemas:
- name: PostV1EmailPendingApproveRequest
  property_count: 1
  slug: clize-ai-post-v1-email-pending-approve-request
jsonld:
- class_count: 3
  name: Clize Ai Context
  property_count: 9
  slug: clize-ai-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 20 tools listed.
  name: Clize MCP server
  slug: clize-mcp-server
modified: '2026-12-24'
name: Clize
nav: Providers
network: true
overview: 'Clize is listed with 1 API on the [APIs.io](https://apis.io/) network: Transactional Email API. Tagged areas include Company, AI Agents, MCP, CLI, and Email.


  The Clize catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clize''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Clize Plans Pricing
  plan_count: 2
  slug: clize-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 6
  name: Clize Rate Limits
  slug: clize-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Clize API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: clize-ai-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 19.5
      score: 13.7
      weight: 0.15
    base: 42.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.75
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 58.1
    discoverability: 73.3
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clize Authentication
  slug: clize-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clize Domain Security
  slug: clize-ai-domain-security
  summary_line: TLSv1.3
slug: clize-ai
tags:
- Company
- AI Agents
- MCP
- CLI
- Email
- Domains
- Web Hosting
- Payments
- Media Generation
- SEO
website: https://clize.ai/
---
