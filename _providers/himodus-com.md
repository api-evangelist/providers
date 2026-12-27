---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: documented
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that connects an AI assistant such as Claude or ChatGPT to a Modus workspace for reporting, lead follow-up, booking and prospecting. Authorizatio
  name: Modus MCP Connector
  slug: mcp-connector
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/himodus-com/rate-limits/himodus-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/himodus-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/himodus-com/plans/himodus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/himodus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/himodus-com/components/himodus-com-components.yml
  title: ''
  type: Components
  url: components/himodus-com-components.yml
- group: design
  href: https://artifacts.apis.io/himodus-com/conventions/himodus-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/himodus-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/himodus-com/conventions/himodus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/himodus-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/himodus-com/sandbox/himodus-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/himodus-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/himodus-com/authentication/himodus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/himodus-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/himodus-com/scopes/himodus-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/himodus-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/himodus-com/lifecycle/himodus-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/himodus-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/himodus-com/errors/himodus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/himodus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/himodus-com/conformance/himodus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/himodus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/himodus-com/llms/himodus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/himodus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/himodus-com/llms/himodus-com-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/himodus-com-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/himodus-com/mcp/himodus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/himodus-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/himodus-com/well-known/himodus-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/himodus-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/himodus-com/well-known/himodus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/himodus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/himodus-com/hosts/himodus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/himodus-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/himodus-com/integrations/himodus-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/himodus-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/himodus-com/vendors/himodus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/himodus-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ai.himodus.com/
- group: auth
  href: https://artifacts.apis.io/himodus-com/security/himodus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/himodus-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ai.himodus.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://ai.himodus.com/docs/onboarding
- group: commercial
  title: ''
  type: Pricing
  url: https://ai.himodus.com/solutions/fitness#pricing
- group: operate
  title: ''
  type: Support
  url: https://ai.himodus.com/support
- group: start
  title: ''
  type: Login
  url: https://app.himodus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai.himodus.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai.himodus.com/privacy
- group: company
  title: ''
  type: About
  url: https://ai.himodus.com/about
- group: operate
  title: ''
  type: Contact
  url: https://ai.himodus.com/talk-to-sales
created: '2026-12-16'
description: Modus (himodus.com) is a Y Combinator S24 company building a 24/7 AI sales agent and growth engine for local businesses such as fitness studios, gyms, spas, wellness clinics and training facilities. It answers inbound leads within seconds by text and call, runs follow-up sequences, reminders and campaigns, and books leads into the business calendar. Its products include Prospector, Message Automator and the free Athlete Scout report, and it offers an MCP Connector so AI assistants can work with Modus account data.
image: https://ai.himodus.com/og-image.png
layout: provider
mcp_servers:
- description: Official remote MCP server that connects an AI assistant (Claude, ChatGPT) to a Modus workspace to understand sales performance, convert leads (follow-up drafting, owner-approved sending, assessment b
  name: Modus MCP Connector
  slug: modus
modified: '2026-12-16'
name: Modus
nav: Providers
network: true
overview: 'Modus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales Automation, Lead Management, and Small Business.


  Modus'' developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, support, and 24 more developer resources.'
plans:
- name: Modus Plans Pricing
  plan_count: 3
  slug: himodus-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Modus Rate Limits
  slug: himodus-com-rate-limits
scopes:
- name: Modus Scopes
  scope_count: 2
  slug: himodus-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.5
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Modus Authentication
  slug: himodus-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Modus Domain Security
  slug: himodus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: himodus-com
tags:
- Company
- Artificial Intelligence
- Sales Automation
- Lead Management
- Small Business
- Fitness
- Wellness
- MCP
website: https://ai.himodus.com/
---
