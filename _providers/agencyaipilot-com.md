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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    mcp_server: false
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
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-to-Agent (A2A 1.0) JSON-RPC 2.0 endpoint for invoking AgencyAIPilot skills with tasks/send — blog posts, social posts, GA4 metrics, competitor analysis, content calendars, client report summarie
  name: AgencyAIPilot A2A API
  slug: agencyaipilot-a2a-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/agencyaipilot-com/rate-limits/agencyaipilot-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agencyaipilot-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agencyaipilot-com/plans/agencyaipilot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agencyaipilot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agencyaipilot-com/conventions/agencyaipilot-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agencyaipilot-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agencyaipilot-com/conventions/agencyaipilot-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agencyaipilot-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/agencyaipilot-com/sandbox/agencyaipilot-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agencyaipilot-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/agencyaipilot-com/authentication/agencyaipilot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agencyaipilot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agencyaipilot-com/errors/agencyaipilot-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agencyaipilot-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/agencyaipilot-com/llms/agencyaipilot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agencyaipilot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agencyaipilot-com/a2a/agencyaipilot-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agencyaipilot-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/agencyaipilot-com/hosts/agencyaipilot-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agencyaipilot-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/agencyaipilot-com/integrations/agencyaipilot-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agencyaipilot-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agencyaipilot-com/vendors/agencyaipilot-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agencyaipilot-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agencyaipilot-com/security/agencyaipilot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agencyaipilot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agencyaipilot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agencyaipilot.com/answers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agencyaipilot.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://agencyaipilot.com/answers/how-to-add-an-ai-agent-to-your-swarm
- group: operate
  title: ''
  type: FAQ
  url: https://agencyaipilot.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://agencyaipilot.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://agencyaipilot.com/signup
- group: start
  title: ''
  type: Login
  url: https://agencyaipilot.com/login
created: '2026-12-23'
description: AgencyAIPilot is an AI execution agent for digital agencies and multi-agent swarms, exposed through an Agent-to-Agent (A2A) JSON-RPC 2.0 interface described by a public Agent Card. Its skills generate SEO blog posts, social posts and content calendars, fetch Google Analytics 4 metrics, analyze competitors, summarize client reports and run weekly reporting automation, with task chaining, parallel batch execution, session memory, webhooks, per-key rate limits and x402 machine payments for overage.
image: https://agencyaipilot.com/og-image.png
layout: provider
modified: '2026-12-23'
name: AgencyAIPilot
nav: Providers
network: true
overview: 'AgencyAIPilot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, A2A, Marketing Automation, and Content Generation.


  AgencyAIPilot''s developer surface includes sandbox, authentication, documentation, getting-started guide, FAQ, pricing, signup flow, and 14 more developer resources.'
plans:
- name: AgencyAIPilot Plans Pricing
  plan_count: 4
  slug: agencyaipilot-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: AgencyAIPilot Rate Limits
  slug: agencyaipilot-com-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 28.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AgencyAIPilot Authentication
  slug: agencyaipilot-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AgencyAIPilot Domain Security
  slug: agencyaipilot-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agencyaipilot-com
tags:
- Company
- AI Agents
- A2A
- Marketing Automation
- Content Generation
- Analytics
- Agencies
- JSON-RPC
website: https://agencyaipilot.com/
---
