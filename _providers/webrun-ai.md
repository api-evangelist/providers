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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: WebRun Agentic Access
  operation_count: 3
  slug: webrun-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: WebRun API provides programmatic access to workflow automation, allowing creation, scheduling, and execution of tasks across supported SaaS tools.
  name: WebRun API
  slug: webrun-api
artifact_total: 10
asyncapis:
- description: ''
  name: Webrun Ai Webhooks
  slug: webrun-ai-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/webrun-ai/rate-limits/webrun-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webrun-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/webrun-ai/plans/webrun-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webrun-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webrun-ai/rules/webrun-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/webrun-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/webrun-ai/asyncapi/webrun-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webrun-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/webrun-ai/authentication/webrun-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webrun-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/webrun-ai/errors/webrun-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webrun-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webrun-ai/conformance/webrun-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webrun-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webrun-ai/llms/webrun-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webrun-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/webrun-ai/a2a/webrun-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/webrun-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/webrun-ai/mcp/webrun-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webrun-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/webrun-ai/well-known/webrun-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webrun-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/webrun-ai/hosts/webrun-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webrun-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/webrun-ai/vendors/webrun-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webrun-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webrun.ai/tos
- group: start
  title: ''
  type: Sandbox
  url: https://app.webrun.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webrun.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://webrun.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://webrun.ai/press
- group: start
  title: ''
  type: Login
  url: https://app.webrun.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://webrun.ai/developer
- group: company
  title: ''
  type: Blog
  url: https://blog.webrun.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.webrun.ai/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webrun.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.webrun.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/webrun-ai/security/webrun-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webrun-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webrun.ai/
created: '2026-11-28'
description: WebRun provides an AI‑driven automation platform that lets businesses create, schedule, and run custom workflows across dozens of SaaS tools without writing code or managing APIs. Users can record a task by demonstrating it or describing it in plain language, and WebRun agents execute the process inside existing web applications such as Gmail, Slack, QuickBooks, Stripe, and many more. The service offers tiered pricing plans, a free trial, and API access for developers and resellers, aiming to reduce repetitive manual work and improve operational efficiency.
image: https://webrun.ai/assets/og-image.png
jsonld:
- class_count: 2
  name: Webrun Ai Context
  property_count: 4
  slug: webrun-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.webrun.ai requiring an API key.
  name: WebRun MCP Server
  slug: webrun-ai-mcp-yml
modified: '2026-11-28'
name: WebRun
nav: Providers
network: true
overview: 'WebRun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Automation, Workflow Automation, Business Operations, Tool integrations, and Automation policies.


  The WebRun catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WebRun''s developer surface includes authentication, sandbox, pricing, engineering blog, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: WebRun Plans Pricing
  plan_count: 3
  slug: webrun-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: WebRun Rate Limits
  slug: webrun-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: WebRun API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: webrun-ai-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.7
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 45.5
    developer_ergonomics: 58.1
    discoverability: 78.3
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WebRun Authentication
  slug: webrun-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WebRun Domain Security
  slug: webrun-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: webrun-ai
tags:
- AI Automation
- Workflow Automation
- Business Operations
- Tool integrations
- Automation policies
website: https://webrun.ai/
---
