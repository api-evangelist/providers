---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Momor Gateway gives applications provider-neutral access to models through one request shape: an OpenAI-compatible Chat Completions and audio transcriptions surface under /v1, and Gateway''s own Blocks'
  name: Momor Gateway API
  slug: gateway-api
- description: Momor Workflows defines and runs processes across AI, software and people. Its API at api.momor.ai/workflow creates and versions workflows (/workflow/workflows), starts runs (/workflow/workflows/{work
  name: Momor Workflows API
  slug: workflows-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/momor-ai/rate-limits/momor-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/momor-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/momor-ai/plans/momor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/momor-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/momor-ai/conventions/momor-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/momor-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://momor.ai/trust/
- group: auth
  href: https://artifacts.apis.io/momor-ai/authentication/momor-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/momor-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/momor-ai/lifecycle/momor-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/momor-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/momor-ai/errors/momor-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/momor-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/momor-ai/conformance/momor-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/momor-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/momor-ai/llms/momor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momor-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/momor-ai/well-known/momor-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/momor-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/momor-ai/well-known/momor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/momor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/momor-ai/hosts/momor-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/momor-ai-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://momor.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://momor.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://momor.ai/docs/gateway/reference/chat-completions/
- group: start
  title: ''
  type: GettingStarted
  url: https://momor.ai/docs/gateway/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://momor.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://momor.ai/help/
- group: operate
  title: ''
  type: Contact
  url: https://momor.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://momor.ai/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://momor.ai/about/press/
- group: company
  title: ''
  type: About
  url: https://momor.ai/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://momor.ai/legal/business-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://momor.ai/legal/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://momor.ai/trust/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/momor-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/momorai
- group: agent
  title: ''
  type: LLMsTxt
  url: https://momor.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/momor-ai/security/momor-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/momor-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/momor-ai/security/momor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momor-ai-domain-security.yml
created: '2026-12-24'
description: Momor (momor.ai, founded 2024) runs business processes as AI workflows with people placed where decisions are made, routes every model call through one AI gateway and LLM router, and keeps a record of what ran and why. Its products are Momor Workflows, which defines and runs processes across AI, software and people; Momor Gateway, an OpenAI-compatible API that gives applications provider-neutral access to models with streaming, tools, structured output, file processing, provider failover, bring-your-own-keys and per-attempt cost records; and Momor Search, a public application built on both. Documentation is published as Markdown with an llms.txt index.
image: https://momor.ai/icon-512.png
layout: provider
mcp_servers:
- description: Momor documents itself as an MCP server at https://api.momor.ai/mcp. Claude, ChatGPT and any other MCP client connect there and sign in with OAuth as the person using it, which connects them to that p
  name: Momor MCP Server
  slug: momor-mcp-server
modified: '2026-12-24'
name: Momor
nav: Providers
network: true
overview: 'Momor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Gateway, LLM Router, and AI Workflows.


  Momor''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 23 more developer resources.'
plans:
- name: Momor Plans Pricing
  plan_count: 2
  slug: momor-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Momor Rate Limits
  slug: momor-ai-rate-limits
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 35.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 86.7
    operational_transparency: 42.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Momor Authentication
  slug: momor-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Momor Domain Security
  slug: momor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Momor Vulnerability Disclosure
  slug: momor-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: momor-ai
tags:
- Company
- Artificial Intelligence
- AI Gateway
- LLM Router
- AI Workflows
- Workflow Automation
- LLM
- OpenAI-Compatible
website: https://momor.ai/
---
